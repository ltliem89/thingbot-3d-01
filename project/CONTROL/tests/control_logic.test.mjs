import assert from 'node:assert/strict';
import { ControlLogic, CONTROL_CONFIG } from '../control_logic.mjs';

let pass = 0;
function check(name, fn) {
  try { fn(); pass++; console.log(`PASS ${name}`); }
  catch (e) { console.error(`FAIL ${name}: ${e.message}`); process.exitCode = 1; }
}
const baseFb = { vehicleSpeedMps: 0, yawRateRadS: 0, s3Closed: true, driverTrayCount: 8, flagArmDeg: -90 };
function toRun(c = new ControlLogic()) {
  c.tick(20, { start: true }, baseFb);
  c.tick(20, {}, baseFb);
  c.tick(10_000, {}, baseFb);
  c.tick(20, { start: true }, baseFb);
  assert.equal(c.state, 'RUN');
  c.tick(20, {}, baseFb);
  return c;
}
function presetR1(c) {
  c.tick(20, { dUp: true }, baseFb);
  c.tick(700, {}, baseFb);
  assert.equal(c.preset, 'r1');
  assert.equal(c.s1Settled, true);
}

check('CTRLV2-01 arm requires neutral+Start and 10s wait', () => {
  const c = new ControlLogic();
  c.tick(20, { start: true, ly: 1 }, baseFb);
  assert.equal(c.state, 'BOOT_NEUTRAL');
  c.tick(20, {}, baseFb);
  c.tick(20, { start: true }, baseFb);
  assert.equal(c.state, 'ARMED_WAIT');
  c.tick(20, { start: true }, baseFb);
  assert.equal(c.state, 'ARMED_WAIT');
});

check('CTRLV2-02 creep L3 caps drive and brake R3 requires neutral rearm', () => {
  const c = toRun();
  let out = c.tick(20, { ly: 1, lx: 1, l3: true }, baseFb);
  assert.ok(out.drive.vMps <= 0.08 && out.drive.yawRadS <= 0.35);
  out = c.tick(20, { ly: 1, r3: true }, baseFb);
  assert.equal(out.drive.vMps, 0); assert.equal(out.drive.brake, true);
  out = c.tick(20, { ly: 1 }, baseFb);
  assert.equal(out.drive.vMps, 0);
  assert.ok(out.locks.includes('BRAKE_RELEASE_NEUTRAL_REARM_REQUIRED'));
  c.tick(20, {}, baseFb);
  out = c.tick(20, { ly: 1 }, baseFb);
  assert.ok(out.drive.vMps > 0.2);
});

check('CTRLV2-03 collect profile allows M1+M2+M3, servo token pauses M3', () => {
  const c = toRun();
  let out = c.tick(20, { ly: 1, r1: true }, baseFb);
  assert.equal(out.tt.M3, 1);
  assert.ok(out.drive.vMps <= 0.18);
  out = c.tick(20, { ly: 1, r1: true, dUp: true }, baseFb);
  assert.equal(out.servo.moving, 'S1');
  assert.equal(out.tt.M3, 0);
  assert.ok(out.locks.includes('M3_PAUSED_SERVO_TOKEN_BUSY'));
});

check('CTRLV2-04 S3 macro locks drive/R1/R2/S1/flag and hold does not repeat', () => {
  const c = toRun(); presetR1(c);
  let out = c.tick(20, { circle: true }, baseFb);
  assert.equal(out.servo.S3Gate, 'open');
  out = c.tick(20, { circle: true, ly: 1, r1: true, r2: true, dUp: true, l1: true }, baseFb);
  assert.equal(out.drive.vMps, 0); assert.equal(out.tt.M3, 0);
  assert.equal(c.preset, 'r1');
  c.tick(400, { circle: true }, baseFb);
  c.tick(400, { circle: true }, baseFb);
  assert.equal(c.s3Phase, 'LOCKOUT'); // still held: no second cycle
  c.tick(300, {}, baseFb);
  assert.equal(c.s3Phase, 'IDLE');
});

check('CTRLV2-05 S3 macro denied while moving or S1 unsettled', () => {
  const c = toRun(); presetR1(c);
  let out = c.tick(20, { circle: true }, { ...baseFb, vehicleSpeedMps: 0.1 });
  assert.ok(out.locks.includes('S3_MACRO_DENIED_GUARD'));
  const c2 = toRun();
  c2.tick(20, { dUp: true }, baseFb);
  out = c2.tick(20, { circle: true }, baseFb);
  assert.ok(out.locks.includes('S3_MACRO_DENIED_GUARD'));
});

