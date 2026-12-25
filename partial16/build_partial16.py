#!/usr/bin/env python3
"""Build ThingBot HG-1 R4-partial-16 box model from partial-15.
PARTIAL/DRAFT SIM_UNCALIBRATED. Envelopes are design keep-outs, not measured parts.
"""
import copy, json, math
from pathlib import Path
BASE=Path(__file__).resolve().parent
SRC=BASE.parent/'github-thingbot-3d-01/model.json'
d=json.loads(SRC.read_text()); parts={p['id']:p for p in d['parts']}
def P(i): return parts[i]
def setp(i,**kw): P(i).update(kw)
def note(i,s): P(i)['note']=(P(i).get('note','')+' | partial-16: '+s).strip(' |')
# Caster Do Sang Tao: axis x=+-124,z=87; mounting face y=35; plate 32(X)x37(Z)
for s,sgn in [(1,1),(2,-1)]:
    x=124*sgn
    setp(f'CAST{s}',name=f'Do Sang Tao swivel caster wheel {s} D24x12.5 (catalogue dims to verify)',shape='cyl',size=[12.5,24,24],center=[x,12,80],material='plastic wheel/steel fork',provisional=True)
    note(f'CAST{s}','replaces ball caster; total height35, plate37x32 holeD4, 32g, rated10kg; trail/fork sweep unmeasured BLOCKED')
    setp(f'CSK{s}',name=f'Swivel caster fork/race envelope {s}',shape='box',size=[24,23,32],center=[x,23.5,80],provisional=True)
    setp(f'CPL{s}',name=f'Caster steel plate 37x32 {s}',size=[32,3,37],center=[x,36.5,80],provisional=True)
    note(f'CPL{s}','plate underside/mounting face y=35, top y=38; holes D4 pattern unmeasured')
    setp(f'CBR{s}',name=f'Caster mount bracket + shim stack {s}',size=[34,5,32],center=[x,42,80],provisional=True)
    note(f'CBR{s}','shim stack 0/0.5/1.0/1.5mm between plate top y38 and bracket; nominal bracket y39.5..44.5')
    setp(f'CENV{s}',name=f'Caster keep-clear sweep envelope D42 guard-limited {s}',size=[42,35,42],center=[x,17.5,80],provisional=True)
    note(f'CENV{s}','round2: guard/stop-limited sweep radius assumed <=21mm (trail+fork), AABB x103..145 z59..101 within half-width145; trail/fork real sweep BLOCKED measure, if radius>21 axis must move inboard')
# bottom rails end z=55, clear of caster sweep z>=59
for i in ['A01LB','A01RB']:
    setp(i,size=[16,6,196],center=[P(i)['center'][0],9,-43]);note(i,'round2: rail z-141..55 clear of caster sweep z>=59')
# Ground clearance
setp('PET1',center=[0,4.325,97.5]); note('PET1','comb underside raised to y=4.0; after 2mm sink clearance 2.0mm; hinge/chamfer coupon BLOCKED')
for i in ['A01LB','A01RB']:
    c=P(i)['center'][:];c[1]=9;setp(i,center=c);note(i,'bottom rail underside y=6; after 2mm sink clearance 4mm')
for i in ['A01L','A01R']:
    setp(i,size=[3,61,226],center=[P(i)['center'][0],36.5,-28]);note(i,'side plate lower edge y=6, upper edge y=67 retained')
# ThingBot vertical side mount outside belt/ball lane; tray 120(Y)x100(Z)
setp('TB2',name='ThingBot Core+Shield keep-out envelope 90x90x45',size=[45,90,90],center=[122,115,35],provisional=True)
note('TB2','vertical side mount x99.5..144.5 outside intake cheek x82/belt x72; connector access, heat, shell and dynamic sweeps BLOCKED')
setp('TB1',name='ThingBot tray/mount plate 120x100',size=[4,120,100],center=[98,115,35],mass_g=14,provisional=True)
note('TB1','vertical tray plane 120x100 at x96..100; overlaps side frame/top rail as mount interface, fasteners/inserts BLOCKED')
for i,c in [('SUPTB1',[98,70,-5]),('SUPTB2',[98,70,75]),('SUPTB3',[98,160,-5]),('SUPTB4',[98,160,75])]:
    setp(i,center=c,size=[8,10,10]);note(i,'tray standoff to side frame')
for i in ['SUPHL','SUPHLA']:
    c=P(i)['center'][:];c[2]=90;setp(i,center=c);note(i,'round2: hopper post moved z78->90 clear of ThingBot envelope/tray')
