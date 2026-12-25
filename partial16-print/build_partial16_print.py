#!/usr/bin/env python3
"""ThingBot HG-1 partial-16 — phần B bản in chi tiết (chi tiết mới/sửa).

Sinh STL nhị phân thật (lỗ/rãnh/gân/khe), kiểm watertight/bbox<=256,
bảng chi tiết CSV, layout mặt in 256x256 không chồng, hướng dẫn lắp.

Chạy:  python3 -m venv /tmp/p16venv && /tmp/p16venv/bin/pip install trimesh manifold3d shapely
       /tmp/p16venv/bin/python build_partial16_print.py
Trục STL: Z lên (hướng in). Vị trí robot (Y lên) ghi trong CSV/hướng dẫn.
NHÃN: PARTIAL/DRAFT — COUPON-GATED. Chưa sẵn sàng in toàn robot,
chưa hợp lệ thi, chưa cân/bench. In coupon trước, đạt mới in chi tiết thật.
"""
import csv, json, math, os
import numpy as np
import trimesh
from shapely.geometry import Polygon

HERE = os.path.dirname(os.path.abspath(__file__))
STL_DIR = os.path.join(HERE, "STL")
os.makedirs(STL_DIR, exist_ok=True)
ENG = "manifold"

# ---------- helpers ----------
def box(sx, sy, sz, cx=0, cy=0, cz=None):
    if cz is None: cz = sz / 2
    m = trimesh.creation.box(extents=[sx, sy, sz])
    m.apply_translation([cx, cy, cz]); return m

def cyl_z(r, h, cx=0, cy=0, cz=None, sec=48):
    if cz is None: cz = h / 2
    m = trimesh.creation.cylinder(radius=r, height=h, sections=sec)
    m.apply_translation([cx, cy, cz]); return m

def cyl_axis(r, h, axis, c, sec=40):
    m = trimesh.creation.cylinder(radius=r, height=h, sections=sec)
    if axis == "x": m.apply_transform(trimesh.transformations.rotation_matrix(math.pi/2, [0,1,0]))
    if axis == "y": m.apply_transform(trimesh.transformations.rotation_matrix(math.pi/2, [1,0,0]))
    m.apply_translation(c); return m

def prism(pts, z0, z1):
    m = trimesh.creation.extrude_polygon(Polygon(pts), height=z1 - z0)
    m.apply_translation([0, 0, z0]); return m

def prism_xz(pts_xz, y0, y1):
    """Tam giác/đa giác trong mặt XZ, đùn theo Y."""
    m = trimesh.creation.extrude_polygon(Polygon(pts_xz), height=y1 - y0)
    # extrude theo +Z của polygon XY -> quay để trục đùn thành Y, trục Y polygon thành Z
    m.apply_transform(trimesh.transformations.rotation_matrix(math.pi/2, [1,0,0]))
    # sau quay: (x, y_poly, z_ext) -> (x, -z_ext, y_poly); dịch Y về [y0,y1]
    m.apply_translation([0, y1, 0]); return m

def U(meshes):
    meshes = [m for m in meshes if m is not None]
    return trimesh.boolean.union(meshes, engine=ENG) if len(meshes) > 1 else meshes[0]

def D(base, cuts):
    return trimesh.boolean.difference([base] + list(cuts), engine=ENG)

def slot_z(cx, cy, length, width, z0=-1, z1=30, along="x"):
    r = width / 2; d = length / 2 - r
    if along == "x":
        return U([box(length - width, width, z1-z0, cx, cy, (z0+z1)/2),
                  cyl_z(r, z1-z0, cx-d, cy, (z0+z1)/2), cyl_z(r, z1-z0, cx+d, cy, (z0+z1)/2)])
    return U([box(width, length - width, z1-z0, cx, cy, (z0+z1)/2),
              cyl_z(r, z1-z0, cx, cy-d, (z0+z1)/2), cyl_z(r, z1-z0, cx, cy+d, (z0+z1)/2)])

def mirror_x(m):
    m = m.copy(); m.apply_transform(np.diag([-1,1,1,1]).astype(float))
    if m.volume < 0: m.invert()
    return m

