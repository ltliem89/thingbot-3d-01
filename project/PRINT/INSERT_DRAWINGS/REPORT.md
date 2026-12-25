# Đợt 9 — Bản vẽ gia công insert composite/climb partial-14

Nhãn: **PARTIAL/DRAFT — SIM_UNCALIBRATED**. Trên máy Mỹ, chưa Drive, một bản ứng viên
toàn bộ insert của 62 dòng composite/climb. Không READY_TO_PRINT/COMPETE/hợp lệ thi,
không tự duyệt. Mọi lỗ mating kit/xà chưa đo = **PROVISIONAL/BLOCKED**.

Chạy lại: `PYTHONPATH=/tmp/mfg_deps python3 build_insert_drawings.py`

## Kết quả

- Bao phủ **62/62** dòng composite/climb (40 tier B + 19 climb mới + 3 sửa đổi), thiếu 0.
- **101 dòng insert, 136 cái lắp**: nhôm 48, thép/cáp/vít 49, POM 28 (gồm vòng seat),
  EVA 2, lò xo 9. BOM tổng hợp 64 loại kèm dự phòng PROV.
- **33 DXF** tấm phẳng (mm): tấm caster/M3/cầu neo/thanh kẹp đai PADCL/bracket cùng hình/
  thanh nối cột/doubler boss/EVA/latch — outline + lỗ/rãnh + nhãn PROVISIONAL.
- **81 STL tham chiếu** insert (tấm có lỗ, hub/puly/tang rãnh, chốt, đệm, bao hình lò xo).
  Audit độc lập từ file: boundary/non-manifold/degenerate **0/0/0** cả 81;
  DXF 33/33 kiểm cấu trúc cơ bản đạt. Hash/bytes từng file trong `audit_insert.csv`.
- Bảng kích thước/dung sai/vật liệu/số lượng/coupon gate từng insert trong
  `INSERT_REGISTER.csv`; bản vẽ dạng văn bản theo nhóm trong `BAN-VE-GIA-CONG-INSERT.md`;
  cổng coupon gom theo gate trong `COUPON_GATE_INSERT.csv`.

## PASS / FAIL / BLOCKED

- **PASS-SO:** sổ insert đủ 62/62 parent, 101 dòng có kích thước/dung sai/vật liệu/
  số lượng/gate; DXF/STL tham chiếu mesh sạch; lỗ mating ghi PROVISIONAL rõ từng dòng.
- **FAIL:** chưa đạt gói gia công chốt — bore trục TT/S5, seat bi, đế caster, ống cột,
  tiết diện xà chưa đo; lực/k lò xo, profile cam, lực Bowden/latch chưa bench;
  vật liệu/khối lượng chờ BTC-15; chưa slicer/coupon in thật.
- **BLOCKED:** đo kit + xà Đất, coupon giao diện + 7 coupon leo, fixture cột–tời–móc
  FX-CLIMB-01, cân 4 điểm, Luật V4/BTC.

**Một việc gỡ chặn:** đo kit/xà thật, in coupon theo thứ tự trong bản vẽ, dựng fixture
leo; giao diện nào đạt mới chốt lỗ mating và phát hành gia công insert giao diện đó.

## File

- `BAN-VE-GIA-CONG-INSERT.md` — bản vẽ văn bản theo nhóm + lớp dung sai + thứ tự cổng
- `INSERT_REGISTER.csv` — 101 dòng insert chi tiết
- `INSERT_BOM_TONG_HOP.csv` — 64 loại, số lượng lắp + dự phòng PROV
- `COUPON_GATE_INSERT.csv` — gate gom nhóm
- `dxf/` 33 DXF · `stl_insert_ref/` 81 STL (lò xo là bao hình)
- `audit_insert.csv`, `verification.json`, `build_insert_drawings.py`
