// ThingBot HG-1 control logic prototype, sprint 25/12/2026.
// SIM_UNCALIBRATED / PARTIAL-DRAFT. This is a deterministic logic layer only:
// no GPIO, pulse, duty map, current limit, servo angle or sensor is invented here.
// Every *_PROVISIONAL timing/cap below must be replaced by bench values before use.

export const CONTROL_CONFIG = Object.freeze({
  linkTimeoutMs: 150,
  linkStopTargetMs: 200,
  neutralRearmMs: 300,
  armWaitMs: 10_000,
  matchMs: 180_000,
  deadzone: 0.12,
  caps: Object.freeze({
    normal: { fwd: 0.28, rev: 0.18, yaw: 1.2 },
    collect: { fwd: 0.18, rev: 0.12, yaw: 0.7 },
    align: { fwd: 0.10, rev: 0.08, yaw: 0.45 },
    creep: { fwd: 0.08, rev: 0.08, yaw: 0.35 },
  }),
  // Provisional logic placeholders, NOT bench-proven values.
  s1MoveMs_PROVISIONAL: 600,
  s2MoveMs_PROVISIONAL: 250,
  s3OpenMs_PROVISIONAL: 350,
  s3CloseMs_PROVISIONAL: 300,
  s3LockoutMs_PROVISIONAL: 200,
  camSettleMs_PROVISIONAL: 300,
  actuatorStaggerMs_PROVISIONAL: 40,
  r2: Object.freeze({
    stopDwellMs_PROVISIONAL: 120,
    reverseMsMax: 250, // inside the existing <=300 ms requirement
    reverseCommand_PROVISIONAL: -0.5,
    cooldownMs_PROVISIONAL: 1_000,
    maxPulsesPerWindow: 3,
    windowMs: 10_000,
    lockoutMs_PROVISIONAL: 5_000,
  }),
  m4: Object.freeze({
    pretensionCommand_PROVISIONAL: 0.25,
    pretensionMaxMs_PROVISIONAL: 800,
    liftCommand_PROVISIONAL: 0.6,
    lowerCommand_PROVISIONAL: -0.4,
    deployCommand_PROVISIONAL: -0.4, // dual-spool: reverse extends mast (climb-v3)
    retractCommand_PROVISIONAL: 0.4, // forward retracts mast / lifts frame
  }),
  // climb-v3.1 S5 cam detents (deg). LIFT_RELEASE -35 (was -25): pin drum r20
  // gross pull 12.22mm, net 10.72mm after 1.5mm Bowden loss allowance,
  // margin 3.72mm over 6.0mm travel + 1.0mm margin. Pulse map BLOCKED bench.
  s5CamAnglesDeg: Object.freeze({ DEPLOY: -40, LIFT_RELEASE: -35, HOLD: 0, LIFT: 25, LOWER: 50 }),
  mastTravelTargetMm: 260,
  pinTravelMm: 6.0,
  traverseEnabled: false, // no proven traverse drive/clutch in partial-10
});

const PRESETS = ['stow', 'r1', 'r2', 'r3'];
const clamp = (v, lo, hi) => Math.max(lo, Math.min(hi, v));
const shapeStick = (v, deadzone) => {
  const a = Math.abs(v);
  if (a <= deadzone) return 0;
  const x = (a - deadzone) / (1 - deadzone);
  return Math.sign(v) * (0.65 * x + 0.35 * x * x * x); // gentle centre, full end
};

export class ControlLogic {
  constructor(config = CONTROL_CONFIG) {
    this.cfg = config;
    this.state = 'BOOT_NEUTRAL';
    this.resumeState = null;
    this.armMs = 0;
    this.matchMs = null;
    this.linkAgeMs = 0;
    this.neutralMs = 0;
    this.prev = {};
    this.selectHoldMs = 0;
    this.selectHoldFired = false;
    this.brakeRearmNeeded = false;
    this.presetIndex = 0;
    this.servoToken = null; // exactly one moving servo: S1|S2|S3|S4|S5
    this.servoTimerMs = 0;
    this.s1Settled = true;
    this.s3Phase = 'IDLE'; // IDLE|OPEN|CLOSE|LOCKOUT|FAULT
    this.s3TimerMs = 0;
    this.s3ButtonReleased = true;
    this.r2Phase = 'IDLE'; // IDLE|STOP_DWELL|REVERSE|COOLDOWN|LOCKOUT
    this.r2TimerMs = 0;
    this.r2PulseTimes = [];
    this.flagPhase = 'STOW_CLAMPED'; // STOW_CLAMPED|RAISING|INSERT_READY|RELEASED|RETRACTING|STOW_OPEN
    this.camDetent = 'HOLD'; // DEPLOY -40 / LIFT_RELEASE -35 / HOLD 0 / LIFT +25 / LOWER +50 (climb-v3.1)
    this.camTimerMs = 0;
    this.pretensionMs = 0;
    this.events = [];
    this.lastOutput = null;
  }