# PS2 envelope 60x45x25 -> X60 Y25 Z45
setp('RX1',name='PS2 receiver keep-out envelope 60x45x25',size=[60,25,45],provisional=True);note('RX1','oversize envelope; shelf resized in partial-16, antenna/cable bend BLOCKED')
setp('SUPRX2',size=[76,2,52],center=[-56,106,110])
# Battery holder envelopes each 24x75x28 -> X24 Y28 Z75, keep cells inside
for s,sgn in [(1,1),(2,-1)]:
    bc=[114,50,25] if s==1 else [-90,29,93]
    setp(f'BAT{s}',name=f'18650 holder keep-out envelope {s} 24x75x28',size=[24,28,75],center=bc,provisional=True)
    note(f'BAT{s}','round2: BAT1 outboard raised x102..126 y36..64 z-12.5..62.5 (jack belt side); BAT2 forward inboard x-102..-78 y15..43 z55.5..130.5; both clear roller/belt/caster sweep; holder/strap BLOCKED')
    setp(f'CELL{s}',center=bc)
    for w,dz in [(1,-36),(2,36)]: setp(f'BAT{s}W{w}',size=[24,28,3],center=[bc[0],bc[1],bc[2]+dz])
# TT envelopes 80x40x30 oriented to body axis
for i,sgn in [('M1',1),('M2',-1)]:
    setp(i,size=[30,40,80],center=[52*sgn,32.5,-70],provisional=True);note(i,'round2: TT keep-out 80x40x30 longitudinal (X30 Y40 Z80) inboard of belt cheek/belt; extension shaft to wheel through frame bearing, shaft alignment BLOCKED')
setp('M3',size=[80,30,40],center=[-55,236,-140],provisional=True);note('M3','round2: TT keep-out 80x40x30 (X80 Y30 Z40) moved forward z-160..-120 and inboard x-95..-15, clear of own shaft/bracket AABB; shaft protrudes to pulley')
setp('M4',size=[40,30,80],center=[16,60,-98],provisional=True);note('M4','TT keep-out envelope 80x40x30 (X40 Y30 Z80), shifted clear of M1 envelope')
# M3 bracket/supports below envelope (touching, no AABB overlap)
setp('M3BR',center=[-65,218,-144.54]);note('M3BR','round2: bracket top y221 touches M3 envelope underside')
for i in ['SUPM3L','SUPM3R']:
    c=P(i)['center'][:];c[1]=185;setp(i,center=c);note(i,'round2: support top below M3 envelope')
setp('S5',center=[99,140,-66])
# Servo envelopes
for i in ['S1','S4','S5']:
    setp(i,size=[30,55,60],provisional=True);note(i,'MG996R keep-out envelope 60x30x55 incl horn/cable (X30 Y55 Z60); horn sweep BLOCKED'+(' ; round2 S5 x84..114 z-96..-36 clear of belt cheek and ThingBot tray' if i=='S5' else ''))
for i in ['S2','S3']:
    setp(i,size=[20,42,38],provisional=True);note(i,'SG90 keep-out envelope 38x20x42 incl horn/cable (X20 Y42 Z38); horn sweep BLOCKED')
setp('SW1',name='Power switch keep-out envelope 30x25x20',size=[30,20,25],center=[-95,54,55],provisional=True);note('SW1','round2: oversize switch envelope |x|80..110 y44..64 z42.5..67.5 clear of roller/cheek/battery')
setp('SUPSW',size=[30,3,25],center=[-95,43,55])
# Pulley market sizes
for i in ['BPLOL','BPLOR','BPHIL','BPHIR']:
    setp(i,name=P(i)['name'].replace('34T','36T'),size=[6,22.92,22.92]);note(i,'belt pair changed 34:34 to market GT2 36:36; belt length/centre/tension recalculation BLOCKED')
for i in ['BEL','BER']: note(i,'GT2 belt pair 36:36 market pulleys; length/tension BLOCKED')
setp('WP1',name='Winch pulley GT2 20T M4 market',size=[9,12.73,12.73]);note('WP1','winch changed 24:72 to market 20:60, ratio 1:3 retained; belt length/centre BLOCKED')
setp('WP2',name='Winch pulley GT2 60T drum 3:1 market',size=[9,38.2,38.2]);note('WP2','winch 20:60 market pulleys; flange/hub/belt BLOCKED')
for i in ['WPBD1','WPBD2']: note(i,'belt for 20:60 winch; length recalculation BLOCKED')
for i in ['M3P48','M3P20']: note(i,'M3 retained GT2 48:20 market pulleys; loaded speed/current BLOCKED bench')
# Wire channels U 15x15 (represented as keep-out boxes) + anchors
wire_specs={
 'WIRE1':([15,15,90],[112,24,10],'battery/switch/ThingBot trunk outboard low'),
 'WIRE2':([120,15,15],[40,58,-115],'ThingBot to TT motors rear trunk behind belt cheek'),
 'WIRE3':([15,150,15],[112,130,88],'servo trunk vertical outboard'),
 'WIRE4':([15,15,110],[-112,92,55],'PS2/switch trunk outboard')}
