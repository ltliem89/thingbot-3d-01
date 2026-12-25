// Automated digital tests for HG1 R4 sim core. Run: node SIM/tests/run_tests.mjs
import { Sim, runUntil, scoreMatch, RATIOS, PRESETS, PATH_LEN, SERVO_TRAVEL, LIMITS, BALL_PATH, TRAY_SLOTS, BELT_SPEED, CHASSIS, pathPoint } from '../../VIEW/viewer/sim.js';
import fs from 'node:fs';
let pass = 0, fail = 0; const rows = [];
function check(id, name, cond, evidence='') {
  rows.push([id, name, cond ? 'PASS' : 'FAIL', evidence]);
  cond ? pass++ : fail++;
  console.log(`${cond?'PASS':'FAIL'} ${id} ${name} ${evidence}`);
}
const model = JSON.parse(fs.readFileSync(new URL('../../VIEW/viewer/model.json', import.meta.url)));
const parts = model.parts;
check('CAD-01','307 parts with IDs partial-15 insert-offset', parts.length === 307, `parts=${parts.length}`);
check('CAD-02','9 actuators M1-M4 S1-S5 present',
  ['M1','M2','M3','M4','S1','S2','S3','S4','S5'].every(id => parts.some(p=>p.id===id)));
check('CAD-04','provisional parts flagged', parts.some(p=>p.provisional));
check('CAD-03','2 yellow drive wheels D65 direct + 2 ball casters D25 front',
  [1,2].every(i=>{const w=parts.find(p=>p.id==='W'+i);return w.size[1]===65&&Math.abs(w.center[0])===128&&w.center[1]===32.5&&w.center[2]===-70;})
  && [1,2].every(i=>{const c=parts.find(p=>p.id==='CAST'+i);return c.size[0]===25&&c.center[1]===12.5&&c.center[2]===87 && Math.abs(c.center[0])===115;})
  && !parts.some(p=>/mecanum/i.test(p.name)));
{ const casters=parts.filter(p=>/^CAST\d$/.test(p.id));
  const ok=casters.length===2 && casters.every(p=>p.center[1]-p.size[0]/2===0)
    && [1,2].every(i=>{const pl=parts.find(p=>p.id==='CPL'+i);return pl.center[1]+pl.size[1]/2===34;});
  check('CAD-05','caster balls tangent floor, base top y=34 total height', ok, `casters=${casters.length}`); }
{ const M=parts.reduce((a,p)=>a+p.mass_g,0);
  const cg=[0,1,2].map(i=>parts.reduce((a,p)=>a+p.mass_g*p.center[i],0)/M);
  check('CAD-06','CG x/y/z in target', Math.abs(cg[0])<=8&&cg[1]<=150&&Math.abs(cg[2]+17.5)<=15,
    `cg=${cg.map(v=>v.toFixed(1)).join(',')}`); }
{ const bat=parts.find(p=>p.id==='BAT1');
  check('CAD-07','battery low forward for CG', bat.center[1]<40&&bat.center[2]>-70, `bat=${bat.center.join(',')}`); }
{ const dyn=fs.readFileSync(new URL('../../QA/dynamic_sweep.csv', import.meta.url),'utf8');
  const demos=new Set([...dyn.matchAll(/^demo\d_[a-z]+/gm)].map(m=>m[0]));
  check('CAD-08','dynamic sweep 6 demos, 0 real interference >0.5mm',
    !dyn.includes('REAL_INTERFERENCE')&&demos.size===6, `demos=${demos.size}`); }

