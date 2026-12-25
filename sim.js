// HG1 R4 kinematics simulation core (SIM_UNCALIBRATED, not physics-validated).
// Units mm, s. Chot 24/12: 2 yellow D65 direct TT 1:120 (83rpm/5V=0.282m/s no-load) + 2 front ball casters D25.
// ThingBlock 0.6+: M1 left, M2 right, M3 intake, M4 lift, S1-S5. TT design <=6V (not 8.4V).
// M3 TT 1:120 step-up GT2 48:20=2.4: belt shaft 199.2rpm/5V, belt paper 0.226m/s; torque at belt ~0.35kg.cm (page 1.0/2.4*0.85), jam test required.
// partial-11: 0.226m/s la so GIAY, chua bench tai/dong/ket
// (jam + load) BAT BUOC truoc khi khai toc do thu. Khong ghi 0.20 la dat.
// Axes: X left, Y up, Z forward. Differential drive, no strafe.
export const BELT_SPEED = { targetMps: 0.20, paperMps: 0.226, achievedMps: null, targetMetPaper: true,
  benchVerified: false, benchJamRequired: true }; // paper = tinh toan 48:20, CHUA do bench
export const LIMITS = { vFwd: 280, vRev: 180, accel: 750, yawRate: 1.2, yawAccel: 3,
  belt: 226, intakeSparse: 226, intakeDense: 100, // paper 0.226 partial-11, bench BLOCKED
  linkTimeoutMs: 150, linkStopTargetMs: 200, matchS: 180, armS: 10 };
// Chassis: caster doi z=+105 -> +87 (PL-04 90+-3), wheelbase 175 -> 157 (NHIEMVU=6 partial-8, model.json khop). K half-track 128 GIU NGUYEN.
export const CHASSIS = { halfTrackMm: 128, driveZMm: -70, casterXmm: 115,
  casterZCurrentMm: 87, casterZPlannedMm: 87,
  wheelbaseCurrentMm: 157, wheelbasePlannedMm: 157 };
export const RATIOS = { drive: 1, m3StepUp: 48/20, elevator: 34/34, topJack: 20/20,
  roller: 28/20, flag: 30/20, winch: 96/16, s1Boost: 25/20 };
export const SERVO_TRAVEL = { designDeg: 120, S1ChuteDeg: 139.61, S1ServoDeg: 139.61*20/25, S4ArmDeg: 65, S4ServoDeg: 65*30/20, S5DesignDeg: 60 };
// stopOffsetMm (partial-9, do tu model gom offset phap tuyen23 + truc z90): ~116 (cam/R1), ~174 (R2),
// ~181 (R3) mm -> diem dung xe rieng tung dich, chenh toi ~80mm; R2/R3 dung xa hon
// cam/R1 ~69/~80mm. So ~, chua do bench; approach ghi cach dung tuong doi, khong
// dung chung mot diem dung cho moi dich.
export const PRESETS = { // chute angle deg from +Z horizontal, target groove height mm
  fire: { angle: -57.61, height: 38, points: 5, color: 'orange', stopOffsetMm: 116,
    approach: 'dung gan dich nhat (tam ngang ~116mm), mang doc -57.61deg' },
  r1:   { angle: -57.61, height: 15, points: 5, color: 'green', stopOffsetMm: 116,
    approach: 'dung gan nhu cam (tam ngang ~116mm), mang doc -57.61deg' },
  r2:   { angle: -23.58, height: 95, points: 10, color: 'green', stopOffsetMm: 174,
    approach: 'dung xa hon cam/R1 ~69mm (tam ngang ~174mm), mang -23.58deg' },
  r3:   { angle: -11.86, height: 130, points: 15, color: 'green', stopOffsetMm: 181,
    approach: 'dung xa nhat, xa hon cam/R1 ~80mm (tam ngang ~181mm), mang -11.86deg' },
  stow: { angle: 82, height: null, points: 0, color: null, stopOffsetMm: null,
    approach: 'gap mang, khong nha bong' } };

// Ball intake path polyline (robot frame): ground -> roller -> belt -> top -> tray slot area
// Audit partial-7: centres follow mouth/PET comb -> roller compression -> paddle pocket
// (ball centre 28mm from belt axis, back plate face at 8mm, paddle tip 30.82mm)
// -> stripper fingers -> hopper flap/funnel -> tray. No floor/top solid crossing.
export const BALL_PATH = [
  [0, 20, 210], [0, 20, 140], [0, 22, 105], [0, 20, 52], [0, 48, 38], [0, 76.4, 29.7],
  [0, 132.9, -0.4], [0, 189.4, -30.4], [0, 231.8, -52.9], [0, 238, -45],
  [0, 228, -5], [0, 222, 30]];
