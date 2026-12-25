"""Render 6 mat gap/mo (stowed/active) cho ThingBot HG-1 R4-partial-15 insert-offset candidate.

Dan xuat tu render_partial10.py (release partial-10, khong sua release):
chi doi nguon model sang candidate partial-11, make_step cua candidate,
tieu de va thu muc ra staging-partial11. Raster truc giao tu dung
(painter theo do sau), khong phai anh chup trinh duyet / bang chung vat ly.
Nhan: PARTIAL/DRAFT SIM_UNCALIBRATED -- khong READY.
"""
import json, os, sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFont

OUT = Path(__file__).resolve().parent
# parents: demo_evidence -> VIEW -> HG1_R4_RELEASE -> staging-partial11 -> sprint-5h-25-12-2026
SPRINT = OUT.parents[5]
MODEL = OUT.parents[2] / 'CAD/model.json'
MAKE_STEP_DIR = SPRINT / 'mechanical/work-r4-partial11'
sys.path.insert(0, str(MAKE_STEP_DIR))
from make_step import part_vertices_faces  # noqa: E402

model = json.load(open(MODEL))
assert model['revision'] == 'R4-partial-15-insert-offset-candidate', model['revision']
parts = [p for p in model['parts'] if p['group'] != 'envelope']
GEO = {p['id']: part_vertices_faces(p, 'stowed') for p in parts}
GEO_A = {p['id']: part_vertices_faces(p, 'active') for p in parts}

# view: (screen_right_vec, screen_up_vec, camera_dir_from_origin); depth = dot(pt, cam), larger = nearer
VIEWS = {
 'front': ((-1, 0, 0), (0, 1, 0), (0, 0, 1), 'FRONT camera +Z (robot front), screen right = -X'),
 'back': ((1, 0, 0), (0, 1, 0), (0, 0, -1), 'BACK camera -Z, screen right = +X'),
 'left': ((0, 0, -1), (0, 1, 0), (1, 0, 0), 'LEFT camera +X (robot left), screen right = -Z (rear)'),
 'right': ((0, 0, 1), (0, 1, 0), (-1, 0, 0), 'RIGHT camera -X (robot right), screen right = +Z (front)'),
 'top': ((-1, 0, 0), (0, 0, 1), (0, 1, 0), 'TOP camera +Y, screen up = +Z (front)'),
 'bottom': ((1, 0, 0), (0, 0, 1), (0, -1, 0), 'BOTTOM camera -Y, screen up = +Z (front)'),
}
try:
    F = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 26)
    Fs = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', 20)
except Exception:
    F = Fs = ImageFont.load_default()


def render(geo, view, path, title, sub):
    W, H = 1100, 900
    img = Image.new('RGB', (W, H), (232, 240, 243))
    dr = ImageDraw.Draw(img)
    r = np.array(VIEWS[view][0], float); u = np.array(VIEWS[view][1], float); cam = np.array(VIEWS[view][2], float)
    polys = []; allpts = []
    for p in parts:
        v, faces = geo[p['id']]; allpts.append(v)
        base = tuple(int(p['color'][i:i + 2], 16) for i in (1, 3, 5))
        for f in faces:
            pts = v[f]; nrm = np.cross(pts[1] - pts[0], pts[2] - pts[0]); ln = np.linalg.norm(nrm)
            shade = 0.72 + 0.28 * abs(float(np.dot(nrm / ln, cam))) if ln > 0 else 0.8
            col = tuple(min(255, int(c * shade)) for c in base)
            polys.append((float(np.mean(pts @ cam)), [(float(pt @ r), float(pt @ u)) for pt in pts], col))
    A = np.vstack(allpts); lo, hi = A.min(0), A.max(0); size = hi - lo
    xs = [x for _, poly, _ in polys for x, y in poly]; ys = [y for _, poly, _ in polys for x, y in poly]
    sc = min((W - 120) / (max(xs) - min(xs)), (H - 190) / (max(ys) - min(ys)))
    ox = 60 - min(xs) * sc; oy = H - 90 + min(ys) * sc
    def T(pt): return (ox + pt[0] * sc, oy - pt[1] * sc)
    for _, poly, col in sorted(polys, key=lambda z: z[0]):
        dr.polygon([T(pt) for pt in poly], fill=col, outline=(55, 60, 65))
    if view in ('front', 'back', 'left', 'right'):
        y0 = oy - 0 * sc
        dr.line([(40, y0), (W - 40, y0)], fill=(120, 120, 120), width=2)
        dr.text((W - 150, y0 + 6), 'floor Y=0', fill=(90, 90, 90), font=Fs)
    dr.rectangle([0, 0, W, 86], fill=(255, 255, 255))
    dr.text((24, 12), title, fill=(10, 10, 10), font=F)
    dr.text((24, 48), sub, fill=(70, 70, 70), font=Fs)
    dr.text((24, H - 42),
            f"bbox XxYxZ={size[0]:.1f}x{size[1]:.1f}x{size[2]:.1f}mm | X left Y up Z fwd | PARTIAL/DRAFT SIM_UNCALIBRATED",
            fill=(70, 70, 70), font=Fs)
    img.save(path)
    return size, lo, hi


if __name__ == '__main__':
    print('model', MODEL)
    print('revision', model['revision'], '| parts total', len(model['parts']),
          '| rendered (envelope excluded)', len(parts))
    for pose, geo in [('stowed', GEO), ('active', GEO_A)]:
        for view in VIEWS:
            fn = f"{pose}_{view}.png"
            size, lo, hi = render(
                geo, view, OUT / fn,
                f"HG-1 R4-partial-15 insert-offset candidate — {pose.upper()} {view.upper()}",
                VIEWS[view][3] + ' | envelope boxes CENV excluded')
            print(fn, f"bbox={size[0]:.1f}x{size[1]:.1f}x{size[2]:.1f}mm",
                  f"lo={np.round(lo, 1).tolist()} hi={np.round(hi, 1).tolist()}")
    for pose in ('stowed', 'active'):
        imgs = [Image.open(OUT / f"{pose}_{v}.png") for v in VIEWS]
        w, h = imgs[0].size
        sheet = Image.new('RGB', (w * 3 // 2, h), (255, 255, 255))
        for i, im in enumerate(imgs):
            sheet.paste(im.resize((w // 2, h // 2)), ((i % 3) * (w // 2), (i // 3) * (h // 2)))
        sheet.save(OUT / f"contact_{pose}.png")
        print('contact', pose, sheet.size)