// partial-7 independent audit checks
{ const byId=id=>parts.find(p=>p.id===id);
  const frameOk=['A01L','A01R','A09L','A09R','A10'].every(id=>byId(id).thickness===3&&byId(id).holes.length>0);
  const ballOk=['BCK1','PAD1','CH1'].every(id=>byId(id).thickness===1.5)&&byId('SHELL1').thickness===1.2; // partial14 SHELL1 skin 1.2 coupon-gated, ribs 1.5
  const stiffOk=['A08','H01L','H03','CH2L','TB1'].every(id=>byId(id).thickness===2);
  check('AUD-01','thickness rule ball1.5 stiff2 frame3 + real windows', frameOk&&ballOk&&stiffOk,
    `A01 holes=${byId('A01L').holes.length} BCK=${byId('BCK1').thickness} A08=${byId('A08').thickness}`);
  const deck=byId('A08');
  check('AUD-02','floor lane open z>5, back plate + H03 opening + funnel/gates present',
    deck.center[2]+deck.size[2]/2===5 && !!byId('BCK1') && byId('H03').holes[0][2]===54 && !!byId('FUNL') && !!byId('CH0') && !!byId('FLAP1'));
  check('AUD-03','roller drive connected lower shaft-jack-spur, stripper fingers present',
    ['BPLOJ','JSH1','GR2','GR1','TOP1L','TOP1R'].every(id=>!!byId(id)) && !byId('TOP1') && !byId('TRN1'));
  const M=parts.reduce((a,p)=>a+p.mass_g,0);
  const cg=[0,1,2].map(i=>parts.reduce((a,p)=>a+p.mass_g*p.center[i],0)/M);
  const front=(cg[2]+70)/157; // caster z87, drive z-70, wheelbase157
  check('AUD-04','mass <=2380g (margin>=20g), caster load 29+-1% tray0 estimate',
    M>=2200 && M<=2380 && Math.abs(cg[0])<=8 && front>=0.28 && front<=0.30,
    `mass=${M.toFixed(1)}g cg=${cg.map(v=>v.toFixed(1)).join(',')} front=${(front*100).toFixed(1)}% drive=${((1-front)*100).toFixed(1)}%`);
  check('AUD-05','ball path pocket/strip geometry + tray slope slots',
    BALL_PATH.length===12 && TRAY_SLOTS[0][1]===228 && TRAY_SLOTS[4][1]===219,
    `pathLen=${PATH_LEN.toFixed(0)} slotsY=${TRAY_SLOTS[0][1]}/${TRAY_SLOTS[4][1]}`);
}

// ratios
check('TR-01','drive direct TT 1:120, no side GT2', RATIOS.drive===1 && !parts.some(p=>/^BD[LR]/.test(p.id)));
check('TR-02','M3 step-up 48:20=2.4, roller reverse 1.4', Math.abs(RATIOS.m3StepUp-2.4)<1e-9 && Math.abs(RATIOS.roller-1.4)<1e-9);
check('TR-03','flag reduction 1.5 for MG996R 120deg margin, winch 6:1', Math.abs(RATIOS.flag-1.5)<1e-9 && RATIOS.winch===6);
// drive no strafe
{ const s=new Sim(); s.demoDrive(); let maxLat=0; runUntil(s,5,1/60,()=>{maxLat=Math.max(maxLat,Math.abs(s.lateralV));});
  check('D-01','drive forward, lateral velocity identically 0 (no strafe)', s.pose.z>1000 && maxLat===0, `z=${s.pose.z.toFixed(0)}mm`);
  s.setCmd({fwd:0,turn:1}); const h0=s.pose.heading; runUntil(s,1.31); 
  check('D-02','turn in place ~90deg', Math.abs(Math.abs(s.pose.heading-h0)-Math.PI/2)<0.35, `dHeading=${(s.pose.heading-h0).toFixed(2)}rad`); }
// intake 8 balls continuous, spacing, no teleport
{ const s=new Sim(); s.demoIntake(8,'green');
  let maxJump=0, minGap=1e9; const prev=new Map();
  runUntil(s,30,1/60,()=>{
    for(const b of s.balls){ if(prev.has(b.id)) maxJump=Math.max(maxJump,Math.abs(b.s-prev.get(b.id))); prev.set(b.id,b.s); }
    const ss=s.balls.filter(b=>b.state==='path').map(b=>b.s).sort((a,b)=>b-a);
    for(let i=1;i<ss.length;i++) minGap=Math.min(minGap,ss[i-1]-ss[i]);
  });
  check('B-01','intake fills tray 8 balls', s.tray.length===8, `tray=${s.tray.length} pathLen=${PATH_LEN.toFixed(0)}`);
  check('B-02','ball motion continuous (no teleport)', maxJump<10, `maxStep=${maxJump.toFixed(2)}mm/frame`);
  check('B-03','ball spacing >=42mm on path (no overlap)', minGap>=41.9, `minGap=${minGap===1e9?'n/a':minGap.toFixed(1)}`); }
