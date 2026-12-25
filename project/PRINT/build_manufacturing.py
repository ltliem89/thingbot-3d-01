#!/usr/bin/env python3
"""ThingBot HG-1 partial-11 manufacturing pass (sprint 25/12/2026, dot 2).

Reproducible, stdlib+numpy only. Does NOT overwrite any release.
Outputs classification / audit / coupon STL / improved-part STL / bed layout
into this directory. All interface dimensions that depend on unmeasured kit
are labelled PROVISIONAL/BLOCKED in the manifests; nothing here is
READY_TO_PRINT or self-approved.
"""
import csv, json, math, os, hashlib, collections, struct, sys
# Optional triangulation engine (pip install mapbox-earcut); falls back to
# the built-in ear clipper. /tmp/mfg_deps is where this sprint installed it.
if os.path.isdir('/tmp/mfg_deps'):
    sys.path.insert(0, '/tmp/mfg_deps')
try:
    import mapbox_earcut as _earcut
    import numpy as _np
except Exception:
    _earcut = None

HERE = os.path.dirname(os.path.abspath(__file__))
SPRINT = os.path.dirname(HERE)
CAND = os.path.join(SPRINT, 'mechanical/HG1_R4_RELEASE_CANDIDATE')
PRINT = os.path.join(SPRINT, 'print')

# ---------------------------------------------------------------- mesh core
def signed_area(poly):
    return 0.5 * sum(poly[i][0]*poly[(i+1) % len(poly)][1] -
                     poly[(i+1) % len(poly)][0]*poly[i][1] for i in range(len(poly)))

def ensure(poly, ccw=True):
    poly = list(poly)
    if (signed_area(poly) > 0) != ccw:
        poly.reverse()
    return poly

def seg_intersect(a, b, c, d):
    def orient(p, q, r):
        v = (q[0]-p[0])*(r[1]-p[1]) - (q[1]-p[1])*(r[0]-p[0])
        return 0 if abs(v) < 1e-9 else (1 if v > 0 else -1)
    o1, o2, o3, o4 = orient(a, b, c), orient(a, b, d), orient(c, d, a), orient(c, d, b)
    return o1 != o2 and o3 != o4 and 0 not in (o1, o2, o3, o4)

def point_in_poly(pt, poly):
    x, y = pt; inside = False; n = len(poly)
    for i in range(n):
        x1, y1 = poly[i]; x2, y2 = poly[(i+1) % n]
        if (y1 > y) != (y2 > y):
            if x < (x2-x1)*(y-y1)/(y2-y1) + x1:
                inside = not inside
    return inside