check('CTRLV2-06 R2 stop-dwell, pulse cap, cooldown and lockout', () => {
  const c = toRun();
  let out = c.tick(20, { r2: true, r1: true }, baseFb);
  assert.ok(out.locks.includes('R2_DENIED_RELEASE_R1_AND_STOP_OR_CREEP'));
  c.tick(20, {}, baseFb);
  out = c.tick(20, { r2: true }, baseFb);
  assert.equal(out.tt.M3, 0); assert.equal(c.r2Phase, 'STOP_DWELL');
  out = c.tick(150, { r2: true }, baseFb);
  assert.equal(c.r2Phase, 'REVERSE'); assert.ok(out.tt.M3 < 0);
  out = c.tick(300, { r2: true }, baseFb);
  assert.equal(out.tt.M3, 0); assert.equal(c.r2Phase, 'COOLDOWN');
});

check('CTRLV2-07 flag sequence clamp-raise-insert-release-retract, open denied early', () => {
  const c = toRun();
  let out = c.tick(20, { square: true }, baseFb);
  assert.ok(out.locks.includes('S2_OPEN_DENIED_NOT_AT_INSERT_OR_STOW'));
  c.tick(20, {}, baseFb);
  out = c.tick(20, { l1: true }, baseFb);
  assert.equal(out.servo.S4Dir, 1); assert.equal(c.flagPhase, 'RAISING');
  out = c.tick(20, { l1: true }, { ...baseFb, flagArmDeg: -25 });
  assert.equal(c.flagPhase, 'INSERT_READY');
  c.tick(20, {}, { ...baseFb, flagArmDeg: -25 });
  out = c.tick(20, { square: true }, { ...baseFb, flagArmDeg: -25 });
  assert.equal(out.servo.S2Clamp, 'open'); assert.equal(c.flagPhase, 'RELEASED');
  c.tick(300, {}, { ...baseFb, flagArmDeg: -25 });
  out = c.tick(20, { l2: true }, { ...baseFb, flagArmDeg: -25 });
  assert.equal(out.servo.S4Dir, -1); assert.equal(c.flagPhase, 'RETRACTING');
});

check('CTRLV31-08 climb sequence guards pin/latch/preload/retracted', () => {
  const c = toRun();
  const fb0 = { ...baseFb, pinLeftGreen: true, pinRightGreen: true, latchLeftGreen: true, latchRightGreen: true, mastTravelMm: 0 };
  c.tick(20, { select: true }, fb0);
  assert.equal(c.state, 'CLIMB_PREP');
  let out = c.tick(20, { ly: 1, r1: true }, fb0);
  assert.ok(out.drive.vMps <= 0.08); assert.equal(out.tt.M3, 0);
  c.tick(20, {}, fb0);
  c.tick(20, { select: true }, { ...fb0, pinLeftGreen: false });
  assert.equal(c.state, 'CLIMB_PREP'); // pin home not green: deploy denied
  c.tick(20, {}, fb0);
  c.tick(20, { select: true }, fb0);
  assert.equal(c.state, 'DEPLOY_MAST');
  out = c.tick(20, { triangle: true }, fb0);
  assert.equal(out.tt.M4, 0); assert.equal(c.camDetent, 'DEPLOY'); assert.equal(out.servo.S5CamAngleDeg, -40);
  out = c.tick(400, { triangle: true }, { ...fb0, mastTravelMm: 130 });
  assert.ok(out.tt.M4 < 0); // dual-spool reverse extends
  c.tick(20, {}, { ...fb0, mastTravelMm: 260 });
  c.tick(20, { select: true }, { ...fb0, mastTravelMm: 260, pinLeftGreen: false });
  assert.equal(c.state, 'LOCK_EXTENDED');
  c.tick(20, {}, fb0);
  out = c.tick(20, { select: true }, { ...fb0, pinRightGreen: false });
  assert.equal(c.state, 'LOCK_EXTENDED');
  assert.ok(out.locks.includes('HOOK_CAPTURE_DENIED_PINS_NOT_GREEN'));
  c.tick(20, {}, fb0);
  c.tick(20, { select: true }, fb0);
  assert.equal(c.state, 'HOOK_CAPTURE');
  c.tick(20, {}, fb0);
  c.tick(20, { select: true }, { ...fb0, latchLeftGreen: false });
  assert.equal(c.state, 'HOOK_CAPTURE');
  c.tick(20, {}, fb0);
  c.tick(20, { select: true }, fb0);
  assert.equal(c.state, 'PRELOAD');
  out = c.tick(20, { triangle: true }, { ...fb0, latchRightGreen: false });
  assert.equal(out.tt.M4, 0);
  out = c.tick(20, { triangle: true }, fb0);
  assert.ok(out.tt.M4 > 0);
  c.tick(20, {}, fb0);
  out = c.tick(20, { select: true }, { ...fb0, cablePreloadOk: false });
  assert.equal(c.state, 'PRELOAD');
  c.tick(20, {}, fb0);
  c.tick(20, { select: true }, { ...fb0, cablePreloadOk: true });
  assert.equal(c.state, 'LIFT_RELEASE');
  c.tick(20, { triangle: true }, { ...fb0, cablePreloadOk: true });
  out = c.tick(400, { triangle: true }, { ...fb0, cablePreloadOk: true });
  assert.equal(c.camDetent, 'LIFT_RELEASE'); assert.equal(out.servo.S5CamAngleDeg, -35);
  assert.equal(out.tt.M4, 0); // pins not confirmed retracted
  assert.ok(out.locks.includes('LIFT_DENIED_PINS_NOT_CONFIRMED_RETRACTED'));
  out = c.tick(20, { triangle: true }, { ...fb0, pinLeftRetracted: true, pinRightRetracted: true, liftMm: 0 });
  assert.ok(out.tt.M4 > 0);
  out = c.tick(20, { triangle: true }, { ...fb0, pinLeftRetracted: true, pinRightRetracted: true, liftMm: 6 });
  assert.equal(c.state, 'LIFT');
});