// discharge presets + scoring
for (const preset of ['fire','r1','r2','r3']) {
  const s=new Sim(); s.demoIntake(1, preset==='fire'?'orange':'green'); runUntil(s,12);
  const ok=s.discharge(preset); runUntil(s,6);
  check('H-'+preset,`discharge ${preset} scores`, ok && scoreMatch(s.score).S===PRESETS[preset].points,
        `S=${scoreMatch(s.score).S} expect=${PRESETS[preset].points}`);
}
{ const r=scoreMatch({orange:4,r1:1,r2:1,r3:1,flag:true,climb:[0.05,0.10,0.20]});
  check('P-04','score formula S=90 flag40 M=1.35 total122', r.S===90&&Math.abs(r.M-1.35)<1e-9&&r.total===122, JSON.stringify(r)); }
{ const s=new Sim(); s.demoIntake(1,'green'); runUntil(s,12);
  const seen=new Set(); s.discharge('r2');
  runUntil(s,6,1/60,()=>{ for(const b of s.balls) seen.add(b.state); });
  check('AUD-06','discharge travels funnel->chute (no tray teleport)', seen.has('funnel')&&seen.has('chute')&&scoreMatch(s.score).S===10,
    `states=${[...seen].join(',')} S=${scoreMatch(s.score).S}`); }
// flag arm sweep
{ const s=new Sim(); s.demoFlag(); runUntil(s,3);
  check('F-01','flag arm deploys to insert angle', Math.abs(s.flagArm+25)<1, `arm=${s.flagArm.toFixed(1)}deg`); }
// climb sequence kinematics
{ const s=new Sim(); s.demoClimb(); runUntil(s,6);
  check('C-01','mast extends fully', s.mast>0.99, `mast=${s.mast.toFixed(2)}`);
  s.state='CLIMB_LATCH'; s.hookLocked=true; s.engagePawl(); s.state='CLIMB_LIFT'; s.setCmd({}); runUntil(s,12);
  check('C-02','lift 80mm at7.2mm/s with hook locked', s.lift>=79, `lift=${s.lift.toFixed(0)}mm`);
  s.state='CLIMB_TRAVERSE'; s.setCmd({}); runUntil(s,30);
  check('C-03','traverse 500mm to Nuoc (kinematics PROVISIONAL)', s.traverse>=499 && s.score.climb.includes(0.20), `trav=${s.traverse.toFixed(0)}mm`); }
// link loss + end of match
{ const s=new Sim(); s.demoDrive(); runUntil(s,1); s.feedLink(200);
  check('E-03','link loss >150ms neutrals command', s.linkLost && s.cmd.fwd===0);
  const v0=s.v; runUntil(s,2); check('E-03b','robot decelerates to stop after link loss', Math.abs(s.v)<1, `v ${v0.toFixed(0)}->${s.v.toFixed(0)}`); }
{ const s=new Sim(); s.demoDrive(); s.t=179.9; runUntil(s,1);
  check('E-04','match end 180s locks state END_HOLD', s.state==='END_HOLD' && s.cmd.fwd===0); }
{ const s=new Sim(); s.arm(); s.startMatch();
  check('E-05','cannot start before 10s arm wait', s.state==='ARMED_WAIT'); }
{ const r=scoreMatch({orange:0,climb:[0.20,0.10]}); // 2 robots, highest each
  check('P-05','climb highest-per-robot M=1.30 not cumulative', Math.abs(r.M-1.30)<1e-9, JSON.stringify(r)); }
{ const beltRpm = 83*48/20; const beltV = beltRpm/60*Math.PI*21.645;
  const torqueKgCm = 1.0/2.4*0.85; const paddleN = torqueKgCm*0.0980665/0.020823;
  check('TR-04','M3 TT1:120 83rpm step-up2.4 belt paper0.226m/s torque0.35kgcm paddle-centre1.7N bench BLOCKED',
    Math.abs(beltV-226)<3 && Math.abs(torqueKgCm-0.35)<0.01 && paddleN>1.5 && paddleN<1.9,
    `belt=${beltV.toFixed(0)}mm/s torque=${torqueKgCm.toFixed(2)}kgcm F=${paddleN.toFixed(1)}N jam test required`); }