const segLen = [];
let pathLen = 0;
for (let i = 1; i < BALL_PATH.length; i++) {
  const a = BALL_PATH[i-1], b = BALL_PATH[i];
  const l = Math.hypot(b[0]-a[0], b[1]-a[1], b[2]-a[2]); segLen.push(l); pathLen += l;
}
export const PATH_LEN = pathLen;
export function pathPoint(s) {
  s = Math.max(0, Math.min(pathLen, s));
  let acc = 0;
  for (let i = 0; i < segLen.length; i++) {
    if (s <= acc + segLen[i] || i === segLen.length - 1) {
      const t = segLen[i] ? (s - acc) / segLen[i] : 0;
      const a = BALL_PATH[i], b = BALL_PATH[i+1];
      return [a[0]+(b[0]-a[0])*t, a[1]+(b[1]-a[1])*t, a[2]+(b[2]-a[2])*t];
    }
    acc += segLen[i];
  }
}
export const TRAY_SLOTS = [];
for (let r = 0; r < 2; r++) for (let c = 0; c < 4; c++)
  TRAY_SLOTS.push([-66 + c*44, r === 0 ? 228 : 219, -28 + r*52]); // sloped PET bottom

export function scoreMatch({ orange=0, r1=0, r2=0, r3=0, flag=false, wrong=0, climb=[] }) {
  const grooves = (r1>0) + (r2>0) + (r3>0);
  const flagPts = flag ? (grooves === 3 ? 40 : 20) : 0;
  const S = 5*orange + 5*r1 + 10*r2 + 15*r3 + flagPts - 3*wrong;
  // climb: one entry per robot = its HIGHEST level only {0,.05,.10,.20}; sum across robots
  const levels = climb.slice(0,4).map(v => [0,.05,.10,.20].reduce((best,l)=>Math.abs(l-v)<Math.abs(best-v)?l:best,0));
  const M = 1 + levels.reduce((a,b) => a+b, 0);
  return { S, M, total: Math.max(0, Math.ceil(S*M)) };
}