check('CTRLV2-09 lift M4 only after S5 cam settle, release returns HOLD', () => {
  const c = toRun();
  c.state = 'LIFT';
  let out = c.tick(20, { triangle: true }, { ...baseFb, liftMm: 10 });
  assert.equal(out.tt.M4, 0); assert.equal(out.servo.moving, 'S5'); assert.equal(c.camDetent, 'LIFT');
  out = c.tick(400, { triangle: true }, { ...baseFb, liftMm: 10 });
  assert.ok(out.tt.M4 > 0);
  out = c.tick(20, {}, { ...baseFb, liftMm: 10 });
  assert.equal(out.tt.M4, 0); assert.equal(c.camDetent, 'HOLD');
});

check('CTRLV2-10 lower denied without lower-path confirm, traverse locked out', () => {
  const c = toRun();
  c.state = 'LIFT';
  let out = c.tick(20, { cross: true }, { ...baseFb, liftMm: 40, lowerPathConfirmed: false });
  assert.equal(out.tt.M4, 0); assert.equal(c.camDetent, 'HOLD');
  assert.ok(out.locks.includes('LOWER_DENIED_NO_LOWER_PATH_CONFIRM'));
  c.tick(20, {}, baseFb);
  out = c.tick(20, { select: true }, { ...baseFb, liftMm: 40 });
  assert.ok(out.locks.includes('TOP_HOLD_DENIED_NOT_CONFIRMED_TRAVERSE_LOCKED_OUT'));
  assert.equal(CONTROL_CONFIG.traverseEnabled, false);
});

check('CTRLV31-11 controlled lower then grounded returns UNLOAD_UNHOOK', () => {
  const c = toRun();
  c.state = 'LIFT';
  c.tick(20, { cross: true }, { ...baseFb, liftMm: 40, lowerPathConfirmed: true });
  let out = c.tick(400, { cross: true }, { ...baseFb, liftMm: 40, lowerPathConfirmed: true });
  assert.ok(out.tt.M4 < 0); assert.equal(c.state, 'LOWER');
  out = c.tick(20, {}, { ...baseFb, liftMm: 0, lowerPathConfirmed: true, groundedConfirmed: true });
  assert.equal(c.state, 'UNLOAD_UNHOOK'); assert.equal(c.camDetent, 'HOLD');
});

check('CTRLV2-12 link loss mid-macro cancels, recovery neutral+Start, no motion tick', () => {
  const c = toRun(); presetR1(c);
  c.tick(20, { circle: true }, baseFb);
  assert.equal(c.s3Phase, 'OPEN');
  let out = c.tick(200, { linkOk: false, ly: 1, r1: true }, baseFb);
  assert.equal(c.state, 'RECOVERY_HOLD');
  assert.equal(out.drive.vMps, 0); assert.equal(out.tt.M3, 0); assert.equal(out.servo.S3Gate, 'closed');
  out = c.tick(20, { ly: 1 }, baseFb);
  assert.equal(c.state, 'RECOVERY_HOLD');
  c.tick(400, {}, baseFb);
  out = c.tick(20, { start: true, ly: 1 }, baseFb);
  assert.equal(c.state, 'RECOVERY_HOLD');
  c.tick(400, {}, baseFb);
  out = c.tick(20, { start: true }, baseFb);
  assert.equal(c.state, 'RUN'); assert.equal(out.drive.vMps, 0); assert.equal(c.s3Phase, 'LOCKOUT');
});