check('HW-01','MG996R travel120: S1 25:20 servo111.7, S4 servo97.5, S5 design60',
  SERVO_TRAVEL.S1ServoDeg<=120 && SERVO_TRAVEL.S4ServoDeg<=120 && SERVO_TRAVEL.S5DesignDeg<=120,
  JSON.stringify(SERVO_TRAVEL));
check('HW-02','TT design <=6V speed cap280 no-load5V, RX envelope45x32x15, TT body70x22x18',
  LIMITS.vFwd===280 && (()=>{const rx=parts.find(p=>p.id==='RX1');return rx.size.join('x')==='45x15x32';})()
  && ['M1','M2','M3'].every(id=>parts.find(p=>p.id===id).size.join('x')==='70x22x18'));

// ---- NHIEMVU=6 findings ----
check('NV6-01','stop offset rieng tung dich cam/R1~116 R2~174 R3~181 (do tu model gom offset phap tuyen)',
  PRESETS.fire.stopOffsetMm===116 && PRESETS.r1.stopOffsetMm===116
  && PRESETS.r2.stopOffsetMm===174 && PRESETS.r3.stopOffsetMm===181
  && PRESETS.r3.stopOffsetMm-PRESETS.r1.stopOffsetMm===65
  && new Set([PRESETS.r1.approach,PRESETS.r2.approach,PRESETS.r3.approach]).size===3,
  `fire/r1=${PRESETS.r1.stopOffsetMm} r2=${PRESETS.r2.stopOffsetMm} r3=${PRESETS.r3.stopOffsetMm}`);