def eliminate_holes(outer, holes):
    outer = ensure(outer, True)
    subdivided = []
    for i in range(len(outer)):
        a, b = outer[i], outer[(i+1) % len(outer)]
        subdivided.append(a)
        seg_len = math.hypot(b[0]-a[0], b[1]-a[1])
        parts = int(seg_len // 8)
        for k in range(1, parts+1):
            t = k/(parts+1)
            subdivided.append((a[0]+t*(b[0]-a[0]), a[1]+t*(b[1]-a[1])))
    outer = subdivided
    original_vertices = set(outer)
    holes = [ensure(h, False) for h in holes]
    holes.sort(key=lambda h: -max(p[0] for p in h))
    for hi_hole, hole in enumerate(holes):
        hi = max(range(len(hole)), key=lambda i: hole[i][0])
        hp = hole[hi]
        # bridge from rightmost hole point to a visible vertex, preferring +X
        cands = sorted((i for i in range(len(outer)) if outer[i] in original_vertices),
                       key=lambda i: (outer[i][0] < hp[0],
                                      (outer[i][0]-hp[0])**2 + (outer[i][1]-hp[1])**2))
        chosen = None
        for oi in cands:
            op = outer[oi]
            mid = ((hp[0]+op[0])/2, (hp[1]+op[1])/2)
            if not point_in_poly(mid, outer):
                continue
            if any(point_in_poly(mid, h) for h in holes):
                continue
            bad = False
            for poly in [outer] + holes:
                n = len(poly)
                for i in range(n):
                    a, b = poly[i], poly[(i+1) % n]
                    if a in (hp, op) or b in (hp, op):
                        continue
                    if seg_intersect(hp, op, a, b):
                        bad = True; break
                if bad: break
            if not bad:
                chosen = oi; break
        if chosen is None:
            raise ValueError('cannot bridge hole')
        hole_rot = hole[hi:] + hole[:hi]
        outer = outer[:chosen+1] + hole_rot + [hole_rot[0], outer[chosen]] + outer[chosen+1:]
    return outer, subdivided

def ear_clip(poly):
    idx = list(range(len(poly))); tris = []
    def cross(a, b, c):
        return (b[0]-a[0])*(c[1]-a[1]) - (b[1]-a[1])*(c[0]-a[0])
    def in_tri(p, a, b, c):
        return cross(a, b, p) > 1e-9 and cross(b, c, p) > 1e-9 and cross(c, a, p) > 1e-9
    guard = 0
    while len(idx) > 3:
        guard += 1
        if guard > 100000: raise ValueError('ear clip stuck')
        clipped = False
        for k in range(len(idx)):
            i0, i1, i2 = idx[k-1], idx[k], idx[(k+1) % len(idx)]
            a, b, c = poly[i0], poly[i1], poly[i2]
            if abs(cross(a, b, c)) <= 1e-9:
                del idx[k]; clipped = True; break
            if cross(a, b, c) < 0: continue
            if any(in_tri(poly[j], a, b, c) for j in idx if j not in (i0, i1, i2)):
                continue
            tris.append((i0, i1, i2)); del idx[k]; clipped = True; break
        if not clipped: raise ValueError('no ear found')
    tris.append(tuple(idx))
    return tris

def extrude(outer, holes, z0, z1):
    """Prism along +Z. Returns list of triangles (3D points), outward normals."""
    outer = ensure(outer, True)
    holes = [ensure(h, False) for h in (holes or [])]
    loops = [outer] + holes
    if _earcut is not None:
        coords = _np.array([p for loop in loops for p in loop], dtype=_np.float64)
        rings = _np.cumsum([len(loop) for loop in loops]).astype(_np.uint32)
        idx = _earcut.triangulate_float64(coords, rings)
        flat = [p for loop in loops for p in loop]
        tris2d = [(flat[idx[i]], flat[idx[i+1]], flat[idx[i+2]])
                  for i in range(0, len(idx), 3)]
    else:
        merged, _sub = eliminate_holes(outer, holes)
        tris2d = [(merged[i], merged[j], merged[k]) for i, j, k in ear_clip(merged)]
    T = []
    for a, b, c in tris2d:
        if signed_area([a, b, c]) < 0:
            b, c = c, b
        T.append(((a[0], a[1], z1), (b[0], b[1], z1), (c[0], c[1], z1)))
        T.append(((a[0], a[1], z0), (c[0], c[1], z0), (b[0], b[1], z0)))
    for loop in loops:
        n = len(loop)
        for i in range(n):
            a, b = loop[i], loop[(i+1) % n]
            A, B = (a[0], a[1], z0), (b[0], b[1], z0)
            C, D = (b[0], b[1], z1), (a[0], a[1], z1)
            T.append((A, B, C)); T.append((A, C, D))
    return T

def transform(tris, fn, flip=False):
    out = []
    for t in tris:
        nt = tuple(fn(p) for p in t)
        out.append((nt[0], nt[2], nt[1]) if flip else nt)
    return out

def translate(tris, dx, dy, dz):
    return transform(tris, lambda p: (p[0]+dx, p[1]+dy, p[2]+dz))

# polygon helpers (centred at origin unless noted)
def rect(w, d, cx=0.0, cy=0.0):
    return [(cx-w/2, cy-d/2), (cx+w/2, cy-d/2), (cx+w/2, cy+d/2), (cx-w/2, cy+d/2)]

def circle(r, cx=0.0, cy=0.0, n=40):
    return [(cx+r*math.cos(2*math.pi*i/n), cy+r*math.sin(2*math.pi*i/n)) for i in range(n)]

def slot(length, width, cx=0.0, cy=0.0, along_x=True, n=10):
    """Capsule hole polygon, overall length x width."""
    r = width/2; hl = max(length/2 - r, 0.0); pts = []
    for i in range(n+1):
        a = -math.pi/2 + math.pi*i/n
        pts.append((hl + r*math.cos(a), r*math.sin(a)))
    for i in range(n+1):
        a = math.pi/2 + math.pi*i/n
        pts.append((-hl + r*math.cos(a), r*math.sin(a)))
    if not along_x:
        pts = [(y, x) for x, y in pts]
    return [(x+cx, y+cy) for x, y in pts]

def rounded_rect(w, d, r, n=6):
    pts = []
    for cx, cy, a0 in [(w/2-r, d/2-r, 0), (-w/2+r, d/2-r, 90),
                       (-w/2+r, -d/2+r, 180), (w/2-r, -d/2+r, 270)]:
        for i in range(n+1):
            a = math.radians(a0 + 90*i/n)
            pts.append((cx + r*math.cos(a), cy + r*math.sin(a)))
    return pts

def plate(w, d, t, holes=(), z0=0.0):
    return extrude(rect(w, d), list(holes), z0, z0+t)

def ring(r_out, r_in, t, cx=0.0, cy=0.0, z0=0.0, n=48):
    return extrude(circle(r_out, cx, cy, n), [circle(r_in, cx, cy, n)], z0, z0+t)

def channel(length, w, h, wall=3.0):
    """U-channel, length along Z, opening +Y. Bbox w x h x length, centred XY."""
    x, y = w/2, h/2; iw = x - wall
    prof = [(-x, -y), (x, -y), (x, y), (iw, y), (iw, -y+wall),
            (-iw, -y+wall), (-iw, y), (-x, y)]
    return extrude(prof, [], -length/2, length/2)

def gt2_pulley(teeth, bore_d, width=6.0, hub_d=None, hub_w=4.0):
    """Provisional GT2 tooth blank: trapezoid teeth on pitch circle.
    Tooth depth is a fit-check approximation only (BLOCKED vs real pulley)."""
    rp = teeth*2.0/(2*math.pi)
    r_tip, r_root = rp - 0.25, rp - 0.95
    pts = []
    for i in range(teeth):
        a = 2*math.pi*i/teeth; step = 2*math.pi/teeth
        for frac, r in [(0.00, r_root), (0.30, r_root), (0.45, r_tip),
                        (0.70, r_tip), (0.85, r_root)]:
            ang = a + frac*step
            pts.append((r*math.cos(ang), r*math.sin(ang)))
    tris = extrude(pts, [circle(bore_d/2, n=32)], 0, width)
    if hub_d:
        tris += ring(hub_d/2, bore_d/2, hub_w, z0=width, n=40)
    return tris

def write_stl(path, tris, name):
    with open(path, 'w') as f:
        f.write(f'solid {name}\n')
        for a, b, c in tris:
            ux, uy, uz = b[0]-a[0], b[1]-a[1], b[2]-a[2]
            vx, vy, vz = c[0]-a[0], c[1]-a[1], c[2]-a[2]
            nx, ny, nz = uy*vz-uz*vy, uz*vx-ux*vz, ux*vy-uy*vx
            ln = math.sqrt(nx*nx+ny*ny+nz*nz) or 1.0
            f.write(f' facet normal {nx/ln:.6g} {ny/ln:.6g} {nz/ln:.6g}\n  outer loop\n')
            for p in (a, b, c):
                f.write(f'   vertex {p[0]:.4f} {p[1]:.4f} {p[2]:.4f}\n')
            f.write('  endloop\n endfacet\n')
        f.write(f'endsolid {name}\n')

def mesh_stats(tris):
    xs = [p[0] for t in tris for p in t]; ys = [p[1] for t in tris for p in t]
    zs = [p[2] for t in tris for p in t]
    vol = 0.0
    for a, b, c in tris:
        vol += (a[0]*(b[1]*c[2]-c[1]*b[2]) - a[1]*(b[0]*c[2]-c[0]*b[2])
                + a[2]*(b[0]*c[1]-c[0]*b[1]))/6.0
    edges = collections.Counter()
    for t in tris:
        for i in range(3):
            e = tuple(sorted((tuple(round(v, 3) for v in t[i]),
                              tuple(round(v, 3) for v in t[(i+1) % 3]))))
            edges[e] += 1
    boundary = sum(1 for v in edges.values() if v == 1)
    nonman = sum(1 for v in edges.values() if v > 2)
    return dict(triangles=len(tris),
                bbox=[round(max(xs)-min(xs), 2), round(max(ys)-min(ys), 2),
                      round(max(zs)-min(zs), 2)],
                volume_mm3=round(abs(vol), 1), boundary_edges=boundary,
                nonmanifold_edges=nonman)

def sha256(path):
    return hashlib.sha256(open(path, 'rb').read()).hexdigest()

# ------------------------------------------------------------------- audit
def parse_stl(path):
    data = open(path, 'rb').read()
    tris = []
    if len(data) >= 84:
        n = struct.unpack('<I', data[80:84])[0]
        if 84 + 50*n == len(data):
            for i in range(n):
                off = 84 + 50*i
                v = struct.unpack('<12fH', data[off:off+50])
                tris.append(((v[3], v[4], v[5]), (v[6], v[7], v[8]), (v[9], v[10], v[11])))
            return tris
    verts = []
    for line in data.decode('utf-8', 'ignore').splitlines():
        s = line.split()
        if len(s) == 4 and s[0] == 'vertex':
            verts.append(tuple(float(x) for x in s[1:4]))
    return [tuple(verts[i:i+3]) for i in range(0, len(verts)-2, 3)]

def read_csv(path):
    with open(path, newline='') as f:
        return list(csv.DictReader(f))

def write_csv(path, rows, fields):
    with open(path, 'w', newline='') as f:
        w = csv.DictWriter(f, fieldnames=fields); w.writeheader()
        for r in rows: w.writerow({k: r.get(k, '') for k in fields})

# ------------------------------------------------------------- classification
STRICT2ROUTE = {'PRINT_3D': 'PRINT', 'SELF_MAKE': 'MAKE', 'BUY_KIT': 'BUY-KIT',
                'SELF_MAKE_COMPOSITE_UNRESOLVED': 'MAKE',
                'ENVELOPE_SEGMENT': 'ENVELOPE'}

def build_classification():
    old = {r['id']: r for r in read_csv(os.path.join(PRINT, 'classification_288.csv'))}
    cand = read_csv(os.path.join(CAND, 'CAD/part_map.csv'))
    rows = []
    for r in cand:
        pid = r['id']
        if pid == 'M3P48':
            strict, tier = 'BUY_KIT', ''
            action = ('Mua puly GT2 48T bore D5 (partial-11 thay M3P36); do flange/bore/'
                      'set-screw that truoc khi khoa bracket; BLOCKED bench M3.')
        else:
            o = old[pid]; strict, tier = o['strict_classification'], o['print_tier']
            action = o['action']
            if pid in ('M3BR', 'M3SHBR'):
                action = ('Composite PETG/alu chua tach: in than PETG co slot dieu chinh tam '
                          '58.9-61.9mm + insert/alu stiffener rieng; chua phat hanh in '
                          'truoc coupon CP-M3A/CP-BOSS.')
            if pid == 'SUPSW':
                action = ('In PETG 20x3x16 (partial-11 nho lai tu 24mm); lo cong tac '
                          'PROVISIONAL chua do cong tac that.')
        route = STRICT2ROUTE[strict]
        if strict == 'SELF_MAKE_COMPOSITE_UNRESOLVED':
            route = 'MAKE'  # composite: printed body + self-made insert, not pure PRINT
        rows.append(dict(id=pid, name=r['name'], group=r['group'], size_mm=r['size_mm'],
                         material=r['material'], route=route, strict_classification=strict,
                         print_tier=tier, custom_print_source=r['custom_print'],
                         mass_g_est=r['mass_g_est'], provisional=r['provisional'],
                         action=action, note=r['note']))
    return rows

def audit_candidate_stl(cand_rows):
    stl_dir = os.path.join(CAND, 'PRINT/STL')
    by_id = {}
    for fn in sorted(os.listdir(stl_dir)):
        if fn.endswith('.stl'):
            by_id[fn.split('_')[0]] = fn
    rows = []
    for pid, fn in sorted(by_id.items()):
        tris = parse_stl(os.path.join(stl_dir, fn))
        st = mesh_stats(tris)
        rows.append(dict(id=pid, stl_file=fn, triangles=st['triangles'],
                         bbox_x_mm=st['bbox'][0], bbox_y_mm=st['bbox'][1],
                         bbox_z_mm=st['bbox'][2], max_dim_mm=max(st['bbox']),
                         over_256=max(st['bbox']) > 256,
                         solid_box_12tri=st['triangles'] == 12,
                         volume_mm3=st['volume_mm3'],
                         boundary_edges=st['boundary_edges'],
                         nonmanifold_edges=st['nonmanifold_edges'],
                         sha256=sha256(os.path.join(stl_dir, fn))))
    return rows

# ------------------------------------------------------------------ coupons
def build_coupons():
    """Returns {code: (tris, purpose, pass_criterion, blocked)}."""
    C = {}
    # CP-BOSS: plate with pilot/clearance holes + loose boss tubes OD9/OD10
    tris = plate(90, 40, 3, [circle(2.5/2, -30, 0), circle(3.4/2, -10, 0),
                             circle(2.5/2, 10, 0), circle(3.4/2, 30, 0)])
    tris += translate(ring(9/2, 2.5/2, 10, n=36), -30, 12, 3)
    tris += translate(ring(10/2, 3.4/2, 10, n=36), 30, 12, 3)
    tris += translate(ring(9/2, 3.4/2, 10, n=36), -10, -12, 3)
    tris += translate(ring(10/2, 2.5/2, 10, n=36), 10, -12, 3)
    C['CP-BOSS'] = (tris, 'Boss M3 OD9/OD10, pilot 2.5, clearance 3.4, insert brass',
                    'Siet/thao 5 lan khong nut, insert khong xoay/tuot',
                    'Loai insert/vit that chua chot; in dung vat lieu/profile se dung')
    # CP-SEAT: 625 bearing seats 16.0/16.1/16.2 + lip rings
    tris = plate(96, 40, 4, [circle(16.0/2, -32, 0, 48), circle(16.1/2, 0, 0, 48),
                             circle(16.2/2, 32, 0, 48)])
    for x in (-32, 0, 32):
        tris += ring(22/2, 16.1/2, 2, cx=x, z0=4, n=48)
    C['CP-SEAT'] = (tris, 'Seat vong bi 625 D16.0/16.1/16.2 + go chan',
                    'O 625 ep nhe, quay tron, endplay 0.2-0.5mm',
                    'OD vong bi that chua do; chi mo in boss sau coupon dat')
    # CP-TT: U nest (provisional TT body 22 wide) + clamp bar + shaft end plate
    nest = channel(64, 30, 24, wall=3)          # inner width 24 = TT22 +1/side prov.
    nest = transform(nest, lambda p: (p[2], p[0], p[1]+12))  # length->X, up->Z
    clamp = translate(plate(64, 30, 3, [circle(3.4/2, -26, 0), circle(3.4/2, 26, 0)]), 0, 0, 24)
    endp = extrude(rect(30, 24), [circle(16.1/2, 0, 2, 48)], 0, 3)
    endp = transform(endp, lambda p: (32, p[0], p[1]+12))
    tris = nest + clamp + endp
    C['CP-TT'] = (tris, 'Hoc TT vang + nap kep + tam dau seat 625 (than TT 22mm PROVISIONAL)',
                  'Khe om 0.3-0.5mm/ben, dong tam o 625, thao/lap 3 lan',
                  'Kich thuoc than/tai/truc TT that chua do - BLOCKED khoa hoc')
    # CP-GUI: square guide holes for 15x15 / 12x12 mast tubes, 2 clearances each
    holes = [rect(15.3, 15.3, -36, 10), rect(15.6, 15.6, -12, 10),
             rect(12.3, 12.3, 12, 10), rect(12.6, 12.6, 34, 10),
             slot(30, 3.4, -24, -14), slot(30, 3.4, 24, -14)]
    tris = plate(96, 44, 8, holes)
    C['CP-GUI'] = (tris, 'Guide cot 15x15/12x12 khe 0.15/0.30mm/ben + slot shim',
                   'Truot khong ket, khoa giu tai, khong rac ngang qua muc',
                   'Ong nhom that chua do tiet dien/that; shim chot sau do')
    # CP-PUL: 20T pulley blank + hub variants bore 5.0/5.2
    tris = gt2_pulley(20, 5.0, 6, hub_d=12, hub_w=4)
    tris += translate(gt2_pulley(20, 5.2, 6, hub_d=12, hub_w=4), 34, 0, 0)
    tris += translate(plate(70, 24, 3, [circle(5.2/2, -17, 0, 32),
                                        circle(5.2/2, 17, 0, 32)]), 17, -26, 0)
    C['CP-PUL'] = (tris, 'Puly GT2 20T in thu bore D5.0/5.2 + hub (chi kiem fit)',
                   '20 vong hai chieu khong leo/tuot, lech mat dai <=0.5mm',
                   'Bien dang rang GT2 in la xap xi; puly thi mua, do bore/flange that')
    # CP-M3A: 48T + 20T + slotted bracket, centre distance 60.34 slot 58.9-61.9
    tris = gt2_pulley(48, 5.0, 6, hub_d=14, hub_w=4)
    tris += translate(gt2_pulley(20, 5.0, 6, hub_d=12, hub_w=4), 60.34, 0, 0)
    br = plate(96, 24, 4, [slot(14, 3.4, -30.17, 0), slot(14, 3.4, 30.17, 0),
                           circle(3.4/2, -44, 8), circle(3.4/2, 44, 8),
                           circle(3.4/2, -44, -8), circle(3.4/2, 44, -8)])
    tris += translate(br, 30.17, -34, 0)
    C['CP-M3A'] = (tris, 'Cap M3 partial-11 GT2 48:20 dai190 tam60.34 slot58.9-61.9 + bracket',
                   'Khong nhay rang khi tai bench; toc do co tai/pin thap dat cong M3',
                   'BLOCKED bench dong/nhiet/ket; puly/dai thi mua, in chi kiem fit')
    # CP-S3: pocket fingers centre 51 / clear 45 + cam disc
    tris = plate(110, 54, 3, [slot(40, 3.4, 0, -20), slot(40, 3.4, 0, 20)])
    for sx in (-25.5, 25.5):  # finger blocks: inner faces 45 apart (51-6)
        blk = extrude(rounded_rect(6, 34, 3), [circle(3.4/2, 0, 10)], 0, 14)
        tris += translate(blk, sx, 0, 3)
    for sy in (-23.5, 23.5):  # channel walls, inner clear 44 (ball D40 prov.)
        tris += translate(plate(110, 3, 14), 0, sy, 3)
    cam_pts = []
    for i in range(48):
        a = 2*math.pi*i/48
        r = 13 + 4*max(0.0, math.cos(a))**3
        cam_pts.append((r*math.cos(a), r*math.sin(a)))
    tris += translate(extrude(cam_pts, [circle(3.4/2)], 0, 4), 0, -44, 0)
    C['CP-S3'] = (tris, 'Pocket S3 tam ngon 51/khe sang 45/kenh 44 + cam (bong D40 PROVISIONAL)',
                  'Dung 1 bong lap lai, khong double-feed/ket tren bench bong that',
                  'Duong kinh bong that + servo/link chua bench - BLOCKED khoa pocket')
    # CP-THIN: two 240x34x1.5 strips, plain vs ribbed/windowed
    tris = plate(240, 34, 1.5, [circle(3.4/2, x, 0) for x in (-110, -55, 0, 55, 110)])
    win = [rect(36, 18, x, 0) for x in (-88, -44, 0, 44, 88)]
    tris += translate(plate(240, 34, 1.5, win), 0, 44, 0)
    for x in (-110, -66, -22, 22, 66, 110):
        tris += translate(plate(3, 34, 4), x, 44, 1.5)
    C['CP-THIN'] = (tris, 'Tam PETG 1.5mm dai 240 (B05/SHELL1) ban tron vs cua so+gan',
                    'Khong cong lam mat khe bong; FAIL thi tach B05/sleeve',
                    'Profile/may/vat lieu that chua chot; B05 250mm khong brim la rui ro')
    # CP-CHA: corner joint two plates with hole grids
    horiz = translate(plate(70, 47, 3, [circle(3.4/2, x, y) for x in (-24, 0, 24) for y in (-14, 14)]), 0, 1.5, 0)
    vert = extrude(rect(70, 47), [circle(3.4/2, x, y) for x in (-18, 6) for y in (-12, 12)], 0, 3)
    vert = transform(vert, lambda p: (p[0], -25+1.5, p[1]+26.5))
    tris = horiz + vert
    C['CP-CHA'] = (tris, 'Khop khung hong-dam ngang goc 90, luoi lo M3',
                   'Ho <=0.3mm, cheo lech <=0.5mm, thao/lap 3 lan',
                   'Vi tri lo mating that chua khoa; chi kiem do cung/ghep goc')
    # CP-JAW: V-jaw pair + pawl profile with pivot holes
    def jaw(sign=1):
        prof = [(-5, -13), (5, -13), (5, 13), (-5, 13), (-5, 5), (1.5, 0), (-5, -5)]
        return extrude(prof, [circle(3.4/2, 0, -9)], 0, 10)
    tris = jaw() + translate(jaw(), 22, 0, 0)
    pawl = [(-16, -5), (10, -5), (16, 0), (10, 3), (4, 3), (4, 7), (-8, 7), (-16, 3)]
    tris += translate(extrude(pawl, [circle(5.2/2, -10, 0, 32)], 0, 5), 11, -30, 0)
    ratchet_pts = []
    for i in range(18):
        a = 2*math.pi*i/18; step = 2*math.pi/18
        for frac, r in [(0, 15.5), (0.75, 18)]:
            ang = a + frac*step
            ratchet_pts.append((r*math.cos(ang), r*math.sin(ang)))
    tris += translate(extrude(ratchet_pts, [circle(5.2/2, n=32)], 0, 5), 11, 34, 0)
    C['CP-JAW'] = (tris, 'Kep co S2 V-jaw + pawl/coc S5 (cot co D chua do PROVISIONAL)',
                   'Mat dien van giu, servo mo/nha duoc, khong truot khi keo/treo thu',
                   'Duong kinh cot co + luc kep/treo chua bench - BLOCKED khoa V')
    return C

# --------------------------------------------------------- improved parts
def plate_part(size, holes):
    """Plate whose normal is the thinnest axis; bbox preserved."""
    a, b, c = size; dims = [a, b, c]; t_axis = min(range(3), key=lambda i: dims[i])
    others = [i for i in range(3) if i != t_axis]
    tris = extrude(rect(dims[others[0]], dims[others[1]]), holes, -dims[t_axis]/2, dims[t_axis]/2)
    def fn(p):
        out = [0, 0, 0]; out[others[0]] = p[0]; out[others[1]] = p[1]; out[t_axis] = p[2]
        return tuple(out)
    # permutation parity
    perm = others + [t_axis]
    inv = sum(1 for i in range(3) for j in range(i+1, 3) if perm[i] > perm[j])
    return transform(tris, fn, flip=(inv % 2 == 1))

def channel_part(size, wall=3.0):
    a, b, c = size; dims = [a, b, c]; l_axis = max(range(3), key=lambda i: dims[i])
    others = [i for i in range(3) if i != l_axis]
    w = min(wall, dims[others[0]]/2 - 0.6, dims[others[1]] - 0.6)
    tris = channel(dims[l_axis], dims[others[0]], dims[others[1]], wall=max(w, 1.2))
    def fn(p):
        out = [0, 0, 0]; out[others[0]] = p[0]; out[others[1]] = p[1]; out[l_axis] = p[2]
        return tuple(out)
    perm = others + [l_axis]
    inv = sum(1 for i in range(3) for j in range(i+1, 3) if perm[i] > perm[j])
    return transform(tris, fn, flip=(inv % 2 == 1))

def build_improved(cand_by_id):
    """Manufacturing-geometry variants for the most important box parts.
    Local coordinates, bbox = declared size. Hole positions that mate with
    unmeasured kit are PROVISIONAL."""
    out = {}
    def size(pid):
        return tuple(float(x) for x in cand_by_id[pid]['size_mm'].split('x'))
    def add(pid, tris, change, blocked):
        out[pid] = (tris, change, blocked)
    # channel rails / ribs / posts (solid box -> U-channel, wall 3 or scaled)
    for pid in ['A01LT', 'A01LB', 'A01RT', 'A01RB', 'A08F', 'A08M', 'A08R',
                'A10T', 'A10B', 'SUPHL', 'SUPHR', 'SUPM3L', 'SUPM3R']:
        add(pid, channel_part(size(pid), 3.0),
            'Hop dac -> U-channel thanh 3mm (giong note 3mm-wall/hollow)',
            'Huong mo channel + lo vit mating chua khoa; kiem cung/voeng coupon')
    for pid in ['A09LT', 'A09LB', 'A09RT', 'A09RB']:
        add(pid, channel_part(size(pid), 2.0),
            'Hop dac -> U-channel thanh 2mm', 'Lo vit mating chua khoa')
    # gussets: triangular profile + 2 holes, no window in caster load path
    for pid in ['A01LF', 'A01RF']:
        a, b, c = size(pid)
        prof = [(-c/2, -b/2), (c/2, -b/2), (-c/2, b/2)]
        tris = extrude(prof, [circle(3.4/2, -c/2+8, -b/2+6)],
                       -a/2, a/2)
        tris = transform(tris, lambda p: (p[2], p[1], p[0]), flip=True)
        add(pid, tris, 'Hop dac -> tam giac gusset + lo M3, khong cua so duong tai caster',
            'Vi tri lo mating PROVISIONAL')
    # battery trays + ends: strap slots / lightening
    for pid in ['BAT1', 'BAT2']:
        add(pid, plate_part(size(pid), [slot(10, 4, 0, -20, along_x=False),
                                        slot(10, 4, 0, 20, along_x=False),
                                        rect(6, 24, 0, 0)]),
            'Khay dac -> slot day strap + cua so giam lieu',
            'Cell/khay that chua do; strap+foam bench')
    for pid in ['BAT1W1', 'BAT1W2', 'BAT2W1', 'BAT2W2']:
        add(pid, plate_part(size(pid), [circle(6, 0, 0, 36)]),
            'Dau khay dac -> lo tron D12 nhe + dan cell',
            'Cell D18 danh nghia, chua do cell/khay that')
    # ThingBot tray + posts, receiver shelf: slots for unmeasured board
    add('TB1', plate_part(size('TB1'), [slot(30, 4, x, y) for x in (-38, 38) for y in (-11, 11)]
                          + [rect(40, 14, 0, 0)]),
        'Khay dac -> slot bat mach + cua so day/thoat nhiet',
        'Kich thuoc mach ThingBot chua do - BLOCKED khoa lo')
    for pid in ['SUPTB1', 'SUPTB2', 'SUPTB3', 'SUPTB4']:
        add(pid, channel_part(size(pid), 2.0), 'Coc dac -> channel 2mm',
            'Lo vit dau coc chua khoa')
    add('SUPRX2', plate_part(size('SUPRX2'), [slot(24, 4, x, y) for x in (-20, 20) for y in (-10, 10)]),
        'Shelf dac -> slot bat receiver/day', 'Receiver that chua do')
    add('SUPRX', channel_part(size('SUPRX'), 2.5), 'Bracket dac -> channel 2.5mm',
        'Lo mating chua khoa')
    add('SUPSW', plate_part(size('SUPSW'), [circle(5, 0, 0, 32),
                                            circle(3.4/2, -7.5, 0), circle(3.4/2, 7.5, 0)]),
        'Bracket cong tac partial-11 20x3x16 + lo D10 PROVISIONAL + 2 lo M3',
        'Cong tac that chua do duong kinh/ren - BLOCKED khoa lo')
    # supports with end holes + lightening window
    for pid, win in [('SUPBLLO', (8, 4)), ('SUPBRLO', (8, 4)),
                     ('SUPBLHI', (6, 16)), ('SUPBRHI', (6, 16)),
                     ('SUPHLA', (6, 4)), ('SUPHRA', (6, 4)),
                     ('SUPSHL', (4, 18)), ('SUPSHR', (4, 18))]:
        a, b, c = size(pid)
        dims = [a, b, c]; t_axis = min(range(3), key=lambda i: dims[i])
        others = [dims[i] for i in range(3) if i != t_axis]
        holes = [rect(min(win[0], others[0]-4), min(win[1], others[1]-4), 0, 0)]
        add(pid, plate_part(size(pid), holes),
            'Khoi dac -> cua so giam lieu giua, giu nguyen dau bat',
            'Lo vit dau bat chua khoa vi tri mating')
    add('SUPS1', channel_part(size('SUPS1'), 3.0),
        'Bracket S1 dac -> channel 3mm', 'Lo servo S1 chua do horn/tai that')
    add('SUPM4', plate_part(size('SUPM4'), [slot(24, 4.5, 0, -24, along_x=False),
                                            slot(24, 4.5, 0, 24, along_x=False)]),
        'Tam M4 dac -> 2 slot dieu chinh vi tri TT',
        'Tai/truc TT that chua do; slot chi la du phong dieu chinh')
    # hopper lintels / funnel walls: windows outside ball lane (provisional)
    for pid in ['H03TL', 'H03TR']:
        add(pid, plate_part(size(pid), [rect(20, 6, -16, 0.6), rect(20, 6, 16, -0.6)]),
            'Lintel dac -> 2 cua so giam lieu', 'Kiem khe mang xa gap khi soi that')
    for pid in ['FUNL', 'FUNR']:
        add(pid, plate_part(size(pid), [rect(24, 20, x, y) for x, y in [(-28, 3), (0, -3), (28, 3)]]),
            'Vach pheu dac -> cua so giam lieu (CANH BAO: kiem bong lot qua cua so)',
            'FAIL neu bong D40 lot/ket cua so; chi dung sau bench duong bong')
    # gate doors: hinge holes + lightening
    for pid in ['CH3', 'CH0']:
        add(pid, plate_part(size(pid), [circle(2.2, x, 19) for x in (-18, 0, 18)]
                            + [rect(30, 24, 0, -4)]),
            'Cua dac -> lo ban le D4.4 + cua so giam lieu',
            'Truc ban le/link S3 chua bench dung-mot-bong')
    # winch bearing plates: 625 seat + holes
    for pid in ['SUPW1L', 'SUPW1R']:
        add(pid, plate_part(size(pid), [circle(16.1/2, 0, 0, 48),
                                        circle(3.4/2, -24, -14), circle(3.4/2, 24, -14),
                                        circle(3.4/2, -24, 14), circle(3.4/2, 24, 14)]),
            'Tam do toi dac -> seat 625 D16.1 + 4 lo M3',
            'Tam truc tang that chua do; seat theo CP-SEAT')
    # mast tie plates: 4 holes, no window (load zone)
    for pid in ['SUPCL', 'SUPCR']:
        add(pid, plate_part(size(pid), [circle(3.4/2, x, y) for x in (-20, 20) for y in (-18, 18)]),
            'Tam tie dac -> 4 lo M3, khong cua so vung tai cot',
            'Vi tri lo mating PROVISIONAL')
    # S3 fingers/tips, S2 jaws/pads, flag head, indicators
    for pid in ['S3FA', 'S3FB']:
        a, b, c = size(pid)
        prof = rounded_rect(a, b, 5)
        tris = extrude(prof, [circle(3.4/2, -a/2+8, 0), circle(3.4/2, a/2-10, 0)],
                       -c/2, c/2)
        add(pid, tris, 'Ngon S3 hop -> profile bo goc R5 + lo truc/link',
            'Tam ngon 51/khe 45 giu nguyen; bench dung-mot-bong BLOCKED')
    for pid in ['S3TIPA', 'S3TIPB']:
        a, b, c = size(pid)
        prof = slot(a, b)  # capsule footprint
        tris = extrude(prof, [], -c/2, c/2)
        add(pid, tris, 'Dau ngon TPU hop -> capsule bo tron',
            'Do cung TPU + bench ket/double-feed BLOCKED')
    for pid in ['S2JAW1', 'S2JAW2']:
        a, b, c = size(pid)
        prof = [(-b/2, -a/2), (b/2, -a/2), (b/2, a/2), (-b/2, a/2),
                (-b/2, 3), (-b/2+6, 0), (-b/2, -3)]
        tris = extrude(prof, [circle(3.4/2, b/2-6, 0)], -c/2, c/2)
        tris = transform(tris, lambda p: (p[1], p[2], p[0]))
        add(pid, tris, 'Ham kep hop -> ranh V + lo truc', 'Cot co chua do D - BLOCKED khoa V')
    for pid in ['S2PAD1', 'S2PAD2']:
        a, b, c = size(pid)
        prof = [(-b/2, -a/2), (b/2, -a/2), (b/2, a/2), (-b/2, a/2),
                (-b/2, 1.2), (-b/2+3, 0), (-b/2, -1.2)]
        tris = extrude(prof, [], -c/2, c/2)
        tris = transform(tris, lambda p: (p[1], p[2], p[0]))
        add(pid, tris, 'Pad TPU hop -> ranh V tiep xuc cot co', 'Cot co/luc kep chua bench')
    add('F03', plate_part(size('F03'), [circle(6, 0, 0, 32)]),
        'Dau kep co dac -> lo D12 PROVISIONAL', 'Cot co chua do - BLOCKED khoa lo')
    for pid in ['INDL', 'INDR']:
        add(pid, plate_part(size(pid), [circle(3.4/2, -5, 0), rect(6, 4, 4, 0)]),
            'Co bao dac -> lo truc + cua so nhin pin', 'Co cau pin bao chua bench')
    add('SUPF1', channel_part(size('SUPF1'), 3.0),
        'Bracket chan cot co dac -> channel 3mm', 'Lo mating chua khoa')
    add('SUPF2', plate_part(size('SUPF2'), [circle(3.4/2, -8, 0), circle(3.4/2, 8, 0)]),
        'Brace cot co dac -> 2 lo M3', 'Vi tri lo PROVISIONAL')
    add('BRK1', plate_part(size('BRK1'), [rect(6, 10, 0, 0)]),
        'Guoc phanh dac -> cua so giam lieu mat sau', 'Ma sat phanh ha tai chua bench')
    return out

# --------------------------------------------------------------------- main
def main():
    os.makedirs(os.path.join(HERE, 'coupons'), exist_ok=True)
    os.makedirs(os.path.join(HERE, 'improved_parts'), exist_ok=True)
    cand = read_csv(os.path.join(CAND, 'CAD/part_map.csv'))
    cand_by_id = {r['id']: r for r in cand}
    cls = build_classification()
    write_csv(os.path.join(HERE, 'classification_partial11_288.csv'), cls,
              ['id', 'name', 'group', 'size_mm', 'material', 'route',
               'strict_classification', 'print_tier', 'custom_print_source',
               'mass_g_est', 'provisional', 'action', 'note'])
    route_counts = collections.Counter(r['route'] for r in cls)
    strict_counts = collections.Counter(r['strict_classification'] for r in cls)

    audit = audit_candidate_stl(cand)
    write_csv(os.path.join(HERE, 'audit_stl_partial11_170.csv'), audit,
              ['id', 'stl_file', 'triangles', 'bbox_x_mm', 'bbox_y_mm', 'bbox_z_mm',
               'max_dim_mm', 'over_256', 'solid_box_12tri', 'volume_mm3',
               'boundary_edges', 'nonmanifold_edges', 'sha256'])
    cls_by_id = {r['id']: r for r in cls}
    box_print = [r for r in audit if r['solid_box_12tri']
                 and cls_by_id[r['id']]['strict_classification'] == 'PRINT_3D']
    box_tierb = [r for r in audit if r['solid_box_12tri']
                 and cls_by_id[r['id']]['print_tier'] == 'B_COMPOSITE_LAYOUT_ONLY']

    # coupons
    coupons = build_coupons()
    coupon_rows = []
    for code, (tris, purpose, crit, blocked) in coupons.items():
        path = os.path.join(HERE, 'coupons', f'{code}.stl')
        write_stl(path, tris, code)
        st = mesh_stats(tris)
        coupon_rows.append(dict(code=code, file=f'coupons/{code}.stl', purpose=purpose,
                                pass_criterion=crit, blocked=blocked,
                                bbox_mm='x'.join(str(v) for v in st['bbox']),
                                triangles=st['triangles'], volume_mm3=st['volume_mm3'],
                                boundary_edges=st['boundary_edges'],
                                nonmanifold_edges=st['nonmanifold_edges'],
                                sha256=sha256(path)))
    write_csv(os.path.join(HERE, 'coupon_manifest.csv'), coupon_rows,
              ['code', 'file', 'purpose', 'pass_criterion', 'blocked', 'bbox_mm',
               'triangles', 'volume_mm3', 'boundary_edges', 'nonmanifold_edges', 'sha256'])

    # improved parts
    improved = build_improved(cand_by_id)
    imp_rows = []
    for pid, (tris, change, blocked) in sorted(improved.items()):
        path = os.path.join(HERE, 'improved_parts', f'{pid}_manufacturing.stl')
        write_stl(path, tris, pid)
        st = mesh_stats(tris)
        declared = [float(x) for x in cand_by_id[pid]['size_mm'].split('x')]
        imp_rows.append(dict(id=pid, file=f'improved_parts/{pid}_manufacturing.stl',
                             declared_size_mm=cand_by_id[pid]['size_mm'],
                             bbox_mm='x'.join(str(v) for v in st['bbox']),
                             bbox_match=sorted(st['bbox']) == sorted(declared),
                             triangles=st['triangles'], volume_mm3=st['volume_mm3'],
                             solid_envelope_mm3=round(declared[0]*declared[1]*declared[2], 1),
                             boundary_edges=st['boundary_edges'],
                             nonmanifold_edges=st['nonmanifold_edges'],
                             change=change, blocked=blocked, sha256=sha256(path)))
    write_csv(os.path.join(HERE, 'improved_parts_manifest.csv'), imp_rows,
              ['id', 'file', 'declared_size_mm', 'bbox_mm', 'bbox_match', 'triangles',
               'volume_mm3', 'solid_envelope_mm3', 'boundary_edges',
               'nonmanifold_edges', 'change', 'blocked', 'sha256'])

    # composite split plan (tier B + hybrid long parts)
    split_rows = []
    for r in cls:
        if r['print_tier'] == 'B_COMPOSITE_LAYOUT_ONLY' or r['id'] in ('F01',):
            split_rows.append(dict(
                id=r['id'], name=r['name'], size_mm=r['size_mm'], material=r['material'],
                printed_body='Than PETG theo envelope, them lo/slot/insert sau coupon giao dien',
                self_make_insert='Insert alu/POM/EVA/steel tach rieng, cat/gia cong theo ban ve rieng',
                gate='BLOCKED phat hanh in truoc khi tach vat lieu + coupon CP-BOSS/CP-SEAT/CP-M3A dat',
                note=r['note']))
    write_csv(os.path.join(HERE, 'composite_split_plan.csv'), split_rows,
              ['id', 'name', 'size_mm', 'material', 'printed_body',
               'self_make_insert', 'gate', 'note'])

    # long / self-make bars for candidate
    long_rows = []
    for r in cls:
        dims = [float(x) for x in r['size_mm'].split('x')]
        if max(dims) >= 200 or r['route'] == 'MAKE' and max(dims) >= 150:
            long_rows.append(dict(id=r['id'], name=r['name'], size_mm=r['size_mm'],
                                  max_dim_mm=max(dims), material=r['material'],
                                  route=r['route'],
                                  action=('Tu cat/gia cong, khong in nguyen khoi'
                                          if max(dims) > 256 else
                                          'Trong kho 256 nhung dai/mong: coupon cong venh truoc, '
                                          'du phong tach 2 doan + sleeve'),
                                  note=r['note']))
    long_rows.sort(key=lambda r: -r['max_dim_mm'])
    write_csv(os.path.join(HERE, 'long_parts_self_make_partial11.csv'), long_rows,
              ['id', 'name', 'size_mm', 'max_dim_mm', 'material', 'route', 'action', 'note'])

    # bed layout: reuse partial-10 layout (same 143 ids; M3P48 is BUY, not plated),
    # patch SUPSW footprint 24->20 and masses from candidate.
    layout = read_csv(os.path.join(PRINT, 'print_plate_layout.csv'))
    mass_by_id = {r['id']: float(r['mass_g_est']) for r in cand}
    for r in layout:
        if r['id'] == 'SUPSW':
            r['placed_w_mm'] = '20.0'; r['foot_w_mm'] = '20.0'
            r['plate_note'] += ' Partial-11: SUPSW 24->20mm, giu nguyen vi tri.'
            r['mass_g_est'] = mass_by_id[r['id']]
            r['filament_g_est'] = mass_by_id[r['id']]
    # verify overlap / bounds / counts
    plates = collections.defaultdict(list)
    for r in layout: plates[r['plate']].append(r)
    overlap = 0; oob = 0
    for plate_id, items in plates.items():
        for i in range(len(items)):
            a = items[i]
            ax, ay = float(a['x_mm']), float(a['y_mm'])
            aw, ad = float(a['placed_w_mm']), float(a['placed_d_mm'])
            if ax < 0 or ay < 0 or ax+aw > 256 or ay+ad > 256: oob += 1
            for b in items[i+1:]:
                bx, by = float(b['x_mm']), float(b['y_mm'])
                bw, bd = float(b['placed_w_mm']), float(b['placed_d_mm'])
                if ax < bx+bw and bx < ax+aw and ay < by+bd and by < ay+ad:
                    overlap += 1
    write_csv(os.path.join(HERE, 'bed_layout_256_partial11.csv'), layout,
              list(layout[0].keys()))
    summary = []
    total_fil = 0.0; total_time = 0.0
    for plate_id in sorted(plates, key=int):
        items = plates[plate_id]
        fil = sum(float(r['filament_g_est']) for r in items) * 1.12
        # print-agent time model carried in time_min_est + 12 min/plate overhead
        t_h = sum(float(r['time_min_est']) for r in items)/60 + 0.2
        total_fil += fil; total_time += t_h
        summary.append(dict(plate=plate_id, part_count=len(items),
                            tier_a=sum(1 for r in items if r['print_tier'] == 'A_SURE_OR_MULTI'),
                            tier_b=sum(1 for r in items if r['print_tier'] != 'A_SURE_OR_MULTI'),
                            max_height_mm=max(float(r['height_mm']) for r in items),
                            filament_g_est_with_12pct=round(fil, 1),
                            time_h_est=round(t_h, 2),
                            part_ids=';'.join(r['id'] for r in items)))
    write_csv(os.path.join(HERE, 'plate_summary_partial11.csv'), summary,
              ['plate', 'part_count', 'tier_a', 'tier_b', 'max_height_mm',
               'filament_g_est_with_12pct', 'time_h_est', 'part_ids'])

    # coupon plates: shelf-pack coupon footprints on 248 usable
    coupon_layout = []; plate = 1; x = 4.0; y = 4.0; row_h = 0.0
    for r in sorted(coupon_rows, key=lambda r: -float(r['bbox_mm'].split('x')[0])):
        w, d = [float(v) for v in r['bbox_mm'].split('x')[:2]]
        if x + w > 252:
            x = 4.0; y += row_h + 4; row_h = 0.0
        if y + d > 252:
            plate += 1; x = 4.0; y = 4.0; row_h = 0.0
        coupon_layout.append(dict(code=r['code'], plate=plate, x_mm=x, y_mm=y,
                                  placed_w_mm=w, placed_d_mm=d,
                                  note='Coupon in truoc; dat moi mo in chi tiet giao dien tuong ung'))
        x += w + 4; row_h = max(row_h, d)
    write_csv(os.path.join(HERE, 'coupon_plate_layout.csv'), coupon_layout,
              ['code', 'plate', 'x_mm', 'y_mm', 'placed_w_mm', 'placed_d_mm', 'note'])

    verification = dict(
        label='PARTIAL/DRAFT - SIM_UNCALIBRATED, not READY_TO_PRINT, not self-approved',
        candidate='partial-11 mechanical candidate (M3 GT2 48:20, caster shift)',
        classification_route_counts=dict(route_counts),
        classification_strict_counts=dict(strict_counts),
        candidate_stl_count=len(audit),
        candidate_solid_box_12tri=sum(1 for r in audit if r['solid_box_12tri']),
        solid_box_strict_print=len(box_print),
        solid_box_tier_b_composite=len(box_tierb),
        over_256=[r['id'] for r in audit if r['over_256']],
        coupons=len(coupon_rows),
        coupon_boundary_edges=sum(r['boundary_edges'] for r in coupon_rows),
        coupon_nonmanifold_edges=sum(r['nonmanifold_edges'] for r in coupon_rows),
        improved_parts=len(imp_rows),
        improved_bbox_match=sum(1 for r in imp_rows if r['bbox_match']),
        improved_boundary_edges=sum(r['boundary_edges'] for r in imp_rows),
        improved_nonmanifold_edges=sum(r['nonmanifold_edges'] for r in imp_rows),
        composite_split_rows=len(split_rows),
        bed_layout_parts=len(layout), bed_layout_plates=len(plates),
        bed_layout_overlap=overlap, bed_layout_out_of_bounds=oob,
        bed_layout_unique_ids=len({r['id'] for r in layout}),
        filament_g_est_with_12pct=round(total_fil, 1),
        time_h_est_one_machine=round(total_time, 2),
        coupon_plates=plate,
    )
    with open(os.path.join(HERE, 'verification.json'), 'w') as f:
        json.dump(verification, f, indent=2, ensure_ascii=False)
    print(json.dumps(verification, indent=2, ensure_ascii=False))

if __name__ == '__main__':
    main()