check('CTRLV2-13 link loss suspended holds cam, resumes LIFT without auto M4', () => {
  const c = toRun();
  c.state = 'LIFT'; c.camDetent = 'LIFT';
  let out = c.tick(200, { linkOk: false, triangle: true }, { ...baseFb, liftMm: 50 });
  assert.equal(c.state, 'RECOVERY_HOLD'); assert.equal(c.camDetent, 'HOLD'); assert.equal(out.tt.M4, 0);
  c.tick(400, {}, baseFb);
  out = c.tick(20, { start: true }, { ...baseFb, liftMm: 50 });
  assert.equal(c.state, 'LIFT'); assert.equal(out.tt.M4, 0);
  out = c.tick(20, { triangle: true }, { ...baseFb, liftMm: 50 });
  assert.equal(out.tt.M4, 0); // cam settle first
});

check('CTRLV2-14 abort hold denied while suspended', () => {
  const c = toRun();
  c.state = 'LIFT';
  const out = c.tick(900, { select: true }, { ...baseFb, liftMm: 50 });
  assert.equal(c.state, 'LIFT');
  assert.ok(out.locks.includes('ABORT_DENIED_SUSPENDED_USE_CONTROLLED_LOWER'));
});

check('CTRLV2-15 match clock continues in recovery and END_HOLD locks motion', () => {
  const c = toRun();
  c.matchMs = 179_900;
  c.tick(200, { linkOk: false }, baseFb);
  assert.equal(c.state, 'END_HOLD');
  const out = c.tick(20, { ly: 1, r1: true, triangle: true }, baseFb);
  assert.equal(out.drive.vMps, 0); assert.equal(out.tt.M3, 0); assert.equal(out.tt.M4, 0);
});

check('CTRLV31-16 top hold, unload, retract, safe; traverse locked', () => {
  const c = toRun();
  const fb0 = { ...baseFb, pinLeftGreen: true, pinRightGreen: true, latchLeftGreen: true, latchRightGreen: true, mastTravelMm: 260, liftMm: 80 };
  c.state = 'LIFT';
  c.tick(20, { select: true }, fb0);
  assert.equal(c.state, 'LIFT'); // top not confirmed
  c.tick(20, {}, fb0);
  c.tick(20, { select: true }, { ...fb0, topHoldConfirmed: true });
  assert.equal(c.state, 'TOP_HOLD');
  c.tick(20, {}, fb0);
  let out = c.tick(20, { select: true }, fb0);
  assert.ok(out.locks.includes('TRAVERSE_LOCKED_OUT_NO_PROVEN_DRIVE'));
  c.tick(20, {}, fb0);
  c.tick(20, { cross: true }, { ...fb0, lowerPathConfirmed: true });
  assert.equal(c.state, 'LOWER');
  c.tick(20, { cross: true }, { ...fb0, lowerPathConfirmed: true });
  out = c.tick(400, { cross: true }, { ...fb0, lowerPathConfirmed: true });
  assert.ok(out.tt.M4 < 0);
  c.tick(20, {}, { ...fb0, liftMm: 0, groundedConfirmed: true, lowerPathConfirmed: true });
  assert.equal(c.state, 'UNLOAD_UNHOOK');
  c.tick(20, {}, fb0);
  out = c.tick(20, { select: true }, { ...fb0, hookUnloadedConfirmed: false });
  assert.equal(c.state, 'UNLOAD_UNHOOK');
  c.tick(20, {}, fb0);
  c.tick(20, { select: true }, { ...fb0, hookUnloadedConfirmed: true });
  assert.equal(c.state, 'RETRACT');
  c.tick(20, { cross: true }, fb0);
  out = c.tick(400, { cross: true }, fb0);
  assert.ok(out.tt.M4 > 0); // forward retracts dual-spool
  c.tick(20, {}, { ...fb0, mastTravelMm: 0 });
  c.tick(20, { select: true }, { ...fb0, mastTravelMm: 0 });
  assert.equal(c.state, 'RUN');
});

check('CTRLV31-17 abort before suspension goes RETRACT not RUN when mast out', () => {
  const c = toRun();
  c.state = 'PRELOAD';
  const fb0 = { ...baseFb, mastTravelMm: 260, liftMm: 0 };
  c.tick(900, { select: true }, fb0);
  assert.equal(c.state, 'RETRACT');
  const c2 = toRun(); c2.state = 'CLIMB_PREP';
  c2.tick(900, { select: true }, { ...baseFb, mastTravelMm: 0, liftMm: 0 });
  assert.equal(c2.state, 'RUN');
});

check('CTRLV31-18 S5 angles -40/-35/0/25/50 and pin margin config', () => {
  assert.deepEqual({ ...CONTROL_CONFIG.s5CamAnglesDeg },
    { DEPLOY: -40, LIFT_RELEASE: -35, HOLD: 0, LIFT: 25, LOWER: 50 });
  assert.equal(CONTROL_CONFIG.traverseEnabled, false);
});

console.log(`\nTOTAL pass=${pass} fail=${process.exitCode ? '>=1' : 0}`);