for i,(size,center,desc) in wire_specs.items():
    setp(i,name=f'Wire U-channel 15x15 {desc}',size=size,center=center,provisional=True)
    note(i,'U-channel clear 15x15, bend radius >=30, connector slack >=20; anchors every 80-100mm and at bends')
new=[]
def add(id,name,group,shape,size,center,mass,material,note_text,color='#7fb3d5'):
    if id in parts: raise ValueError(id)
    p=copy.deepcopy(P('WIRE1'));p.update(id=id,name=name,group=group,shape=shape,size=size,center=center,rot=[0,0,0],mass_g=mass,material=material,note=note_text,color=color,provisional=True,anim='',pivot=None,axis='',custom=True,holes=None,plate_axis=None,thickness=None,barrel=None)
    new.append(p);parts[id]=p
# extra channel branches
add('WIRE5','Wire U-channel 15x15 ThingBot vertical drop','electric','box',[15,90,15],[91,115,0],8,'PETG channel','partial-16 round2: tray-face drop x83.5..98.5 z-7.5..7.5 clear of belt cheek/jack belt; bend >=30')
add('WIRE6','Wire U-channel 15x15 rear winch/S5 branch','electric','box',[15,15,110],[104,70,-45],7,'PETG channel','partial-16 round2: M4/S5 branch outboard, clear belt/caster')
add('WIRE7','Wire U-channel 15x15 rear link trunk','electric','box',[15,15,90],[112,40,-75],7,'PETG channel','partial-16 round2: links WIRE1/WIRE2 around rear of belt cheek, clear of ball/belt/roller')
# anchors: positions along channels, <=100mm spacing, at bends/connector approaches
anchors=[(112,24,-25),(112,24,15),(112,24,50),(-10,58,-115),(70,58,-115),(112,70,88),(112,150,88),(112,205,88),(-112,92,5),(-112,92,95),(91,75,0),(91,155,0),(104,70,-90),(104,70,-5),(112,40,-110),(112,40,-40)]
for n,c in enumerate(anchors,1):
    add(f'WANCH{n:02d}',f'Wire anchor tie-wrap eye {n}','electric','box',[18,6,10],list(c),0.4,'PETG','partial-16: tie-wrap eye/C-hook anchor; spacing 80-100mm, at bends and 20-30mm from connectors')
# caster trail guard stops above sweep (y>=38), limit fork rotation; real trail BLOCKED
for s,sgn in [(1,1),(2,-1)]:
    for t,off in [('A',-18),('B',18)]:
        add(f'CGSTOP{s}{t}',f'Caster trail guard stop {s}{t}','chassis','box',[6,6,6],[124*sgn+off*sgn,41,80],1.0,'PETG','partial-16 round2: guard stop above D42 sweep, assumed sweep radius<=21mm; trail/fork measure BLOCKED')
# --- coupon-gated mass reduction, non-primary-load parts only ---
mass_cuts=[
 ('A08',18.0,'floor deck larger windows in non-load bays, ribs retained'),
 ('H04',17.0,'hopper PET bottom wider slots, slope retained'),
 ('BCK1',8.4,'belt back plate larger windows outside pad track'),
 ('SHELL1',7.6,'top shell larger window, rim retained'),
 ('F02',17.0,'flag arm lightening holes outside root/tip joints'),
 ('H01L',8.2,'hopper wall larger windows'),('H01R',8.2,'hopper wall larger windows'),
 ('H02',7.5,'hopper back frame windows'),('H03',5.9,'hopper front wall windows'),
 ('A10',8.3,'rear crossbar windows outside mount lands'),
 ('TB1',10.0,'ThingBot tray windowed, mount lands retained')]
mass_cut_rows=[]
for i,new_mass,why in mass_cuts:
    old=P(i)['mass_g'];setp(i,mass_g=new_mass);note(i,f'round2 mass {old}->{new_mass}g coupon-gated: {why}; stiffness coupon BLOCKED')
    mass_cut_rows.append({'id':i,'from_g':old,'to_g':new_mass,'saved_g':round(old-new_mass,2),'basis':why,'gate':'coupon stiffness/strength BLOCKED'})
