from build123d import *
import os
out=os.path.expanduser("~/workspace/goals/fanroc-2026-2027-management-web/hidden_files/sprint-5h-26-12/coupon/work")
# E02 tray 120x100x15: floor t3, walls t2 h12, cross ribs, 4 boss D10 hole D3.4 at (+-45,+-35), notch 20 in +Y wall
with BuildPart() as bp:
    Box(120,100,3,align=(Align.CENTER,Align.CENTER,Align.MIN))
    # lightening windows in floor, kept clear of boss pads (boss at +-45,+-35 r5 + margin)
    for sx in (-1,1):
        for sy in (-1,1):
            with Locations(Location((sx*21,sy*21,0))):
                Box(38,30,3.2,align=(Align.CENTER,Align.CENTER,Align.MIN),mode=Mode.SUBTRACT)
    # walls
    for sx in (-1,1):
        with Locations(Location((sx*59,0,3))): Box(2,100,12,align=(Align.CENTER,Align.CENTER,Align.MIN))
    for sy in (-1,1):
        with Locations(Location((0,sy*49,3))): Box(116,2,12,align=(Align.CENTER,Align.CENTER,Align.MIN))
    # cross ribs on floor
    Box(116,3,4,align=(Align.CENTER,Align.CENTER,Align.MIN))  # z0-4 merged w floor
    Box(3,96,4,align=(Align.CENTER,Align.CENTER,Align.MIN))
    # bosses merged into floor (z0..10) with pad
    for sx in (-1,1):
        for sy in (-1,1):
            with Locations(Location((sx*45,sy*35,0))):
                Cylinder(7,3,align=(Align.CENTER,Align.CENTER,Align.MIN))   # pad
                Cylinder(5,10,align=(Align.CENTER,Align.CENTER,Align.MIN))  # boss
    for sx in (-1,1):
        for sy in (-1,1):
            with Locations(Location((sx*45,sy*35,0))):
                Cylinder(1.7,10.2,align=(Align.CENTER,Align.CENTER,Align.MIN),mode=Mode.SUBTRACT)
    # notch 20 wide in +Y wall, from z7 to top
    with Locations(Location((0,49,7))):
        Box(20,2.4,8.2,align=(Align.CENTER,Align.CENTER,Align.MIN),mode=Mode.SUBTRACT)
p=bp.part
print("valid",p.is_valid,"solids",len(p.solids()),"vol_cm3",p.volume/1000,"bbox",p.bounding_box().size)
export_step(p,f"{out}/E02_thingbot_tray_120x100_CAD.step")
export_stl(p,f"{out}/E02_thingbot_tray_120x100_CAD.stl",tolerance=0.01,angular_tolerance=0.1)
