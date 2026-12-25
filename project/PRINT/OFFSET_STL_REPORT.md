# ThingBot HG-1 — STL offset final (đợt 9, mass-caster)

Nhãn: **PARTIAL/DRAFT — SIM_UNCALIBRATED**. Trên máy Mỹ, chưa Drive, một bản ứng viên trong thư mục này, phạm vi 11 chi tiết offset (F01/SHELL1/A08/C05/C06L/R/WP2/RATCH1/C03L/R/TB1), không ghi đè partial-14. Không READY_TO_PRINT/COMPETE, không tự duyệt. Giao diện kit/xà/trục/board chưa đo đều PROVISIONAL/BLOCKED.

## Kết luận

**PASS-SO hình học/khối lượng trên giấy:** 11/11 chi tiết có STL chế tạo thật (in PETG hoặc MAKE alu/POM tham chiếu gia công), mesh boundary/non-manifold/degenerate **0/0/0**, kiểm lại bằng trimesh **watertight 25/25 file** (11 chi tiết + F01 tách 5 file in + 9 coupon), bbox khớp khai báo, khối lượng ước đạt mục tiêu offset trong ±0,5 g (bảng dưới). **FAIL/BLOCKED còn lại:** chưa in/gia công coupon thật, chưa cân từng mục, độ cứng SHELL1 da 1,0/A08 pocket sâu 1,2/C03 thân PETG chưa chứng minh, tiết diện xà (C05), board/connector (TB1), trục/bore (WP2/RATCH1/C06), baseline F01/WP2 chưa cân — coupon nào FAIL thì khối lượng mục đó không được tính vào mass 2.364,73 g/caster 29,04% của mass-caster-v2.

## Bảng audit (chi tiết: `offset_stl_manifest.csv`)

| ID | Route | Bbox mm | Thể tích cm³ | Mass ước g | Mục tiêu g | Verdict |
|---|---|---:|---:|---:|---:|---|
| F01 | PRINT_PETG tách đôi + insert | 12×300×20 (in 4 nửa 150 + spacer) | 22,37 | 28,41 | 28,3 | PASS-SO |
| SHELL1 | PRINT_PETG da1,0+gân1,5 | 200×1,5×160 | 8,25 | 9,65* | 9,6 | PASS-SO coupon-gated |
| A08 | PRINT_PETG pocket sâu1,2 | 212×2×135 | 27,55 | 28,10* | 28,0 | PASS-SO coupon-gated |
| C05 | MAKE alu cắt | 90×18×44 | 5,19 | 16,90 (+2,9 pin/fastener) | 18,0 | PASS-SO, xà BLOCKED |
| C06L/R | MAKE POM tiện | 16×30×30 | 6,41 | 9,04 | 9,0 | PASS-SO |
| WP2 | PRINT_PETG + insert | 9×45,8×45,8 | 6,95 | 9,63 (+0,8 insert) | 13,0 | PASS-SO, stall BLOCKED |
| RATCH1 | MAKE alu cắt | 6×35,9×36 | 3,40 | 9,19 | 10,0 | PASS-SO, mòn pawl BLOCKED |
| C03L/R | PRINT_PETG + insert alu | 40×10×40 | 5,03 | 6,38 (chưa insert) | 11,0 | PASS-SO mass, cường độ BLOCKED |
| TB1 | PRINT_PETG | 115×2×52 | 6,13 | 7,78 | 9,1 | PASS-SO, board BLOCKED |

\* SHELL1/A08 dùng mật độ hiệu dụng in hiệu chuẩn từ khối lượng gán trước (1,17 / 1,02 g/cm³, infill), không phải PETG đặc 1,27; cân coupon quyết định. Các mục còn lại tính đặc theo vật liệu.

## Sai lệch so với thiết kế mass-caster-v2 (bắt buộc ghi)