# ---------- chi tiết ----------
def caster_bracket():
    """Gá caster: mặt dưới robot y=35, đế caster 37x32 lỗ Ø4 (pitch chưa đo -> rãnh trượt)."""
    plate = box(46, 42, 3)
    wall = box(4, 42, 9, cx=-21)                      # thành trong bắt khung bên
    ribs = [box(40, 2.5, 3, cy=17, cz=4.5), box(40, 2.5, 3, cy=-17, cz=4.5),
            box(2.5, 36, 3, cx=19, cz=4.5)]
    gus = [prism_xz([(-19,3),(16,3),(-19,9)], 13, 16),
           prism_xz([(-19,3),(16,3),(-19,9)], -16, -13)]
    m = U([plate, wall] + ribs + gus)
    cuts = [box(24, 20, 5, cz=1.5)]                   # cửa giảm khối lượng
    for sx in (-14, 14):
        for sy in (-11, 11):
            cuts.append(slot_z(sx, sy, 10, 4.4, -1, 5))   # rãnh Ø4.4 phủ pitch chưa đo
    for sy in (-14, 0, 14):
        cuts.append(cyl_axis(1.7, 8, "x", (-21, sy, 6.5)))  # lỗ bắt khung Ø3.4
    return D(m, cuts)

def caster_shim(t):
    m = box(46, 42, t)
    cuts = [box(26, 22, t+2, cz=t/2)]
    for sx in (-14, 14):
        for sy in (-11, 11):
            cuts.append(slot_z(sx, sy, 10, 4.4, -1, t+1))
    return D(m, cuts)

def lower_rail():
    """Thanh khung dưới: đáy robot y=6, dài 210, rộng 16, dày 6, vát 45 hai đầu + mép đáy."""
    pts = [(-8,-97),(-2,-105),(8,-105),(8,105),(-2,105),(-8,97)]  # vát 45 đầu trong
    m = prism(pts, 0, 6)
    ribs = [box(2.5, 190, 3, cx=5.5, cz=7.5)] + \
           [box(13, 2.5, 3, cy=y, cz=7.5) for y in (-80,-40,0,40,80)]
    m = U([m] + ribs)
    cuts = [box(8, 186, 2.2, cx=-1, cz=1.1)]          # rãnh giảm khối lượng mặt đáy
    for y in (-90,-54,-18,18,54,90):
        cuts.append(cyl_z(1.7, 14, 4.5, y, 4))        # lỗ Ø3.4
    # vát 45 mép đáy ngoài: nêm cắt dọc
    wedge = prism_xz([(4,-0.1),(8.1,-0.1),(8.1,4.0)], -106, 106)
    return D(m, cuts + [wedge])

def pet_comb_holder():
    """Giá kẹp PET comb: đáy robot y=4, rộng 160, 8 đoạn comb, răng kẹp + rãnh."""
    base = box(160, 20, 4)
    back = box(160, 3, 12, cy=-8.5)
    lip = box(160, 3, 7, cy=8.5, cz=3.5)
    gus = []
    for x in range(-70, 71, 20):
        g = prism([(-1.5,-7),(1.5,-7),(1.5,7),(-1.5,7)], 4, 6)
        g.apply_translation([x, 0, 0]); gus.append(g)  # gân ngang trên đáy
    m = U([base, back, lip] + gus)
    cuts = []
    for i in range(8):                                 # khe tách 8 đoạn comb ở môi trước
        cuts.append(box(2.2, 6, 9, cx=-70 + i*20, cy=8.5, cz=3.5))
    cuts.append(box(156, 2.0, 3.2, cy=5.5, cz=5.6))   # rãnh luồn PET 0.65 + dung sai
    for x in (-64,-32,0,32,64):
        cuts.append(cyl_z(1.6, 8, x, -2, 2))           # lỗ vít kẹp Ø3.2
        cuts.append(cyl_axis(1.6, 6, "y", (x, -8.5, 9)))  # lỗ bắt khung
    return D(m, cuts)

