# QA độc lập đợt 7 — mass-caster-v2 + composite-climb-stl

Nhãn giữ **PARTIAL/DRAFT — SIM_UNCALIBRATED**. QA tự tính lại từ model/STL/CSV gốc bằng `qa_wave7.py`, không tin báo cáo agent. Chưa Drive.

## Kết luận

**PASS-SO trên giấy, chưa đạt merge hoàn chỉnh/phát hành in.** Số offset/caster/sweep và STL/layout/coupon khớp độc lập; còn FAIL/BLOCKED vật lý và vài số stale phải sửa khi merge.

## Tự kiểm mass/caster/sweep

- 307 chi tiết/307 ID cả trước/sau. Mass **2.414,73 → 2.364,73 g** (−50,0 g đúng tổng 21 dòng delta, khớp model từng dòng, 21 chi tiết thay đổi đều có trong delta).
- CG **−4,606/140,351/−25,817 → −4,245/138,832/−24,405 mm**.
- Caster (trục lái z−70, caster z+87, wheelbase 157): khay0 **28,142% → 29,041%**; khay8 giả định 8×2,7 g tại z−2: **28,277% → 29,171%**. Khớp tuyên bố 29,04/29,17.
- Kèm bóng sau offset **2.386,33 g**, dư 13,67 g tới 2.400 g — chỉ khi offset đạt thật và định nghĩa cân bóng đúng giả định.
- Sweep vi phân: 58 dòng chồng AABB >0,5 mm = 44 PREEXISTING + 14 DECLARED_JOINT, **0 REVIEW mới** trong phạm vi sweep đã chạy. Đây là AABB vi phân quanh chi tiết thay đổi, không phải sweep toàn xe/dynamic/paddle/dây.
- 11 coupon gate offset (F01, SHELL1, A08, C05, C06L/R, WP2, RATCH1, C03L/R, TB1) có mặt.

## Tự kiểm STL/layout/coupon

- Split 62 dòng: tier B 40 + climb mới 19 + climb sửa 3; route PRINT+insert 49, POM tiện 4, thép cắt 4, cáp mua-cắt 5. Cả 62/62 provisional=True, gate BLOCKED coupon/đo kit-xà.
- STL in **49**, MAKE tham chiếu **8**, coupon leo **7**: QA parse lại 64 file, **degenerate/boundary/non-manifold = 0/0/0**, không file nào bbox >256 mm, không hộp 12 tam giác. Bbox err lớn nhất theo audit 0,36 mm.
- Multi-component: PINL/PINR make-ref 2 component, CP-PIN-01 2, CP-CABLE-01 3, CP-MAST-01 2 — mẫu thử/tham chiếu tách nhau, slicer/gia công phải hiểu là nhiều khối; không phải lỗi manifold.
- Layout print-only **152 vị trí/9 mặt** (103 cũ + 38 tier B + 11 climb), 0 trùng ID, 0 overlap, 0 ngoài bàn 256, khe trục tối thiểu **4,0 mm**, chiều cao tối đa 22 mm. Coupon leo 7/7 trên 1 mặt, 0 overlap/ngoài bàn, khe 4,0 mm.

## FAIL sửa trước merge/16:05

1. **Layout còn mass stale so với mass-caster-v2:** SHELL1 12,4 (mới 9,6), A08 33,1 (28,0), TB1 10,1 (9,1), SUPM3L/R 5,0 (4,7) — ước filament ~924 g/giờ in phải tính lại sau merge offset, không dùng số cũ như số chốt.
2. **Offset là mục tiêu coupon-gated, chưa cân/coupon:** mass 2.364,73 g và caster 29,04/29,17% là PASS giấy; chưa đạt offset thì mass vẫn 2.414,73 g FAIL và caster 28,14% biên mỏng. Merge phải ghi conditional, không ghi như đã có.
3. **Chưa bản vẽ gia công insert** alu/POM/thép/EVA/lò xo; lỗ mating kit/xà provisional; CP-LATCH-01 là ma trận giả định, không phải tiết diện xà thật.
4. Sweep chưa gồm dynamic paddle/board-connector/dây và toàn xe sau merge; caster chưa cân 4 điểm, khay8 phụ thuộc giả định bóng 2,7 g/z−2 và định nghĩa cân BTC.

## BLOCKED

Coupon offset + cân từng mục, cân caster 4 điểm khay0/khay8, đo kit/xà Đất, fixture cột–tời–móc, slicer/profile/coupon in thật, Luật V4/BTC định nghĩa cân bóng/bao.

## Một việc gỡ chặn

In coupon offset + coupon giao diện/leo theo gate, cân từng mục chỉ giữ mục đạt, song song cân 4 điểm và đo kit/xà; đạt mới chốt mass/caster/lỗ mating và phát hành in.

File: `qa_wave7.py`, `qa_wave7_numbers.json`, `MA-TRAN-QA-WAVE7.csv` cùng thư mục.
