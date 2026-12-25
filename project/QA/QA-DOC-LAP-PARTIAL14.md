# QA độc lập partial-14 — ThingBot HG-1

Nhãn giữ **PARTIAL/DRAFT — SIM_UNCALIBRATED**. QA tự kiểm lại từ file, không tin số báo cáo merge, không tự duyệt. Gói trên máy Mỹ, chưa Drive, toàn xe mẫu số.

## Số QA tự kiểm
- Cây staging **522 file**, ZIP **522 entry**, `testzip=None`, SHA-256 `49064e5276c7080298bb4ad288f1c8225f0b899f46759b2ef87b60368136a0ea`, ZIP khớp đĩa 522/522 hash.
- MANIFEST **521 entry** hash/bytes khớp 521/521, 0 missing/mismatch.
- Model/part-map/BOM/classification **307 chi tiết/307 ID**; STEP toàn xe **307 solid ×2** (gập/mở), 170 STEP chi tiết.
- Spec **423 dòng**: PASS-SO 157, **FAIL 1** (TRAVERSE/Nước), BLOCKED 264, PARTIAL/DRAFT 1.
- Mass tự cộng **2.364,73 g** (coupon-gated, chưa cân; chưa offset 2.414,73 g FAIL 2.400 g), CG **−4,24/138,83/−24,40 mm**, caster ước **29,04% khay0 / 29,17% khay8** (giả định 8×2,7 g tại z−2, kèm bóng 2.386,33 g). **150 chi tiết provisional = 759,0 g (32,1%)** — khối lượng ước còn rủi ro lớn.
- Bao gập AABB có xoay **290,0×454,0×290,82 mm** khớp render; render 12 ảnh 6 mặt + 2 contact sheet đã xem trực tiếp, nhãn partial-14, hình học nhất quán gập/mở.
- STL **204 file** (174 in + 8 MAKE + 5 thanh dài + 17 coupon): parse lại boundary/non-manifold/degenerate **0/0/0** cả 204; 5 STL >256 mm đều ở SELF_MAKE_LONG đúng chỗ; bbox in ≤256 mm.
- Layout print-only **152 vị trí/9 mặt**, 152 ID duy nhất, **0 overlap, 0 ngoài bàn**, khe tối thiểu 4,0 mm, cao tối đa 22 mm; tổng mass layout 815,7 g.
- Chạy lại trên bản sao ngoài staging: control logic **18/18 PASS**, SIM **52/52 PASS**.

## FAIL / điểm phải sửa trước 16:05
1. **19 STL 12 tam giác còn trong `PRINT/STL`** (hộp đặc envelope), trong đó TB1/SUPTB3/SUPTB4 thuộc route PRINT — STL offset chưa final, khay TB1 cửa sổ chưa vào STL. Các hộp còn lại phần lớn MAKE/self-make (ANCH1/BRKARM/C03/C05/F02/FLAP1...) nhưng vẫn nằm trong thư mục STL in, dễ phát hành nhầm — cần tách/ghi nhãn envelope rõ hoặc sinh STL thật.
2. Bản in hoàn chỉnh **FAIL**: insert chưa bản vẽ gia công, lỗ mating provisional, CP-LATCH-01 ma trận giả định, chưa slicer/coupon in thật.
3. TRAVERSE/Nước **FAIL** khóa cứng (spec FAIL duy nhất, ghi đúng).
4. Mass/caster chỉ PASS giấy coupon-gated; chưa đạt offset thì mass FAIL và caster tụt biên mỏng.

## BLOCKED
Luật V4/BTC/bao/xà, đo kit, coupon offset + cân từng mục, cân caster 4 điểm, fixture cột–tời–móc, bench M3 48:20/M4/S5/điện/PS2, nguyên mẫu/trận tập.

## Theo yêu cầu Liêm
Bản in **FAIL**; tương tác thật/luật/công suất thu-thả/chiến thuật/tốc độ **BLOCKED**; trọng lượng/caster **PASS-SO ước/BLOCKED thật**; điều khiển **PASS-SO logic/BLOCKED bench**.

**Một việc gỡ chặn:** in coupon offset + coupon giao diện/leo theo gate, cân từng mục chỉ giữ mục đạt, song song cân 4 điểm + đo kit/xà + bench M3.