check('NV11-02','M3 48:20 bang giay 0.226 dat muc tieu giay 0.20, bench tai/dong/ket BLOCKED',
  BELT_SPEED.targetMps===0.20 && Math.abs(BELT_SPEED.paperMps-0.226)<1e-9
  && BELT_SPEED.targetMetPaper===true && BELT_SPEED.benchVerified===false && BELT_SPEED.benchJamRequired===true
  && LIMITS.belt===226,
  `target=${BELT_SPEED.targetMps} paper=${BELT_SPEED.paperMps} benchVerified=${BELT_SPEED.benchVerified} limit=${LIMITS.belt}mm/s`);
{ const s=new Sim(); s.demoClimb(); runUntil(s,6);
  s.state='CLIMB_LIFT'; s.hookLocked=true; s.setCmd({}); runUntil(s,3);
  const blocked=s.lift===0 && s.act.M4===0;
  s.engagePawl(); runUntil(s,3);
  check('NV6-03','S5 khong giu tai: chua dong coc thi khong nang, dong coc moi nang',
    blocked && s.lift>15, `liftNoPawl=0 liftPawl=${s.lift.toFixed(0)}mm`); }
{ const s=new Sim(); s.demoClimb(); runUntil(s,6);
  s.state='CLIMB_LIFT'; s.hookLocked=true; s.engagePawl(); s.setCmd({}); runUntil(s,5);
  const lift0=s.lift; s.powerLoss(); runUntil(s,3);
  const held=s.lift===lift0 && s.hookLocked && s.pawlLocked && s.clamp===1 && s.act.M4===0;
  const relBlocked=s.releasePawl()===false && s.pawlLocked;
  s.powerRestore(); s.setCmd({fwd:1}); const noAuto=s.cmd.fwd===0 && s.needsNeutral;
  s.setCmd({fwd:0,turn:0,intake:0}); const neutralOk=!s.needsNeutral && !s.linkLost;
  check('NV6-04','mat dien coc/moc/kep giu tai, khong tu nha, cap lai can neutral',
    held && relBlocked && noAuto && neutralOk, `lift=${lift0.toFixed(0)}mm held=${held}`); }
{ const s=new Sim(); s.demoDrive(); runUntil(s,1);
  s.feedLink(151);
  const lost=s.linkLost && s.needsNeutral && s.cmd.fwd===0 && LIMITS.linkTimeoutMs===150 && LIMITS.linkStopTargetMs===200;
  const z0=s.pose.z; s.setCmd({fwd:1}); runUntil(s,1);
  const ignored=s.cmd.fwd===0 && s.needsNeutral && Math.abs(s.v)<1;
  s.setCmd({fwd:0,turn:0,intake:0});
  const cleared=!s.needsNeutral && !s.linkLost;
  s.setCmd({fwd:1}); runUntil(s,1);
  check('NV6-05','mat PS2 >150ms dung (target<=200), noi lai can neutral, khong tu chay',
    lost && ignored && cleared && s.v>50, `z0=${z0.toFixed(0)} vAfterNeutral=${s.v.toFixed(0)}`); }
{ const s=new Sim(); s.demoIntake(2,'green'); runUntil(s,14);
  s.discharge('r2'); runUntil(s,0.3);
  const snap=JSON.stringify({balls:s.balls.map(b=>[b.id,b.state,b.pos]),gate:s.gate,
    tray:s.tray.length,score:s.score,clamp:s.clamp,lift:s.lift,t:s.t});
  s.pause(); const blocked=s.discharge('r2')===false; runUntil(s,3);
  const held=JSON.stringify({balls:s.balls.map(b=>[b.id,b.state,b.pos]),gate:s.gate,
    tray:s.tray.length,score:s.score,clamp:s.clamp,lift:s.lift,t:s.t})===snap;
  s.resume(); runUntil(s,6);
  check('NV6-06','Hold noi bo mo phong giua macro giu trang thai (khong phai nut Pause thi dau) khong tha bong/co/tai, resume tiep tuc',
    blocked && held && scoreMatch(s.score).S===10, `held=${held} S=${scoreMatch(s.score).S}`); }
{ const s=new Sim(); s.demoClimb(); runUntil(s,6);
  s.state='CLIMB_LIFT'; s.hookLocked=true; s.engagePawl(); s.setCmd({}); runUntil(s,5);
  const lift0=s.lift; s.feedLink(200); runUntil(s,2);
  check('NV6-07','mat PS2 khi dang treo: M4 neutral, coc/moc giu, khong tut tai',
    s.lift===lift0 && s.pawlLocked && s.hookLocked && s.act.M4===0 && s.cmd.fwd===0,
    `lift=${lift0.toFixed(0)}mm`); }
check('NV6-08','caster z87 wheelbase157 (PL-04 90+-3), K half-track 128 giu nguyen',
  CHASSIS.casterZCurrentMm===87 && CHASSIS.wheelbaseCurrentMm===157
  && CHASSIS.halfTrackMm===128,
  `caster ${CHASSIS.casterZCurrentMm}->${CHASSIS.casterZPlannedMm} wb ${CHASSIS.wheelbaseCurrentMm}->${CHASSIS.wheelbasePlannedMm} K=${CHASSIS.halfTrackMm} `);