# 625 bearings missing: belt, roller, jack, drum, movable/deploy pulleys, hook rollers, chute shaft
bearings=[
 ('BRG_BELT_LO_L',[82,40,20]),('BRG_BELT_LO_R',[-82,40,20]),('BRG_BELT_HI_L',[82,236,-84.2]),('BRG_BELT_HI_R',[-82,236,-84.2]),
 ('BRG_ROLLER_L',[-84,68.65,86.5]),('BRG_ROLLER_R',[80,68.65,86.5]),('BRG_JACK',[80,91.27,94.52]),
 ('BRG_DRUM_L',[32,115,-98]),('BRG_DRUM_R',[-32,115,-98]),('BRG_MOVPUL',[0,402,-119]),('BRG_DEPGUIDE',[-16,395,-144]),
 ('BRG_HOOK_L',[48,438,-123]),('BRG_HOOK_R',[-48,438,-123]),('BRG_CHUTE_L',[-32,190,90]),('BRG_S1OUT',[92,159.5,90])]
for id,c in bearings:
    add(id,'Bearing 625ZZ 5x16x5 '+id,'drive','cyl',[5,16,16],c,3,'steel bearing','partial-16: 625 seat D16-16.1, shoulder + retainer/circlip, axial play and removal BLOCKED coupon',color='#c0c8d0')
d['parts']+=new
d['revision']='R4-partial-16-round2-box-envelope-candidate'
d['status']='PARTIAL/DRAFT — SIM_UNCALIBRATED; partial-16 box/envelope model only, NOT competition-legal, NOT ready to print/build; caster trail, electrical real dims, horn/belt sweeps, coupon/bench/BTC BLOCKED; TRAVERSE/Nuoc FAIL locked Dat'
# --- analysis ---
def aabb(p):
    s=p['size'];r=[math.radians(a) for a in p.get('rot',[0,0,0])]
    cx,sx,cy,sy,cz,sz=math.cos(r[0]),math.sin(r[0]),math.cos(r[1]),math.sin(r[1]),math.cos(r[2]),math.sin(r[2])
    R=[[cz*cy,cz*sy*sx-sz*cx,cz*sy*cx+sz*sx],[sz*cy,sz*sy*sx+cz*cx,sz*sy*cx-cz*sx],[-sy,cy*sx,cy*cx]]
    e=[sum(abs(R[i][j])*s[j] for j in range(3)) for i in range(3)]
    return [p['center'][i]-e[i]/2 for i in range(3)],[p['center'][i]+e[i]/2 for i in range(3)]
def overlap(a,b):
    A=aabb(a);B=aabb(b);o=[min(A[1][i],B[1][i])-max(A[0][i],B[0][i]) for i in range(3)]
    return o if all(v>0.01 for v in o) else None
solids=[p for p in d['parts'] if p['group']!='envelope']
lo=[min(aabb(p)[0][i] for p in solids) for i in range(3)];hi=[max(aabb(p)[1][i] for p in solids) for i in range(3)]
mass=sum(p['mass_g'] for p in d['parts']);cg=[sum(p['mass_g']*p['center'][i] for p in d['parts'])/mass for i in range(3)]
caster_frac=(cg[2]-(-70))/(80-(-70))
new_env=['TB2','TB1','RX1','BAT1','BAT2','M1','M2','M3','M4','S1','S2','S3','S4','S5','WIRE1','WIRE2','WIRE3','WIRE4','WIRE5','WIRE6','WIRE7','SW1','CENV1','CENV2']
ball_belt=[p for p in d['parts'] if p['group'] in ('intake','hopper') or p['id'].startswith(('PAD','BEL','BER','ROL','BCK'))]
conf=[]
for eid in new_env:
    e=parts[eid]
    for q in ball_belt:
        if q['id']==eid:continue
        o=overlap(e,q)
        if o:conf.append({'envelope':eid,'with':q['id'],'overlap_mm':[round(v,2) for v in o]})
caster_conf=[]
for eid in ['CENV1','CENV2']:
    for q in solids:
        if q['id'].startswith(('CAST','CSK','CPL','CBR')):continue
        o=overlap(parts[eid],q)
        if o:caster_conf.append({'envelope':eid,'with':q['id'],'overlap_mm':[round(v,2) for v in o]})