1. **SHELL1 da 1,2 mm FAIL khối lượng hình học:** dựng đúng da1,2+gân1,5 cho 10,24 cm³ ≈ 11,99 g ước, vượt mục tiêu 9,6 g — phép tính gán 12,4×(1,2/1,5) bỏ qua thể tích gân. Bản STL này dùng **da 1,0 mm + gân hẹp 3 mm + trim cửa sổ bên**, chỉ hợp lệ nếu CP-SHELL đạt độ cứng/võng; nếu coupon FAIL phải quay da1,2 và chấp nhận +2,4 g (dùng độ nhạy 80% offset).
2. **A08 pocket 0,5 mm FAIL khối lượng hình học:** dựng đúng cho ≈34,04 g ước, vượt 28,0 g — khối lượng gán trước 33,1 g không khớp hình học sàn 212×135 với lỗ khai báo (lỗ tràn biên sàn). Bản STL dùng **pocket sâu 1,2 mm (trường còn 0,8 mm) diện tích 8.188 mm²**, dải tải giữ đặc 2 mm; CP-A08 uốn/xoắn + tải pin/chân cột/TT quyết định.
3. **C03 alu đặc FAIL khối lượng:** bao 40×10×40 alu đặc ≈39 g, không thể 11 g. Bản STL đổi route **thân PETG in (đế pocket 28×16×2,5 + 2 má + hốc ống 15,4 PROVISIONAL) + insert alu đế** chưa gồm trong 6,38 g; cường độ chân cột BLOCKED coupon.
4. **RATCH1 thép FAIL khối lượng:** cùng hình học thép ≈26,7 g; bản STL là **alu** 9,19 g, mòn răng/pawl BLOCKED coupon. Thép chỉ dùng nếu chấp nhận +17,5 g phá mass.
5. **F01 dài 300 > 256:** in tách mỗi má 2 nửa 150 mm, nối lap tại spacer giữa; mối nối là điểm yếu mới, CP-F01 phải thử đúng mối nối. Baseline 40,4 g chưa cân/nhận diện.
6. WP2/C03/TB1 nhẹ hơn mục tiêu 3,4/4,6/1,3 g: biên khối lượng tốt nhưng **không** suy ra đủ bền — stall WP2, chân cột C03, cantilever TB1 đều coupon-gated.

## Coupon từng mục (9 STL, 1 mặt 256, layout `coupon_plate_layout.csv`, kết thúc y=184 mm)

Thứ tự in/gia công đề xuất: **CP-SHELL + CP-A08** (quyết định 2 sai lệch lớn nhất) → **CP-F01** (mối nối + cantilever) → **CP-C03 + CP-TB** → **CP-WP2 + CP-RATCH** → **CP-C06** (tiện POM) → **CP-C05** chỉ sau khi đo tiết diện xà. Gate chi tiết từng mục giữ nguyên `mass-caster-v2/offsets_coupon_gates.csv` (cân ≤ mục tiêu +0,5 g, độ cứng/tải/mòn theo từng dòng); mục nào FAIL thì loại khối lượng mục đó khỏi tổng và tính lại mass/caster, không thêm khối lượng chết.

## PASS / FAIL / BLOCKED

- **PASS-SO:** STL thật 11/11 + coupon 9/9, mesh sạch/watertight, bbox đúng, mass ước đạt mục tiêu trên giấy, F01 tách in được khổ 256, layout coupon 1 mặt không chồng/ngoài bàn.
- **FAIL:** thiết kế gốc SHELL1 da1,2 / A08 pocket0,5 / C03 alu đặc / RATCH1 thép không đạt khối lượng hình học như đã ghi; gói in hoàn chỉnh chưa đạt (chưa slicer/coupon thật/insert bản vẽ).
- **BLOCKED:** cân/độ cứng coupon từng mục, đo xà/board/trục/kit, baseline F01/WP2, cân 4 điểm caster, Luật V4/định nghĩa cân bóng, nguyên mẫu.

**Một việc gỡ chặn:** in CP-SHELL + CP-A08 + CP-F01 trước, cân và thử độ cứng/mối nối; đạt mới phát hành in các chi tiết tương ứng, song song đo xà/board/trục để chốt C05/TB1/WP2.

## File

- `build_offset_stl.py` — script tái lập (`PYTHONPATH=/tmp/mfg_deps python3 build_offset_stl.py`)
- `stl_print/` — 10 STL in (A08, SHELL1, TB1, WP2, C03L/R, F01 4 nửa má + spacer)
- `stl_make_reference/` — 5 STL MAKE tham chiếu (C05, C06L/R, RATCH1, F01 lắp ráp)
- `coupons/` — 9 coupon STL CP-F01/SHELL/A08/C05/C06/WP2/RATCH/C03/TB
- `offset_stl_manifest.csv` · `coupon_manifest.csv` · `coupon_plate_layout.csv` · `verification.json`