export class Sim {
  constructor() { this.reset(); }
  reset() {
    this.t = 0; this.state = 'BOOT_NEUTRAL'; this.armT = 0;
    this.pose = { x: 0, z: 0, heading: 0, y: 0, barX: 0 };
    this.v = 0; this.omega = 0; this.lateralV = 0;
    this.cmd = { fwd: 0, turn: 0, intake: 0 };
    this.linkAgeMs = 0; this.linkLost = false; this.needsNeutral = false;
    this.paused = false; this.powerOn = true;
    this.wheelAngle = [0, 0]; this.rollerAngle = 0; this.beltS = 0;
    this.balls = []; this.tray = []; this.nextBallId = 1;
    this.chuteAngle = 82; this.chuteTarget = 82; this.gate = 0; // 0 closed 1 open
    this.preset = 'stow'; this.flagArm = -90; this.flagArmTarget = -90; // deg, -90 stowed down
    this.clamp = 1; this.flagHeld = true; this.flagInserted = false;
    this.mast = 0; this.mastTarget = 0; // 0 stowed .. 1 extended
    // S5 KHONG giu tai (NHIEMVU=6): coc khoa (pawl) an truc tiep vao tang/banh 96
    // giu tai thu dong; servo S5 chi gat cam dong/mo coc, duong tai khong qua servo.
    this.hookLocked = false; this.pawlLocked = false;
    this.lift = 0; this.traverse = 0; this.assisted = false;
    this.score = { orange:0, r1:0, r2:0, r3:0, flag:false, wrong:0, climb:[] };
    this.events = []; this.error = '';
    this.act = { M1:0,M2:0,M3:0,M4:0,S1:0,S2:0,S3:0,S4:0,S5:0 };
  }
  log(e) { this.events.push({ t: +this.t.toFixed(2), e }); }
  arm() { if (this.state === 'BOOT_NEUTRAL') { this.state = 'ARMED_WAIT'; this.armT = 0; this.log('ARMED_WAIT'); } }
  startMatch() { if (this.state === 'ARMED_WAIT' && this.armT >= LIMITS.armS) { this.state = 'RUN'; this.t = 0; this.log('RUN'); } }
  // Failsafe PS2 (NHIEMVU=6): mat link >150ms (muc tieu dung <=200ms) -> neutral
  // moi motor, khoa co giu tai. Noi lai KHONG tu chay lai: phai nhan frame neutral
  // (fwd=turn=intake=0) truoc, lenh khac neutral bi bo qua cho toi khi neutral.
  setCmd(c) {
    this.linkAgeMs = 0;
    if (this.needsNeutral) {
      const next = { ...this.cmd, ...c };
      if (next.fwd === 0 && next.turn === 0 && next.intake === 0) {
        this.cmd = { fwd:0, turn:0, intake:0 };
        this.needsNeutral = false; this.linkLost = false;
        this.log('LINK_OK neutral received, operator may drive again');
      } else {
        this.cmd = { fwd:0, turn:0, intake:0 }; // bo lenh, khong xep hang
        this.log('LINK_RECONNECT non-neutral ignored, waiting neutral');
      }
      return;
    }
    Object.assign(this.cmd, c); this.linkLost = false;
  }
  feedLink(dtMs) {
    this.linkAgeMs += dtMs;
    if (this.linkAgeMs > LIMITS.linkTimeoutMs && !this.linkLost) {
      this.linkLost = true; this.needsNeutral = true;
      this.cmd = { fwd:0, turn:0, intake:0 };
      // khong tha bong/co/tai: gate, clamp, hookLocked, pawlLocked giu nguyen
      this.log(`LINK_LOST >${LIMITS.linkTimeoutMs}ms motors neutral (target stop <=${LIMITS.linkStopTargetMs}ms), pawl/hook/clamp hold`);
    }
  }
  // Hold noi bo mo phong (khong phai nut Pause thi dau): dong bang toan bo trang thai (bong, cong, co, tai, dong ho),
  // khong tha gi; resume tiep tuc dung cho dang do.
  pause() { if (!this.paused) { this.paused = true; this.log('PAUSE state held (ball/flag/load not released)'); } }
  resume() { if (this.paused) { this.paused = false; this.log('RESUME'); } }
  // Mat dien: motor/servo mat lenh nhung coc khoa co + moc + kep giu nguyen,
  // khong tu nha. Cap dien lai khong tu chay: can neutral nhu noi lai PS2.
  powerLoss() {
    this.powerOn = false; this.cmd = { fwd:0, turn:0, intake:0 };
    this.log('POWER_LOSS pawl/hook/clamp hold mechanically, no auto-release');
  }
  powerRestore() {
    this.powerOn = true; this.needsNeutral = true; this.linkLost = true;
    this.cmd = { fwd:0, turn:0, intake:0 };
    this.log('POWER_OK waiting neutral, no auto-restart');
  }
  // Coc khoa tang/banh 96: S5 chi gat cam. Dong coc truoc khi nang; mo coc khi
  // dang treo tai (lift>0) chi duoc neu co support xac nhan, khong thi chan.
  engagePawl() { this.pawlLocked = true; this.log('PAWL locked on drum/gear96 (S5 cam only, servo not load-bearing)'); }
  releasePawl(supported=false) {
    if (this.lift > 0 && !supported) { this.log('PAWL release blocked: load suspended, no support'); return false; }
    this.pawlLocked = false; this.log('PAWL released by S5 cam'); return true;
  }
  spawnBall(color='green') {
    if (this.balls.length + this.tray.length >= 12) return null;
    const b = { id: this.nextBallId++, color, s: 0, state: 'path', pos: pathPoint(0) };
    this.balls.push(b); return b;
  }
  discharge(preset) {
    if (this.paused || !this.powerOn || this.linkLost) { this.error = 'Đang pause/mất điện/mất link — không mở cổng'; return false; }
    if (!this.tray.length) { this.error = 'Khay trống'; return false; }
    this.preset = preset; this.chuteTarget = PRESETS[preset].angle;
    if (Math.abs(this.chuteAngle - this.chuteTarget) > 1) { this.pendingDischarge = preset; this.log(`DISCHARGE ${preset} waiting chute align (gate closed)`); return true; }
    const b = this.tray.shift();
    b.state = 'funnel'; b.s = 0; b.from = TRAY_SLOTS[b.slot || 0].slice(); b.pos = b.from.slice();
    this.balls.push(b);
    this.gate = 1; this.act.S3 = 1;
    this.log(`DISCHARGE ${preset} ball#${b.id} ${b.color} stopOffset~${PRESETS[preset].stopOffsetMm}mm (${PRESETS[preset].approach})`);
    return true;
  }
  step(dt) {
    // Hold noi bo / mat dien: giu nguyen trang thai, khong chuyen dong, khong tha
    // bong/co/tai, dong ho tran cung dung (pause) / khoa co giu (mat dien).
    if (this.paused || !this.powerOn) {
      this.act = { M1:0,M2:0,M3:0,M4:0,S1:0,S2:this.clamp,S3:this.gate,S4:0,S5:0 };
      return this;
    }
    if (this.state === 'ARMED_WAIT') { this.armT += dt; }
    const running = ['RUN','CLIMB_PREP','CLIMB_DEPLOY','CLIMB_LATCH','CLIMB_LIFT','CLIMB_TRAVERSE'].includes(this.state);
    if (running) {
      this.t += dt;
      if (this.t >= LIMITS.matchS) { this.state = 'END_HOLD'; this.cmd = {fwd:0,turn:0,intake:0}; this.log('END_HOLD 180s'); }
    }
    const active = running && !this.linkLost;
    // drive: differential only, lateral velocity identically zero (no strafe)
    const vT = active ? (this.cmd.fwd >= 0 ? this.cmd.fwd*LIMITS.vFwd : this.cmd.fwd*LIMITS.vRev) : 0;
    const oT = active ? this.cmd.turn * LIMITS.yawRate : 0;
    const dv = Math.max(-LIMITS.accel*dt, Math.min(LIMITS.accel*dt, vT - this.v));
    this.v += dv;
    const dom = Math.max(-LIMITS.yawAccel*dt, Math.min(LIMITS.yawAccel*dt, oT - this.omega));
    this.omega += dom;
    this.lateralV = 0;
    this.pose.heading += this.omega * dt;
    this.pose.x += Math.sin(this.pose.heading) * this.v * dt;
    this.pose.z += Math.cos(this.pose.heading) * this.v * dt;
    const K = CHASSIS.halfTrackMm; // 128 giu nguyen; caster z87, wheelbase 157
    const vL = this.v - this.omega*K, vR = this.v + this.omega*K;
    this.wheelAngle[0] += vL/32.5*dt; this.wheelAngle[1] += vR/32.5*dt; // D65 wheels
    this.act.M1 = vL/LIMITS.vFwd; this.act.M2 = vR/LIMITS.vFwd;
    // intake belt + balls along path with spacing >= 42mm (no overlap, continuous)
    const beltV = active ? this.cmd.intake * LIMITS.belt : 0; // paper 0.226m/s partial-11, bench BLOCKED
    this.act.M3 = active ? this.cmd.intake : 0;
    this.beltS = (this.beltS + beltV*dt) % 512;
    this.rollerAngle -= (beltV/10.8225)*(20/28)*dt; // lower shaft -> 20:20 jack -> 20:28 reverse spur
    const pathBalls = this.balls.filter(b => b.state === 'path').sort((a,b) => b.s - a.s);
    let limit = PATH_LEN;
    for (const b of pathBalls) {
      b.s = Math.min(limit, b.s + beltV*dt);
      if (b.s >= PATH_LEN - 0.01 && this.tray.length < 8) {
        b.state = 'tray'; b.slot = this.tray.length; this.tray.push(b);
        this.balls.splice(this.balls.indexOf(b), 1);
        this.log(`TRAY ball#${b.id} count=${this.tray.length}`);
      } else { b.pos = b.s < 0 ? [0,20,210-b.s] : pathPoint(b.s); limit = b.s - 42; }
    }
    // chute servo + gate + discharged ball along chute then fall to target
    // Mat link: servo giu lenh cuoi (khong quet, khong tha mu); bong da roi van
    // theo trong luc. Hold noi bo/mat dien da dong bang o dau step().
    const servoActive = !this.linkLost;
    const dAng = this.chuteTarget - this.chuteAngle;
    const stepA = servoActive ? Math.max(-90*dt, Math.min(90*dt, dAng)) : 0;
    this.chuteAngle += stepA; this.act.S1 = stepA ? Math.sign(stepA) : 0;
    if (this.pendingDischarge && Math.abs(this.chuteAngle - this.chuteTarget) <= 1) { const pr=this.pendingDischarge; this.pendingDischarge=null; this.discharge(pr); }
    if (servoActive && this.gate > 0 && Math.abs(dAng) < 1 && !this.balls.some(b=>b.state==='funnel'||(b.state==='chute'&&b.s<=132))) this.gate = Math.max(0, this.gate - dt*2);
    for (const b of [...this.balls]) {
      if (b.state === 'funnel') {
        b.s += 260*dt;
        const pts = [b.from, [0,213,70], [0,213,92]];
        const l1 = Math.hypot(pts[1][0]-pts[0][0],pts[1][1]-pts[0][1],pts[1][2]-pts[0][2]);
        const l2 = 22;
        if (b.s < l1) { const t=b.s/l1; b.pos=pts[0].map((v,i)=>v+(pts[1][i]-v)*t); }
        else if (b.s < l1+l2) { const t=(b.s-l1)/l2; b.pos=pts[1].map((v,i)=>v+(pts[2][i]-v)*t); }
        else { b.state='chute'; b.s=0; this.log(`FUNNEL ball#${b.id} through H03 opening to chute mouth gate`); }
        continue;
      }
      if (b.state !== 'chute') continue;
      b.s += 260*dt;
      const a = this.chuteAngle*Math.PI/180;
      if (b.s <= 180) b.pos = [0, 190 + Math.sin(a)*b.s + 23*Math.cos(a), 90 + Math.cos(a)*b.s - 23*Math.sin(a)];
      else {
        b.pos[1] -= 900*dt; b.pos[2] += 120*dt;
        const targetY = PRESETS[this.preset].height + 20;
        if (b.pos[1] <= targetY) {
          b.pos[1] = targetY; b.state = 'scored';
          const p = PRESETS[this.preset];
          if (b.color === p.color) this.score[this.preset === 'fire' ? 'orange' : this.preset]++;
          else this.score.wrong++;
          this.log(`SCORED ${this.preset} ${b.color} total=${scoreMatch(this.score).total}`);
          this.balls.splice(this.balls.indexOf(b), 1);
        }
      }
    }
    // flag arm (mat link: giu nguyen, kep co khong tu mo)
    const dF = this.flagArmTarget - this.flagArm;
    const stepF = servoActive ? Math.max(-60*dt, Math.min(60*dt, dF)) : 0;
    this.flagArm += stepF; this.act.S4 = stepF ? Math.sign(stepF) : 0;
    // mast / lift / traverse. S5 chi gat cam coc, KHONG giu tai: nang/dich chi
    // khi hookLocked VA pawlLocked (coc an tang/banh 96); thieu mot trong hai
    // thi M4 khong nang. Mat link/dien: lift giu nguyen nho coc, khong tut.
    const dM = this.mastTarget - this.mast;
    const stepM = servoActive ? Math.max(-0.25*dt, Math.min(0.25*dt, dM)) : 0;
    this.mast += stepM; this.act.S5 = stepM ? Math.sign(stepM) : 0;
    if (this.state === 'CLIMB_LIFT' && this.hookLocked && this.pawlLocked && active) {
      this.lift = Math.min(80, this.lift + 7.2*dt); this.pose.y = this.lift; this.act.M4 = 0.6;
    } else this.act.M4 = 0;
    if (this.state === 'CLIMB_TRAVERSE' && this.hookLocked && this.pawlLocked && this.lift >= 79 && active) {
      this.traverse = Math.min(500, this.traverse + 20*dt);
      this.pose.barX = this.traverse;
      if (this.traverse >= 500 && !this.score.climb.includes(0.20)) {
        this.score.climb = [0.20]; this.log('TRAVERSE Nước reached (assisted kinematics, PROVISIONAL clutch)');
      }
    }
    this.act.S2 = this.clamp; this.act.S3 = this.gate;
    return this;
  }
  // ---- scripted demos (same step function, no teleport) ----
  demoDrive() { this.arm(); this.armT = 99; this.startMatch(); this.setCmd({fwd:1,turn:0}); }
  demoIntake(n=8, color='green') {
    this.arm(); this.armT = 99; this.startMatch();
    for (let i=0;i<n;i++) this.spawnBall(color);
    // stagger balls along path entrance queue by spacing them behind s=0 handled in step limit
    this.balls.forEach((b,i)=>{ b.s = -i*46; b.pos = pathPoint(Math.max(0,b.s)); });
    this.setCmd({intake:1});
  }
  demoFlag() { this.arm(); this.armT = 99; this.startMatch(); this.flagArmTarget = -25; }
  demoClimb() {
    this.arm(); this.armT = 99; this.startMatch();
    this.state = 'CLIMB_PREP'; this.mastTarget = 1;
  }
}
export function runUntil(sim, seconds, dt=1/60, onStep=null) {
  const n = Math.round(seconds/dt);
  for (let i=0;i<n;i++){ sim.step(dt); if(onStep) onStep(sim,i); }
  return sim;
}