lowest=sorted((round(aabb(p)[0][1],3),p['id']) for p in solids)[:15]
report={
 'revision':d['revision'],'label':'PARTIAL/DRAFT SIM_UNCALIBRATED','parts':len(d['parts']),
 'folded_envelope_mm':{'x_width':round(hi[0]-lo[0],2),'y_height':round(hi[1]-lo[1],2),'z_depth':round(hi[2]-lo[2],2),'min':[round(v,2) for v in lo],'max':[round(v,2) for v in hi]},
 'mass_g_estimate':round(mass,2),'cg_mm':[round(v,2) for v in cg],'caster_load_fraction_estimate':round(caster_frac,4),'caster_load_percent':round(caster_frac*100,2),
 'ground_clearance_after_2mm_sink_mm':{'PET1':2.0,'bottom_rails':4.0,'lowest_parts':lowest},
 'caster':{'axis_x':124,'z':80,'mount_face_y':35,'plate':'37x32','sweep_envelope':'D42 guard-limited AABB 42x35x42','sweep_radius_assumed_mm':21,'sweep_extends_to_abs_x':145,'warning':'trail/fork real sweep BLOCKED measure; if radius>21 axis must move inboard'},
 'thingbot':{'envelope':'90x90x45','tray':'120x100 vertical','center':[122,115,35],'outside_ball_belt_aabb':not any(c['envelope'] in ('TB2','TB1') for c in conf)},
 'envelope_vs_ball_belt_conflicts':conf,'caster_sweep_conflicts':caster_conf,
 'mass_cuts_coupon_gated':mass_cut_rows,'mass_saved_g':round(sum(r['saved_g'] for r in mass_cut_rows),2),'bearings_625_added':[b[0] for b in bearings],'wire_anchors':len(anchors),
 'pulleys':{'winch':'20:60','belt':'36:36','M3':'48:20'},
 'blocked':['caster trail/fork sweep and hole pattern','real ThingBot/PS2/battery/TT/servo dims and connector/horn sweeps','belt lengths/tension after pulley changes','wire bend/service loops','coupon/bench/BTC legality and print readiness']}
(BASE/'model.json').write_text(json.dumps(d,ensure_ascii=False,indent=2))
(BASE/'REPORT.json').write_text(json.dumps(report,ensure_ascii=False,indent=2))
md=f"""# ThingBot HG-1 partial-16 — báo cáo model hộp/bao hình

**PARTIAL/DRAFT — SIM_UNCALIBRATED.** Không khẳng định hợp lệ thi, sẵn sàng in/chế tạo hay hiệu năng thật.

- Chi tiết model: {report['parts']}
- Bao gập AABB (rộng × cao × sâu): {report['folded_envelope_mm']['x_width']} × {report['folded_envelope_mm']['y_height']} × {report['folded_envelope_mm']['z_depth']} mm
- Khối lượng ước: {report['mass_g_estimate']} g; CG {report['cg_mm']} mm
- Tải caster ước: {report['caster_load_percent']}% (trục lái z=-70, caster z=80)
- Khe sau lún 2 mm: PET comb 2,0 mm; thanh khung dưới 4,0 mm
- Caster Đồ Sáng Tạo: trục x=±124, z=80, mặt gá y=35, đế 37×32, shim 0/0,5/1,0/1,5 mm, bao quét guard-limited Ø42 (bán kính giả định ≤21 mm), chạm tối đa |x|=145 mm.
- **BLOCKED:** trail/càng caster thật chưa đo; nếu bán kính quét thật >21 mm phải đưa trục vào trong hoặc giới hạn quay bằng guard thật.
- ThingBot bao 90×90×45 đặt đứng bên phải x=122, khay 120×100; AABB không giao đường bóng/băng: {report['thingbot']['outside_ball_belt_aabb']}.
- Bao điện: PS2 60×45×25; pin mỗi đế 24×75×28; TT 80×40×30; MG996R 60×30×55; SG90 38×20×42.
- Máng dây U 15×15: 7 đoạn, {len(anchors)} mốc giữ dây. Giảm khối lượng coupon-gated: {report['mass_saved_g']} g ở chi tiết không chịu tải chính (chi tiết REPORT.json).
- Vòng bi 625 bổ sung: {len(bearings)} vị trí băng/con lăn/trục trung gian/tang/puly động/puly dẫn/móc/máng/S1.
- Puly thị trường: tời 20:60, băng 36:36, M3 48:20; chiều dài đai/căng đai còn BLOCKED tính lại.
- Giao thoa bao mới với đường bóng/băng: {len(conf)} cặp AABB (chi tiết REPORT.json).
- Giao thoa bao quét caster với chi tiết cố định: {len(caster_conf)} cặp AABB (chi tiết REPORT.json).

## BLOCKED
"""+"\n".join('- '+x for x in report['blocked'])+"\n"
(BASE/'REPORT.md').write_text(md)
print(json.dumps(report,ensure_ascii=False,indent=2))