def thingbot_tray():
    """Khay ThingBot 120x100, thành/gân/boss, khe dây; bao mạch trừ hao 90x90x45."""
    base = box(120, 100, 2.5)
    walls = [box(120, 2, 12, cy=49), box(120, 2, 12, cy=-49),
             box(2, 96, 12, cx=59), box(2, 96, 12, cx=-59)]
    ears = [box(16, 16, 2.5, cx=sx*58, cy=sy*48) for sx in (-1,1) for sy in (-1,1)]
    ribs = [box(112, 2, 2, cy=y, cz=3.5) for y in (-32,-16,0,16,32)] + \
           [box(2, 92, 2, cx=x, cz=3.5) for x in (-40,-20,0,20,40)]
    bosses = [cyl_z(4.5, 5, sx*45, sy*40, 5) for sx in (-1,1) for sy in (-1,1)]
    m = U([base] + walls + ears + ribs + bosses)
    cuts = []
    for sx in (-1,1):
        for sy in (-1,1):
            cuts.append(cyl_z(1.6, 6, sx*58, sy*48, 1.25))   # lỗ bắt khay Ø3.2
            cuts.append(cyl_z(1.6, 10, sx*45, sy*40, 4))     # lỗ boss Ø3.2
    for x in (-36, 0, 36):                                    # khe dây thành trước/sau
        cuts.append(box(18, 5, 6, cx=x, cy=49, cz=7))
        cuts.append(box(18, 5, 6, cx=x, cy=-49, cz=7))
    for y in (-24, 24):
        cuts.append(box(5, 18, 6, cx=59, cy=y, cz=7))
        cuts.append(box(5, 18, 6, cx=-59, cy=y, cz=7))
    for x in (-30, 0, 30):                                    # khe thông gió đáy
        cuts.append(slot_z(x, 0, 22, 5, -1, 4, along="y"))
    return D(m, cuts)

