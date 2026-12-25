# ThingBot HG-1 partial-16 — phần B bản in chi tiết

Nhãn: **PARTIAL/DRAFT — COUPON-GATED**. Chưa sẵn sàng in toàn robot, chưa hợp lệ thi,
chưa cân/bench/slicer profile thật. In 4 coupon trước, đạt mới in chi tiết thật.

## Nội dung
- `STL/` — 20 STL nhị phân chi tiết mới/sửa (lỗ/rãnh/gân/khe thật, không hộp đặc):
  gá caster L/R mặt y=35 đế 37×32 rãnh Ø4.4, shim 0.5/1.0/1.5, thanh khung dưới
  đáy y=6 vát 45°, giá kẹp PET comb đáy y=4, khay ThingBot 120×100, máng dây
  U15×15 thẳng 120 + góc R30, tai dây rút, móc C, đế vòng bi 625 băng/con lăn/tang,
  coupon caster/khay/máng/khớp.
- `BANG-CHI-TIET-PARTIAL16.csv` — tên, số lượng, vật liệu, hướng in, support,
  khối lượng ước, bbox, vị trí robot.
- `LAYOUT-MAT-IN-256.csv` + `.svg` — 52 bản in, 3 mặt 256×256, khe 4 mm, 0 chồng lấp.
- `HUONG-DAN-LAP-PHAN-SUA-PARTIAL16.md` — thứ tự coupon → lắp → kiểm sau lắp.
- `verification.json` — kiểm watertight/is_volume/bbox/layout.
- `build_partial16_print.py` — script tái lập toàn bộ.

## Kiểm chứng (25/12/2026)
20/20 STL nhị phân, watertight, is_volume, 0 cạnh non-manifold, bbox lớn nhất 210 mm ≤256.
Khối lượng ước tổng 317,3 g (gồm coupon + shim dự phòng, hệ số fill trong script; chưa cân).

## Tái lập
```bash
python3 -m venv /tmp/p16venv
/tmp/p16venv/bin/pip install trimesh manifold3d shapely
/tmp/p16venv/bin/python build_partial16_print.py
```