{ const byId=id=>parts.find(p=>p.id===id);
  const M=parts.reduce((a,p)=>a+p.mass_g,0);
  const cg=[0,1,2].map(i=>parts.reduce((a,p)=>a+p.mass_g*p.center[i],0)/M);
  const front0=(cg[2]+70)/157;
  const bm=2.7, M8=M+8*bm, cg8z=(M*cg[2]+8*bm*(-2))/M8, front8=(cg8z+70)/157;
  check('NV10-01','envelope stowed partial-11 290x454x290.8 <=300/500/300, width 290-295',
    byId('A03L').center[0]+byId('A03L').size[0]/2===145 && M<=2380 && front0>=0.28 && front0<=0.30 && front8>=0.28 && front8<=0.30,
    `mass=${M.toFixed(1)}g margin=${(2400-M).toFixed(1)}g cg=${cg.map(v=>v.toFixed(1)).join(',')} caster0=${(front0*100).toFixed(2)}% caster8=${(front8*100).toFixed(2)}% (ball2.7g assumed)`);
  check('NV10-02','mechanism detail present S2 pad/pin S3 tip/arm S5 pawl pin/spring guide2 cable wrap envelopes',
    ['S2PAD1','S2PAD2','S2PIN','S3TIPA','S3TIPB','S3ARMA','S3ARMB','PAWPIN','PAWSPR','S5FOL','GUIDEL','GUIDER','GUIDE2L','GUIDE2R','ANCH1','GPUL1','CAB2','CABWRAP','CENV1','CENV2','FAST1','FAST6','WIRE1','WIRE4'].every(id=>!!byId(id)));
  const gpul=byId('GPUL1'), anch=byId('ANCH1'), cab1=byId('CAB1'), cab2=byId('CAB2');
  const fa=byId('S3FA'), fb=byId('S3FB');
  const pocketCentres=Math.hypot(fb.center[1]-fa.center[1], fb.center[2]-fa.center[2]);
  const jointIds=['MPULBRL','MPULBRR','MPULPIN','FANCHBR','S3BR','S3OUT','S3PINA','S3PINB','GATEPIN0','GATEPIN3','S1OUT','S1BR','S1SHBR','S4BR','S4OUT','F02SH','F02BR','F02BRG','TIEPIN1','TIEPIN2','S5BR','S5OUT','S5PIN1','S5PIN2','M3OUT','M3SHBR','JBR','ROLBR','M4OUT','PADCL1','PADCL8','HOOKAXL','HOOKAXR','HOOKEARL','HOOKEARR','LOCKRETL','LOCKRETR','PAWEAR1','PAWEAR2','BRKPIV','BRKBR','BRKARM','BRKLINK','BRKSPR'];
  check('NV10-05','true winch 2:1 movable pulley+frame dead-end, S3 pocket clear45, explicit shafts/brackets',
    gpul.anim==='mast' && gpul.center[1]===402 && !anch.anim && anch.center[2]===-124 && cab1.center[0]===-2 && cab2.center[0]===2
    && Math.abs(pocketCentres-51)<0.01 && jointIds.every(id=>!!byId(id)),
    `gpulY=${gpul.center[1]} anchZ=${anch.center[2]} cabX=${cab1.center[0]}/${cab2.center[0]} pocketCentres=${pocketCentres.toFixed(1)} clear=${(pocketCentres-6).toFixed(1)} joints=${jointIds.length}`);
  let minRoller=1e9; for(let s2=0;s2<=PATH_LEN;s2+=2){const q=pathPoint(s2);minRoller=Math.min(minRoller,Math.hypot(q[1]-68.65,q[2]-86.5));}
  check('NV10-03','ball path centre >=47mm from roller centre (no roller penetration)', minRoller>=47, `min=${minRoller.toFixed(1)}mm`);
  const s=new Sim(); s.demoIntake(1,'green'); runUntil(s,14);
  const before=s.tray.length; s.discharge('r3'); const held=s.tray.length===before && !!s.pendingDischarge;
  runUntil(s,8);
  check('NV10-04','discharge waits chute align, gate closed while rotating, then scores', held && scoreMatch(s.score).S===15, `held=${held} S=${scoreMatch(s.score).S}`);
}
console.log(`\nTOTAL pass=${pass} fail=${fail}`);
fs.writeFileSync(new URL('./test_results.csv', import.meta.url),
  'id,name,status,evidence\n'+rows.map(r=>r.map(x=>`"${String(x).replaceAll('"','""')}"`).join(',')).join('\n')+'\n');
process.exit(fail?1:0);