  log(event) { this.events.push(event); }
  get preset() { return PRESETS[this.presetIndex]; }

  #edge(input, name) { return !!input[name] && !this.prev[name]; }
  #neutral(input) {
    const buttons = ['start','select','circle','square','triangle','cross','l1','l2','r1','r2','l3','r3',
      'dUp','dDown','dLeft','dRight'];
    return Math.abs(input.ly || 0) <= this.cfg.deadzone
      && Math.abs(input.lx || 0) <= this.cfg.deadzone
      && buttons.every((b) => !input[b]);
  }
  #acquireServo(owner) {
    if (this.servoToken && this.servoToken !== owner) return false;
    this.servoToken = owner;
    return true;
  }
  #releaseServo(owner) { if (this.servoToken === owner) this.servoToken = null; }

  powerLoss() {
    this.state = 'BOOT_NEUTRAL';
    this.resumeState = null;
    this.matchMs = null;
    this.servoToken = null;
    this.s3Phase = 'FAULT';
    this.r2Phase = 'IDLE';
    this.camDetent = 'HOLD'; // mechanical spring default must be bench-proven
    this.log('POWER_LOSS_HOLD_NO_AUTO_RESUME');
  }

  #enterRecovery() {
    if (this.state === 'RECOVERY_HOLD' || this.state === 'END_HOLD') return;
    this.resumeState = this.state;
    this.state = 'RECOVERY_HOLD';
    this.neutralMs = 0;
    if (this.s3Phase === 'OPEN' || this.s3Phase === 'CLOSE') {
      this.s3Phase = 'FAULT'; // firmware commands S3 closed; spring is the power-loss default
    }
    this.r2Phase = 'IDLE';
    this.camDetent = 'HOLD';
    this.servoToken = null;
    this.log(`LINK_LOST_RECOVERY_FROM_${this.resumeState}`);
  }

  tick(dtMs, input = {}, fb = {}) {
    const out = {
      state: this.state,
      drive: { vMps: 0, yawRadS: 0, brake: false, profile: 'stop' },
      tt: { M1: 0, M2: 0, M3: 0, M4: 0 },
      servo: { moving: null, S1Preset: this.preset, S2Clamp: null, S3Gate: 'closed', S4Dir: 0, S5Cam: this.camDetent, S5CamAngleDeg: this.cfg.s5CamAnglesDeg[this.camDetent] },
      locks: [],
      activeActuators: [],
    };
    const finish = () => {
      out.state = this.state;
      out.servo.moving = this.servoToken;
      out.servo.S1Preset = this.preset;
      out.servo.S5Cam = this.camDetent;
      out.servo.S5CamAngleDeg = this.cfg.s5CamAnglesDeg[this.camDetent];
      out.activeActuators = [
        ...(Math.abs(out.drive.vMps) > 0 || Math.abs(out.drive.yawRadS) > 0 ? ['M1', 'M2'] : []),
        ...(out.tt.M3 !== 0 ? ['M3'] : []),
        ...(out.tt.M4 !== 0 ? ['M4'] : []),
        ...(this.servoToken ? [this.servoToken] : []),
      ];
      this.prev = { ...input };
      this.lastOutput = out;
      return out;
    };

    // Match clock keeps running through link loss/recovery.
    if (this.matchMs !== null && this.state !== 'END_HOLD') {
      this.matchMs += dtMs;
      if (this.matchMs >= this.cfg.matchMs) {
        this.state = 'END_HOLD';
        this.servoToken = null;
        this.camDetent = 'HOLD';
        out.servo.S3Gate = 'closed';
        this.log('END_HOLD_180S');
        return finish();
      }
    }

    if (input.linkOk === false) {
      this.linkAgeMs += dtMs;
      if (this.linkAgeMs > this.cfg.linkTimeoutMs) this.#enterRecovery();
      out.servo.S3Gate = 'closed';
      out.locks.push('LINK_LOST_TT_NEUTRAL');
      return finish();
    }
    this.linkAgeMs = 0;

    if (this.state === 'END_HOLD') { out.locks.push('END_HOLD'); return finish(); }

    if (this.state === 'RECOVERY_HOLD') {
      out.servo.S3Gate = 'closed';
      // Neutral period is measured before Start; the Start tick itself must not reset it.
      if (this.#neutral({ ...input, start: false })) this.neutralMs += dtMs; else this.neutralMs = 0;
      // Start is the explicit re-arm; it is not part of the neutral frame.
      const startOnly = input.start && Math.abs(input.ly || 0) <= this.cfg.deadzone
        && Math.abs(input.lx || 0) <= this.cfg.deadzone
        && !input.r1 && !input.r2 && !input.circle && !input.triangle && !input.cross;
      if (this.neutralMs >= this.cfg.neutralRearmMs && this.#edge(input, 'start') && startOnly) {
        this.state = this.resumeState === 'BOOT_NEUTRAL' ? 'ARMED_WAIT' : (this.resumeState || 'BOOT_NEUTRAL');
        if (this.resumeState === 'RUN' && this.s3Phase === 'FAULT') {
          this.s3Phase = 'LOCKOUT';
          this.s3TimerMs = this.cfg.s3LockoutMs_PROVISIONAL;
        }
        this.resumeState = null;
        this.neutralMs = 0;
        this.log(`RECOVERY_RESUMED_${this.state}_NO_MOTION_THIS_TICK`);
      } else {
        out.locks.push('RECOVERY_NEUTRAL_PLUS_START_REQUIRED');
      }
      return finish(); // never move on the re-arm tick
    }

    if (this.state === 'BOOT_NEUTRAL') {
      if (this.#edge(input, 'start') && this.#neutral({ ...input, start: false })) {
        this.state = 'ARMED_WAIT'; this.armMs = 0; this.log('ARMED_WAIT');
      }
      return finish();
    }
    if (this.state === 'ARMED_WAIT') {
      this.armMs += dtMs;
      if ((this.armMs >= this.cfg.armWaitMs || fb.refereeStart) && this.#edge(input, 'start')) {
        this.state = 'RUN'; this.matchMs = 0; this.log('RUN');
      }
      return finish();
    }

    // Select hold = abort/back only before the load is suspended.
    if (input.select) {
      this.selectHoldMs += dtMs;
      if (this.selectHoldMs >= 800 && !this.selectHoldFired) {
        this.selectHoldFired = true;
        if (['CLIMB_PREP', 'DEPLOY_MAST', 'LOCK_EXTENDED', 'HOOK_CAPTURE', 'PRELOAD'].includes(this.state)
          && (fb.liftMm || 0) <= 0) {
          // v3 abort: HOLD -> unload -> unhook -> RETRACT -> SAFE (never RUN with mast out)
          this.state = (fb.mastTravelMm || 0) > 0 ? 'RETRACT' : 'RUN';
          this.camDetent = this.state === 'RETRACT' ? 'DEPLOY' : 'HOLD';
          this.camTimerMs = this.cfg.camSettleMs_PROVISIONAL;
          this.log(`ABORT_BEFORE_SUSPENSION_TO_${this.state}`);
          return finish();
        }
        if (['LIFT_RELEASE', 'LIFT', 'TOP_HOLD', 'LOWER', 'TRAVERSE'].includes(this.state)) {
          out.locks.push('ABORT_DENIED_SUSPENDED_USE_CONTROLLED_LOWER');
          this.log('ABORT_DENIED_SUSPENDED');
        }
      }
    } else { this.selectHoldMs = 0; this.selectHoldFired = false; }
    const selectTap = this.#edge(input, 'select');

    if (this.state === 'RUN') this.#tickRun(dtMs, input, fb, out, selectTap);
    else if (['CLIMB_PREP', 'DEPLOY_MAST', 'LOCK_EXTENDED', 'HOOK_CAPTURE', 'PRELOAD',
      'UNLOAD_UNHOOK', 'RETRACT'].includes(this.state)) {
      this.#tickClimbSequence(dtMs, input, fb, out, selectTap);
    } else if (['LIFT_RELEASE', 'LIFT', 'TOP_HOLD', 'LOWER'].includes(this.state)) {
      this.#tickLiftLower(dtMs, input, fb, out, selectTap);
    }
    else if (this.state === 'TRAVERSE') {
      out.locks.push('TRAVERSE_LOCKED_OUT_NO_PROVEN_DRIVE');
      this.camDetent = 'HOLD';
    }
    return finish();
  }

  #driveCommand(input, profileName, out) {
    const cap = this.cfg.caps[profileName];
    const ly = shapeStick(clamp(input.ly || 0, -1, 1), this.cfg.deadzone);
    const lx = shapeStick(clamp(input.lx || 0, -1, 1), this.cfg.deadzone);
    out.drive.profile = profileName;
    out.drive.vMps = ly >= 0 ? ly * cap.fwd : ly * cap.rev;
    out.drive.yawRadS = lx * cap.yaw;
    out.tt.M1 = out.drive.vMps - out.drive.yawRadS * 0.128;
    out.tt.M2 = out.drive.vMps + out.drive.yawRadS * 0.128;
  }

  #tickRun(dtMs, input, fb, out, selectTap) {
    const speed = Math.abs(fb.vehicleSpeedMps || 0);
    const yaw = Math.abs(fb.yawRateRadS || 0);
    const stopped = speed <= 0.01 && yaw <= 0.03;

    // Timed servo moves release the single-servo token.
    if (this.servoToken && ['S1', 'S2'].includes(this.servoToken)) {
      this.servoTimerMs -= dtMs;
      if (this.servoTimerMs <= 0) {
        if (this.servoToken === 'S1') this.s1Settled = true;
        this.#releaseServo(this.servoToken);
      }
    }

    // S3 macro owns the robot while running: drive/R1/R2/S1/flag all locked.
    if (this.s3Phase !== 'IDLE') {
      out.locks.push('S3_MACRO_LOCKS_DRIVE_R1_R2_S1_FLAG');
      out.tt.M3 = 0;
      if (!input.circle) this.s3ButtonReleased = true;
      if (this.s3Phase === 'OPEN') {
        out.servo.S3Gate = 'open';
        this.servoToken = 'S3';
        this.s3TimerMs -= dtMs;
        if (this.s3TimerMs <= 0) { this.s3Phase = 'CLOSE'; this.s3TimerMs = this.cfg.s3CloseMs_PROVISIONAL; }
      } else if (this.s3Phase === 'CLOSE') {
        out.servo.S3Gate = 'closing';
        this.servoToken = 'S3';
        this.s3TimerMs -= dtMs;
        if (this.s3TimerMs <= 0 && fb.s3Closed !== false) {
          this.s3Phase = 'LOCKOUT'; this.s3TimerMs = this.cfg.s3LockoutMs_PROVISIONAL;
          this.#releaseServo('S3');
        }
      } else if (this.s3Phase === 'LOCKOUT' || this.s3Phase === 'FAULT') {
        out.servo.S3Gate = 'closed';
        this.s3TimerMs -= dtMs;
        if (this.s3TimerMs <= 0 && this.s3ButtonReleased && fb.s3Closed !== false) this.s3Phase = 'IDLE';
      }
      return;
    }

    // R2 anti-jam: stop-dwell -> reverse pulse -> dwell/cooldown. Never plug-reverse.
    if (this.r2Phase !== 'IDLE') {
      out.locks.push('R2_SEQUENCE_LOCKS_R1_AND_MACRO');
      if (input.l3 || stopped) this.#driveCommand(input, 'creep', out);
      this.r2TimerMs -= dtMs;
      if (this.r2Phase === 'STOP_DWELL') {
        out.tt.M3 = 0;
        if (this.r2TimerMs <= 0) {
          this.r2Phase = 'REVERSE'; this.r2TimerMs = this.cfg.r2.reverseMsMax;
          out.tt.M3 = this.cfg.r2.reverseCommand_PROVISIONAL;
        }
      } else if (this.r2Phase === 'REVERSE') {
        out.tt.M3 = this.cfg.r2.reverseCommand_PROVISIONAL;
        if (this.r2TimerMs <= 0) {
          const now = this.matchMs || 0;
          this.r2PulseTimes = this.r2PulseTimes.filter((t) => now - t < this.cfg.r2.windowMs);
          this.r2PulseTimes.push(now);
          const lockout = this.r2PulseTimes.length >= this.cfg.r2.maxPulsesPerWindow;
          this.r2Phase = lockout ? 'LOCKOUT' : 'COOLDOWN';
          this.r2TimerMs = lockout ? this.cfg.r2.lockoutMs_PROVISIONAL : this.cfg.r2.cooldownMs_PROVISIONAL;
          out.tt.M3 = 0;
        }
      } else if (this.r2TimerMs <= 0) this.r2Phase = 'IDLE';
      return;
    }
    if (this.#edge(input, 'r2')) {
      if (!input.r1 && (stopped || input.l3)) {
        this.r2Phase = 'STOP_DWELL';
        this.r2TimerMs = this.cfg.r2.stopDwellMs_PROVISIONAL;
        out.tt.M3 = 0;
        out.locks.push('R2_STOP_DWELL_BEFORE_REVERSE');
        return;
      }
      out.locks.push('R2_DENIED_RELEASE_R1_AND_STOP_OR_CREEP');
    }

    // S1 preset: one detent per press, token servo, M3 pauses while it moves.
    if ((this.#edge(input, 'dUp') || this.#edge(input, 'dDown')) && this.#acquireServo('S1')) {
      this.presetIndex = clamp(this.presetIndex + (input.dUp ? 1 : -1), 0, PRESETS.length - 1);
      this.s1Settled = false;
      this.servoTimerMs = this.cfg.s1MoveMs_PROVISIONAL;
      this.log(`S1_PRESET_${this.preset.toUpperCase()}`);
    }

    // Flag sequence S2/S4, sequential and never with S1.
    const flagMoving = this.#tickFlag(dtMs, input, fb, out);

    // Brake R3: stop now; if the stick is still deflected on release, require neutral.
    if (input.r3) {
      out.drive.brake = true;
      out.drive.profile = 'brake';
      out.tt.M3 = 0;
      if (Math.abs(input.ly || 0) > this.cfg.deadzone || Math.abs(input.lx || 0) > this.cfg.deadzone) {
        this.brakeRearmNeeded = true;
      }
      out.locks.push('R3_BRAKE');
      return;
    }
    if (this.brakeRearmNeeded) {
      if (Math.abs(input.ly || 0) <= this.cfg.deadzone && Math.abs(input.lx || 0) <= this.cfg.deadzone) {
        this.brakeRearmNeeded = false;
      } else {
        out.locks.push('BRAKE_RELEASE_NEUTRAL_REARM_REQUIRED');
        return;
      }
    }

    // Macro entry guards. Circle hold never repeats: release is required between balls.
    if (!input.circle) this.s3ButtonReleased = true;
    if (this.#edge(input, 'circle')) {
      const guards = stopped && this.#neutral({ ...input, circle: false })
        && this.s1Settled && this.preset !== 'stow' && fb.s3Closed !== false
        && (fb.driverTrayCount ?? 1) > 0 && !this.servoToken && this.s3ButtonReleased;
      if (guards && this.#acquireServo('S3')) {
        this.s3Phase = 'OPEN';
        this.s3TimerMs = this.cfg.s3OpenMs_PROVISIONAL;
        this.s3ButtonReleased = false;
        out.servo.S3Gate = 'open';
        out.locks.push('S3_MACRO_LOCKS_DRIVE_R1_R2_S1_FLAG');
        this.log('S3_MACRO_START_ONE_BALL');
        return;
      }
      out.locks.push('S3_MACRO_DENIED_GUARD');
    }

    // Drive profile: creep > align > collect > normal.
    const align = this.preset !== 'stow' || ['RAISING', 'INSERT_READY', 'RELEASED', 'RETRACTING'].includes(this.flagPhase);
    const profile = input.l3 ? 'creep' : align ? 'align' : input.r1 ? 'collect' : 'normal';
    this.#driveCommand(input, profile, out);

    // Collect only when no servo is moving; this is the simultaneous-load budget.
    if (input.r1 && !this.servoToken && !flagMoving) out.tt.M3 = 1;
    else if (input.r1) out.locks.push('M3_PAUSED_SERVO_TOKEN_BUSY');

    if (selectTap) {
      const climbGuards = stopped && !input.r1 && this.preset === 'stow' && this.s1Settled
        && fb.s3Closed !== false && !this.servoToken
        && ['STOW_CLAMPED', 'STOW_OPEN'].includes(this.flagPhase);
      if (climbGuards) { this.state = 'CLIMB_PREP'; this.camDetent = 'HOLD'; this.log('CLIMB_PREP'); }
      else out.locks.push('CLIMB_PREP_DENIED_GUARD');
    }
  }

  #tickFlag(dtMs, input, fb, out) {
    const arm = fb.flagArmDeg ?? -90;
    if (this.flagPhase === 'RAISING' && arm >= -30) this.flagPhase = 'INSERT_READY';
    if (this.flagPhase === 'RETRACTING' && arm <= -85) this.flagPhase = 'STOW_OPEN';

    if (this.#edge(input, 'square')) {
      if (this.flagPhase === 'INSERT_READY' && this.#acquireServo('S2')) {
        this.flagPhase = 'RELEASED'; this.servoTimerMs = this.cfg.s2MoveMs_PROVISIONAL;
        out.servo.S2Clamp = 'open'; this.log('FLAG_RELEASE_AT_INSERT');
        return true;
      }
      if (this.flagPhase === 'STOW_OPEN' && this.#acquireServo('S2')) {
        this.flagPhase = 'STOW_CLAMPED'; this.servoTimerMs = this.cfg.s2MoveMs_PROVISIONAL;
        out.servo.S2Clamp = 'closed'; this.log('FLAG_CLAMP_AT_STOW');
        return true;
      }
      out.locks.push('S2_OPEN_DENIED_NOT_AT_INSERT_OR_STOW');
    }
    if (input.l1 && ['STOW_CLAMPED', 'RAISING'].includes(this.flagPhase) && this.#acquireServo('S4')) {
      this.flagPhase = 'RAISING'; out.servo.S4Dir = 1; return true;
    }
    if (input.l2 && ['RELEASED', 'RETRACTING'].includes(this.flagPhase) && this.#acquireServo('S4')) {
      this.flagPhase = 'RETRACTING'; out.servo.S4Dir = -1; return true;
    }
    if ((input.l1 || input.l2) && this.servoToken && this.servoToken !== 'S4') {
      out.locks.push('FLAG_SERVO_TOKEN_BUSY');
    }
    if (this.servoToken === 'S4' && !input.l1 && !input.l2) this.#releaseServo('S4');
    return this.servoToken === 'S4' || this.servoToken === 'S2';
  }

  // climb-v3.1 sequence: CLIMB_PREP -> DEPLOY_MAST -> LOCK_EXTENDED ->
  // HOOK_CAPTURE -> PRELOAD -> LIFT_RELEASE -> LIFT -> TOP_HOLD -> LOWER ->
  // UNLOAD_UNHOOK -> RETRACT -> RUN. fb pin/latch green + retracted flags are
  // observation/sensor inputs only; undefined = not confirmed = guard denied.
  #setCam(detent, out) {
    if (this.camDetent !== detent) {
      this.camDetent = detent;
      this.camTimerMs = this.cfg.camSettleMs_PROVISIONAL;
    }
    if (this.camTimerMs > 0) { this.servoToken = 'S5'; return false; }
    this.#releaseServo('S5');
    return true;
  }
  #tickCamTimer(dtMs) { if (this.camTimerMs > 0) this.camTimerMs -= dtMs; }

  #tickClimbSequence(dtMs, input, fb, out, selectTap) {
    this.#tickCamTimer(dtMs);
    const pinsGreen = fb.pinLeftGreen === true && fb.pinRightGreen === true;
    const latchesGreen = fb.latchLeftGreen === true && fb.latchRightGreen === true;
    const travel = fb.mastTravelMm ?? null;

    if (this.state === 'CLIMB_PREP') {
      this.#setCam('HOLD', out);
      if (input.r3) { out.drive.brake = true; out.drive.profile = 'brake'; }
      else this.#driveCommand(input, 'creep', out);
      out.locks.push('CLIMB_PREP_CREEP_ONLY_M3_LOCKED');
      if (selectTap) {
        if (pinsGreen && latchesGreen) {
          this.state = 'DEPLOY_MAST'; this.log('DEPLOY_MAST');
        } else out.locks.push('DEPLOY_DENIED_PIN_HOME_OR_LATCH_NOT_GREEN');
      }
      return;
    }

    if (this.state === 'DEPLOY_MAST') {
      const settled = this.#setCam('DEPLOY', out); // S5 -40: pins pulled 6mm
      out.locks.push('DEPLOY_MAST_DRIVE_M3_LOCKED');
      if (input.triangle && !input.cross) {
        if (settled) out.tt.M4 = this.cfg.m4.deployCommand_PROVISIONAL;
        else out.locks.push('DEPLOY_WAIT_S5_SETTLE');
      }
      if (selectTap) {
        if (travel !== null && travel >= this.cfg.mastTravelTargetMm && !input.triangle) {
          this.state = 'LOCK_EXTENDED'; this.log('LOCK_EXTENDED');
        } else out.locks.push('LOCK_EXTENDED_DENIED_TRAVEL_NOT_260_OR_M4_RUNNING');
      }
      return;
    }

    if (this.state === 'LOCK_EXTENDED') {
      this.#setCam('HOLD', out); // pins spring-snap into extended holes
      out.locks.push('LOCK_EXTENDED_M4_DRIVE_LOCKED');
      if (selectTap) {
        if (pinsGreen) { this.state = 'HOOK_CAPTURE'; this.log('HOOK_CAPTURE'); }
        else out.locks.push('HOOK_CAPTURE_DENIED_PINS_NOT_GREEN');
      }
      return;
    }

    if (this.state === 'HOOK_CAPTURE') {
      this.#setCam('HOLD', out);
      if (input.r3) { out.drive.brake = true; out.drive.profile = 'brake'; }
      else this.#driveCommand(input, 'creep', out);
      out.locks.push('HOOK_CAPTURE_CREEP_ONLY_M3_LOCKED');
      if (selectTap) {
        if (pinsGreen && latchesGreen) {
          this.state = 'PRELOAD'; this.pretensionMs = 0; this.log('PRELOAD');
        } else out.locks.push('PRELOAD_DENIED_PIN_OR_LATCH_NOT_GREEN');
      }
      return;
    }

    if (this.state === 'PRELOAD') {
      this.#setCam('HOLD', out);
      out.locks.push('PRELOAD_DRIVE_M3_LOCKED');
      if (input.triangle && latchesGreen
        && this.pretensionMs < this.cfg.m4.pretensionMaxMs_PROVISIONAL) {
        out.tt.M4 = this.cfg.m4.pretensionCommand_PROVISIONAL;
        this.pretensionMs += dtMs;
      } else if (input.triangle && !latchesGreen) {
        out.locks.push('PRELOAD_DENIED_LATCH_NOT_GREEN');
      }
      if (selectTap) {
        if (latchesGreen && fb.cablePreloadOk === true) {
          this.state = 'LIFT_RELEASE'; this.log('LIFT_RELEASE');
        } else out.locks.push('LIFT_RELEASE_DENIED_LATCH_OR_PRELOAD_NOT_CONFIRMED');
      }
      return;
    }

    if (this.state === 'UNLOAD_UNHOOK') {
      this.#setCam('HOLD', out);
      out.locks.push('UNLOAD_UNHOOK_M4_DRIVE_LOCKED');
      if (selectTap) {
        if (pinsGreen && fb.hookUnloadedConfirmed === true) {
          this.state = 'RETRACT'; this.log('RETRACT');
        } else out.locks.push('RETRACT_DENIED_PIN_NOT_GREEN_OR_HOOK_LOADED');
      }
      return;
    }

    if (this.state === 'RETRACT') {
      const settled = this.#setCam('DEPLOY', out); // pins pulled before retract
      out.locks.push('RETRACT_DRIVE_M3_LOCKED');
      if (input.cross && !input.triangle) {
        if (settled) out.tt.M4 = this.cfg.m4.retractCommand_PROVISIONAL;
        else out.locks.push('RETRACT_WAIT_S5_SETTLE');
      }
      if (selectTap) {
        if (travel !== null && travel <= 0 && pinsGreen && !input.cross) {
          this.state = 'RUN'; this.camDetent = 'HOLD'; this.log('RETRACT_DONE_SAFE_RUN');
        } else out.locks.push('SAFE_DENIED_TRAVEL_OR_PIN_HOME_NOT_CONFIRMED');
      }
    }
  }

  #tickLiftLower(dtMs, input, fb, out, selectTap) {
    this.#tickCamTimer(dtMs);
    out.locks.push('CLIMB_DRIVE_M3_LOCKED');
    if (this.state === 'TOP_HOLD') {
      this.#setCam('HOLD', out);
      if (selectTap) out.locks.push('TRAVERSE_LOCKED_OUT_NO_PROVEN_DRIVE');
      if (input.cross && fb.lowerPathConfirmed) { this.state = 'LOWER'; this.log('LOWER_FROM_TOP_HOLD'); }
      else if (input.cross) out.locks.push('LOWER_DENIED_NO_LOWER_PATH_CONFIRM');
      return;
    }
    if (this.state === 'LIFT_RELEASE') {
      // S5 -35 pulls pins (net 10.72mm); M4 lift only after cam settle AND
      // both pins confirmed retracted. No confirmation = no lift.
      const settled = this.#setCam('LIFT_RELEASE', out);
      const pinsOut = fb.pinLeftRetracted === true && fb.pinRightRetracted === true;
      if (input.triangle && !input.cross) {
        if (!settled) out.locks.push('LIFT_RELEASE_WAIT_S5_SETTLE');
        else if (!pinsOut) out.locks.push('LIFT_DENIED_PINS_NOT_CONFIRMED_RETRACTED');
        else out.tt.M4 = this.cfg.m4.liftCommand_PROVISIONAL;
      }
      if ((fb.liftMm || 0) >= 5 && pinsOut) { this.state = 'LIFT'; this.log('LIFT_PIN_HOLE_OFFSET'); }
      if (selectTap) out.locks.push('TRAVERSE_LOCKED_OUT_NO_PROVEN_DRIVE');
      return;
    }
    if (selectTap && this.state !== 'LIFT') out.locks.push(this.cfg.traverseEnabled
      ? 'TRAVERSE_GUARD_CHECK' : 'TRAVERSE_LOCKED_OUT_NO_PROVEN_DRIVE');
    if (selectTap && this.state === 'LIFT') {
      if (fb.topHoldConfirmed === true) { this.state = 'TOP_HOLD'; this.log('TOP_HOLD'); return; }
      out.locks.push('TOP_HOLD_DENIED_NOT_CONFIRMED_TRAVERSE_LOCKED_OUT');
    }

    // Manual cam recovery only; normal △/× drive the cam sequence automatically.
    if (this.#edge(input, 'dLeft')) { this.camDetent = 'HOLD'; this.camTimerMs = this.cfg.camSettleMs_PROVISIONAL; }
    if (this.#edge(input, 'dRight')) {
      if (fb.lowerPathConfirmed) {
        this.camDetent = 'LOWER'; this.camTimerMs = this.cfg.camSettleMs_PROVISIONAL;
      } else out.locks.push('CAM_LOWER_DENIED_NO_LOWER_PATH_CONFIRM');
    }

    const wantLift = !!input.triangle && !input.cross;
    const wantLower = !!input.cross && !input.triangle;
    if (wantLift) {
      this.state = 'LIFT';
      if (this.camDetent !== 'LIFT') {
        this.camDetent = 'LIFT'; this.camTimerMs = this.cfg.camSettleMs_PROVISIONAL;
        this.servoToken = 'S5';
      } else if (this.camTimerMs > 0) {
        this.servoToken = 'S5';
        if (this.camTimerMs <= 0) {
          this.#releaseServo('S5');
          out.tt.M4 = this.cfg.m4.liftCommand_PROVISIONAL;
        }
      } else {
        this.#releaseServo('S5');
        out.tt.M4 = this.cfg.m4.liftCommand_PROVISIONAL; // M4 starts only after S5 settles
      }
    } else if (wantLower) {
      if (!fb.lowerPathConfirmed) {
        this.camDetent = 'HOLD'; out.locks.push('LOWER_DENIED_NO_LOWER_PATH_CONFIRM');
      } else {
        this.state = 'LOWER';
        if (this.camDetent !== 'LOWER') {
          this.camDetent = 'LOWER'; this.camTimerMs = this.cfg.camSettleMs_PROVISIONAL;
          this.servoToken = 'S5';
        } else if (this.camTimerMs > 0) {
          this.servoToken = 'S5';
          if (this.camTimerMs <= 0) {
            this.#releaseServo('S5');
            out.tt.M4 = this.cfg.m4.lowerCommand_PROVISIONAL;
          }
        } else {
          this.#releaseServo('S5');
          out.tt.M4 = this.cfg.m4.lowerCommand_PROVISIONAL;
        }
      }
    } else {
      // Deadman released: M4 zero first, cam returns to HOLD (pawl+brake).
      out.tt.M4 = 0;
      if (this.camDetent !== 'HOLD') {
        this.camDetent = 'HOLD'; this.camTimerMs = this.cfg.camSettleMs_PROVISIONAL;
        this.servoToken = 'S5';
      } else if (this.camTimerMs > 0) {
        this.servoToken = 'S5';
      } else this.#releaseServo('S5');
    }

    if (this.state === 'LOWER' && (fb.liftMm || 0) <= 0 && fb.groundedConfirmed) {
      this.state = 'UNLOAD_UNHOOK'; this.camDetent = 'HOLD'; this.log('LOWERED_TO_UNLOAD_UNHOOK');
    }
  }
}