def duct_straight(length=120):
    """Máng dây U trống 15x15, thành 1.8, khe dây rút + lỗ bắt."""
    base = box(length, 18.6, 1.8)
    walls = [box(length, 1.8, 16.8, cy=8.4), box(length, 1.8, 16.8, cy=-8.4)]
    lip = [box(length, 3.2, 1.8, cy=7.7, cz=15.9), box(length, 3.2, 1.8, cy=-7.7, cz=15.9)]
    m = U([base] + walls + lip)
    cuts = []
    n = max(1, int(length // 30))
    for i in range(n):
        x = -length/2 + 15 + i*30
        cuts.append(box(6, 4, 3, cx=x, cy=8.4, cz=6))    # khe dây rút thành
        cuts.append(box(6, 4, 3, cx=x, cy=-8.4, cz=6))
        cuts.append(cyl_z(1.7, 5, x, 0, 0.9))            # lỗ bắt đáy Ø3.4
    return D(m, cuts)

def duct_corner():
    """Máng góc bo trong R30, U trống 15x15 (góc 90 độ)."""
    def sector(r_out, r_in, h, z0=0):
        ring = D(cyl_z(r_out, h, cz=z0+h/2, sec=96), [cyl_z(r_in, h+2, cz=z0+h/2, sec=96)])
        wedge = box(r_out, r_out, h, cx=r_out/2, cy=r_out/2, cz=z0+h/2)
        return trimesh.boolean.intersection([ring, wedge], engine=ENG)
    base = sector(48.6, 30, 1.8)
    w_in = sector(31.8, 30, 16.8)
    w_out = sector(48.6, 46.8, 16.8)
    m = U([base, w_in, w_out])
    cuts = []
    for ang in (22.5, 45, 67.5):
        a = math.radians(ang); x, y = 39.3*math.cos(a), 39.3*math.sin(a)
        cuts.append(cyl_z(1.7, 5, x, y, 0.9))
    return D(m, cuts)

def tie_tab():
    m = U([box(26, 15, 2.5), box(26, 2.5, 4, cy=6.25, cz=2)])
    cuts = [slot_z(-6, -1, 11, 2.4, -1, 5, along="y"),
            slot_z(6, -1, 11, 2.4, -1, 5, along="y"),
            cyl_z(1.7, 8, 0, 5.2, 2)]
    return D(m, cuts)

def c_hook():
    base = box(24, 16, 3)
    post = box(4, 16, 14, cx=-10)
    arm = box(18, 16, 3.5, cx=-3, cz=12.25)
    tip = box(3.5, 16, 7, cx=4.25, cz=8.5)
    rib = prism_xz([(-8,3),(2,3),(-8,10.5)], -1.5, 1.5)
    m = U([base, post, arm, tip, rib])
    cuts = [cyl_z(1.7, 6, 7, 5, 1.5), cyl_z(1.7, 6, 7, -5, 1.5),
            box(10, 6, 5, cx=-3, cz=1.5)]  # cửa giảm khối lượng đế
    return D(m, cuts)

def bearing_seat(foot=38, pitch=28, boss_h=6):
    """Đế vòng bi 625 (5x16x5): lỗ đế Ø16.1 sâu 5.2, trục Ø5.4, vai giữ."""
    plate = box(foot, foot, 5)
    boss = cyl_z(12, boss_h, cz=5+boss_h/2)
    ribs = [box(foot-6, 2.5, 3, cy=foot/2-4, cz=6.5), box(foot-6, 2.5, 3, cy=-foot/2+4, cz=6.5)]
    m = U([plate, boss] + ribs)
    top = 5 + boss_h
    cuts = [cyl_z(8.05, 5.2, cz=top-2.6),          # đế 625 Ø16.1
            cyl_z(2.7, top+2, cz=top/2)]           # lỗ trục Ø5.4
    for sx in (-1,1):
        for sy in (-1,1):
            cuts.append(cyl_z(1.7, 9, sx*pitch/2, sy*pitch/2, 2.5))
    return D(m, cuts)

def coupon_caster():
    """Coupon gá caster: tấm thử rãnh pitch + vạch khắc + shim mẫu 1.0."""
    m = U([box(56, 48, 3), box(56, 3, 6, cy=22.5, cz=3)])
    cuts = [box(24, 20, 5, cz=1.5)]
    for sx in (-14, 14):
        for sy in (-11, 11):
            cuts.append(slot_z(sx, sy, 12, 4.4, -1, 5))
    for x in (-20,-10,0,10,20):                     # vạch khắc 10mm
        cuts.append(box(0.8, 6, 1, cx=x, cy=-20, cz=3))
    return D(m, cuts)

def coupon_tray():
    """Coupon góc khay 60x50: thành/boss/khe dây/lỗ như khay thật."""
    base = box(60, 50, 2.5)
    walls = [box(60, 2, 12, cy=24), box(2, 50, 12, cx=29)]
    ribs = [box(52, 2, 2, cy=y, cz=3.5) for y in (-16, 0, 16)]
    boss = cyl_z(4.5, 5, -18, -14, 5)
    m = U([base] + walls + ribs + [boss])
    cuts = [cyl_z(1.6, 10, -18, -14, 4), box(18, 5, 6, cx=0, cy=24, cz=7),
            slot_z(12, -8, 22, 5, -1, 4, along="y")]
    return D(m, cuts)

def coupon_duct():
    return duct_straight(60)

def coupon_joint():
    """Coupon khớp: đế 625 + boss insert M3 (lỗ thử Ø4.4) + lỗ trục Ø5.4."""
    m = bearing_seat(foot=44, pitch=34, boss_h=6)
    ins = cyl_z(5, 8, 15, 15, 9)
    m = U([m, ins])
    return D(m, [cyl_z(2.2, 10, 15, 15, 9)])

# ---------- danh mục ----------
# mã, tên, hàm, số lượng, vật liệu, hướng in, support, fill, vị trí robot/ghi chú
CATALOG = [
 ("P16-CBR-L","Gá caster trái mặt y=35", caster_bracket, 1,"PETG","mặt đế xuống bàn","không",0.8,"trục xoay x=+124 z=87; mặt dưới y=35; rãnh Ø4.4 chờ đo pitch đế 37x32"),
 ("P16-CBR-R","Gá caster phải mặt y=35", lambda: mirror_x(caster_bracket()), 1,"PETG","mặt đế xuống bàn","không",0.8,"trục xoay x=-124 z=87; mặt dưới y=35"),
 ("P16-SHIM-05","Shim caster 0.5mm", lambda: caster_shim(0.5), 2,"PETG","phẳng","không",1.0,"chèn gá-caster cân chênh lún; chỉ lắp số cần"),
 ("P16-SHIM-10","Shim caster 1.0mm", lambda: caster_shim(1.0), 2,"PETG","phẳng","không",1.0,"chèn gá-caster cân chênh lún"),
 ("P16-SHIM-15","Shim caster 1.5mm", lambda: caster_shim(1.5), 2,"PETG","phẳng","không",1.0,"chèn gá-caster cân chênh lún"),
 ("P16-RAIL-L","Thanh khung dưới trái đáy y=6 vát45", lower_rail, 1,"PETG","đáy xuống bàn","không",0.7,"đáy y=6; sau lún2 còn ~4mm"),
 ("P16-RAIL-R","Thanh khung dưới phải đáy y=6 vát45", lambda: mirror_x(lower_rail()), 1,"PETG","đáy xuống bàn","không",0.7,"đáy y=6"),
 ("P16-PET-HOLDER","Giá kẹp PET comb đáy y=4", pet_comb_holder, 1,"PETG","đáy xuống bàn","không",0.75,"đáy y=4; 8 đoạn comb; rãnh PET 2.0"),
 ("P16-TB-TRAY","Khay ThingBot 120x100", thingbot_tray, 1,"PETG","đáy xuống bàn","không",0.65,"bao mạch 90x90x45; khe dây 4 thành"),
 ("P16-DUCT-120","Máng dây U15x15 thẳng 120", lambda: duct_straight(120), 4,"PETG","đáy máng xuống bàn","không",0.8,"trống trong 15x15; khe dây rút mỗi 30"),
 ("P16-DUCT-CORNER-R30","Máng dây góc bo trong R30", duct_corner, 4,"PETG","đáy máng xuống bàn","không",0.8,"bán kính uốn trong 30"),
 ("P16-TIE-TAB","Tai luồn dây rút", tie_tab, 12,"PETG","phẳng","không",0.9,"mỗi 80-100mm, góc cua, cách đầu nối 20-30"),
 ("P16-C-HOOK","Móc C giữ dây", c_hook, 8,"PETG","đế xuống bàn","nhẹ dưới tay móc nếu slicer yêu cầu",0.8,"mở ngang, tháo sửa được"),
 ("P16-BRG-BELT","Đế vòng bi 625 băng bóng", lambda: bearing_seat(38,28,6), 4,"PETG","đế xuống bàn","không",0.85,"lỗ đế Ø16.1 sâu5.2; trục Ø5.4"),
 ("P16-BRG-ROLLER","Đế vòng bi 625 con lăn hút", lambda: bearing_seat(34,24,5), 2,"PETG","đế xuống bàn","không",0.85,"hai đầu con lăn"),
 ("P16-BRG-DRUM","Đế vòng bi 625 tang tời", lambda: bearing_seat(42,32,7), 2,"PETG","đế xuống bàn","không",0.85,"hai đầu tang tời"),
 ("CP16-CASTER","Coupon gá caster/pitch/shim", coupon_caster, 1,"PETG","phẳng","không",0.9,"COUPON-GATED: đo pitch đế thật trước gá thật"),
 ("CP16-TRAY","Coupon góc khay ThingBot", coupon_tray, 1,"PETG","đáy xuống bàn","không",0.8,"COUPON-GATED: thử boss/khe dây/thành"),
 ("CP16-DUCT","Coupon máng dây U15x15", coupon_duct, 1,"PETG","đáy máng xuống bàn","không",0.8,"COUPON-GATED: thử luồn bó dây thật"),
 ("CP16-JOINT","Coupon khớp 625+insert M3", coupon_joint, 1,"PETG","đế xuống bàn","không",0.85,"COUPON-GATED: ép 625/insert, đo rơ"),
]
DENSITY = {"PETG": 1.27}

def main():
    rows, meshes = [], {}
    for code, name, fn, qty, mat, orient, support, fill, note in CATALOG:
        m = fn()
        if m.volume < 0: m.invert()
        # đưa về gốc in: min z = 0
        m.apply_translation([0, 0, -m.bounds[0][2]])
        path = os.path.join(STL_DIR, code + ".stl")
        m.export(path, file_type="stl")  # nhị phân
        chk = trimesh.load(path)
        bb = chk.bounds[1] - chk.bounds[0]
        mass = chk.volume / 1000 * DENSITY[mat] * fill
        meshes[code] = (bb, qty)
        rows.append({
            "ma": code, "ten": name, "so_luong": qty, "vat_lieu": mat,
            "huong_in": orient, "support": support,
            "khoi_luong_uoc_g_cai": round(mass, 2),
            "khoi_luong_uoc_g_tong": round(mass * qty, 2),
            "bbox_mm": "x".join(f"{v:.1f}" for v in bb),
            "tam_giac": int(len(chk.faces)),
            "watertight": bool(chk.is_watertight),
            "is_volume": bool(chk.is_volume),
            "vi_tri_ghi_chu": note,
        })
        print(code, "tri", len(chk.faces), "wt", chk.is_watertight,
              "bbox", [round(v,1) for v in bb], "g", round(mass,2))

    with open(os.path.join(HERE, "BANG-CHI-TIET-PARTIAL16.csv"), "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(rows)

    # ---- layout mặt in 256x256, shelf packing, khe 4, lề 4 ----
    items = []
    for code, (bb, qty) in meshes.items():
        for i in range(qty):
            w_, d_ = float(bb[0]), float(bb[1])
            if w_ > 248 and d_ <= 248: w_, d_ = d_, w_
            items.append((code, i+1, w_, d_))
    items.sort(key=lambda t: -t[3])
    plates, cur, x, y, shelf_h = [], [], 4.0, 4.0, 0.0
    for code, idx, w_, d_ in items:
        if x + w_ > 252:
            x = 4.0; y += shelf_h + 4; shelf_h = 0.0
        if y + d_ > 252:
            plates.append(cur); cur, x, y, shelf_h = [], 4.0, 4.0, 0.0
        cur.append({"ma": code, "ban": idx, "x": round(x,1), "y": round(y,1),
                    "rong": round(w_,1), "sau": round(d_,1)})
        x += w_ + 4; shelf_h = max(shelf_h, d_)
    if cur: plates.append(cur)
    # kiểm chồng
    overlap = 0
    for pl in plates:
        for i in range(len(pl)):
            for j in range(i+1, len(pl)):
                a, b = pl[i], pl[j]
                if (a["x"] < b["x"]+b["rong"] and b["x"] < a["x"]+a["rong"] and
                    a["y"] < b["y"]+b["sau"] and b["y"] < a["y"]+a["sau"]):
                    overlap += 1
    with open(os.path.join(HERE, "LAYOUT-MAT-IN-256.csv"), "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f); w.writerow(["mat_in","ma","ban","x_mm","y_mm","rong_mm","sau_mm"])
        for pi, pl in enumerate(plates, 1):
            for it in pl:
                w.writerow([pi, it["ma"], it["ban"], it["x"], it["y"], it["rong"], it["sau"]])
    # SVG layout
    svg = []
    for pi, pl in enumerate(plates):
        ox = pi * 270
        svg.append(f'<rect x="{ox}" y="0" width="256" height="256" fill="none" stroke="black"/>')
        svg.append(f'<text x="{ox+4}" y="14" font-size="11">Mat in {pi+1} - 256x256</text>')
        for it in pl:
            svg.append(f'<rect x="{ox+it["x"]}" y="{it["y"]}" width="{it["rong"]}" height="{it["sau"]}" '
                       f'fill="#cfe3f5" stroke="#3a7ca5"/>')
            svg.append(f'<text x="{ox+it["x"]+2}" y="{it["y"]+11}" font-size="7">{it["ma"]}</text>')
    with open(os.path.join(HERE, "LAYOUT-MAT-IN-256.svg"), "w", encoding="utf-8") as f:
        f.write(f'<svg xmlns="http://www.w3.org/2000/svg" width="{len(plates)*270}" height="266">'
                + "".join(svg) + "</svg>")

    ver = {
        "nhan": "PARTIAL/DRAFT - COUPON-GATED - chua san sang in toan robot",
        "so_loai_chi_tiet": len(rows),
        "tong_ban_in": sum(r["so_luong"] for r in rows),
        "tat_ca_watertight": all(r["watertight"] for r in rows),
        "tat_ca_is_volume": all(r["is_volume"] for r in rows),
        "bbox_max_mm": max(max(float(v) for v in r["bbox_mm"].split("x")) for r in rows),
        "so_mat_in_256": len(plates),
        "layout_chong_lap": overlap,
        "khoi_luong_uoc_tong_g": round(sum(r["khoi_luong_uoc_g_tong"] for r in rows), 1),
        "chi_tiet": rows,
    }
    with open(os.path.join(HERE, "verification.json"), "w", encoding="utf-8") as f:
        json.dump(ver, f, ensure_ascii=False, indent=1)
    print("plates", len(plates), "overlap", overlap, "mass", ver["khoi_luong_uoc_tong_g"])

if __name__ == "__main__":
    main()
