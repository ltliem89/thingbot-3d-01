# Kiểm số độc lập partial-11 — ThingBot HG-1 (staging)

**Nhãn:** `PARTIAL/DRAFT — SIM_UNCALIBRATED`. Kiểm độc lập cho staging, **không tự duyệt**, không phải `DIGITAL_RELEASE` / `READY_TO_PRINT` / `READY_TO_COMPETE`, không khẳng định hợp lệ thi.

**Nguồn đã đọc/tự tính lại (25/12/2026, sprint 5h):**

- Candidate: `mechanical/HG1_R4_RELEASE_CANDIDATE/` — `CAD/part_map.csv`, `CAD/model.json`, `CAD/FULL_R4_STOWED.step`, `CAD/FULL_R4_ACTIVE.step`, `CAD/PARTS/`, `PRINT/BOM.csv`, `PRINT/STL/`, `BANG-THONG-SO-KY-THUAT.csv`, `QA/clearance.csv`, `QA/sweep_pairs.csv`, `QA/dynamic_sweep.csv`.
- Print: `print/classification_288.csv`, `print/print_plate_layout.csv`, `print/plate_summary.csv`, `print/audit_stl_170.csv`, `print/REPORT.md`, `print/verification.json` (báo cáo print ghi rõ phạm vi **partial-10** — xem cổng 9).
- QA/điện: `qa/QA-DOC-LAP-PARTIAL10-CONG-PARTIAL11-16H05.md`, `qa/MA-TRAN-PASS-FAIL-BLOCKED.csv`, `qa/LOI-PHAI-SUA-TRUOC-16H05.csv`, `electrical-control/BAO-CAO-DIEN-DIEU-KHIEN-CHIEN-THUAT.md`, `electrical-control/BANG-KIEM-BENCH-DIEN-DIEU-KHIEN.csv`, `electrical-control/BANG-TAI-MODE-DONG-THOI.csv`, `mechanical/BAO-CAO-CO-KHI-PARTIAL11-UNG-VIEN.md`.

Mọi số dưới đây là số **tự tính lại** từ file nguồn (cộng khối lượng/mô-men từ part_map, AABB từ size/center/rot của model.json, bbox điểm STEP, parse trực tiếp 170 STL candidate, kiểm overlap hình chữ nhật trên layout), không chép kết luận của báo cáo khác. Số chưa đo thật đều là ước/mô hình.

## Kết luận tổng

- **PASS-SO (mô hình/giấy):** đếm chi tiết/STL/STEP/spec, khối lượng/CG/caster ước, bao gập/mở, tốc độ băng M3 trên giấy, bố trí mặt in không overlap/vượt bàn, sweep mô hình 0 giao thoa thật >0,5 mm.
- **FAIL (gói in nguyên trạng):** 122/170 STL là hộp đặc 12 tam giác chưa lỗ/khe/gân; 5 STL vượt 256 mm không in nguyên khối được; classification/layout của print còn là bản partial-10 (còn `M3P36`, chưa có `M3P48`) nên chưa phải gói in partial-11 đã đóng.
- **BLOCKED:** bench M3 có tải/dòng/kẹt, cân thật 4 điểm, coupon/đo kit/slicer/máy thật, rail/dòng/reset ThingBot, Luật V4/BTC. Chưa gỡ các cổng này thì không gọi là bản in hoàn thành hay robot sẵn sàng thi.

## Bảng cổng PASS / FAIL / BLOCKED

| # | Cổng | Phán quyết | Số tự tính / bằng chứng |
|---|---|---|---|
| 1 | Đếm chi tiết, STL, STEP | **PASS-SO** | part_map 288 dòng/288 ID; BOM 288/288, qty đều 1; model.json 288 part, revision `R4-partial-11-candidate-mechanical`, pose `stowed`; STL 170 file/170 ID; STEP chi tiết 170 file/170 ID; tập ID STL = STEP = `custom_print=True` (170), không lệch; BOM `print/custom` 170 + `buy/kit` 118. `provisional=True` còn **117/288**. |
| 2 | Khối lượng + CG ước | **PASS-SO ước / BLOCKED cân thật** | Cộng part_map: **2.375,15 g** (khớp BOM và model.json tới 0,01 g); dư **24,85 g** so 2.400 g khay trống; cộng 8 bóng × 2,7 g = **2.396,75 g**, nếu giới hạn tính cả bóng chỉ dư **3,25 g**. CG tự tính **x −5,10 / y 138,42 / z −24,60 mm**. Chưa cân thật nên chưa PASS thật. |
| 3 | Caster khay 0/8 | **PASS-SO ước / BLOCKED cân 4 điểm** | Wheelbase 157 mm (drive z −70, caster z +87). Khay 0: (−24,60+70)/157 = **28,92%** (tải caster tương đương ≈686,9 g). Khay 8 bóng 2,7 g/bóng, tâm bóng z −2 mm theo QA partial-10: CGz −24,39 mm → **29,05%** (≈696,2 g). Cả hai trong 28–30% và trong vùng sprint 28,8–29,2%. Độ nhạy 0,637 điểm %/mm CG dọc — số ước, chưa cân 4 điểm/lệch trái-phải/caster quay. |
| 4 | Bao gập / bao mở | **PASS-SO mô hình / BLOCKED hợp lệ luật** | AABB tự tính từ model.json (gập): x −145…145, y 0…454, z −159,82…131 → **290,0 × 454,0 × 290,82 mm** (spec làm tròn 290,8; mép sau do `M3P48`). STEP gập cho cùng bbox, 288 solid đóng. STEP mở (active): **290,0 × 714,0 × 425,99 mm**, 288 solid đóng; spec ghi 290,0 × 714,0 × 426,0. Lưu ý lệch tài liệu nhỏ: `QA/clearance.csv` còn ghi bao mở Z **425,6** (số cũ) thay vì 425,99/426,0. Chưa Luật V4/BTC xác nhận trục/trạng thái tính bao. |
| 5 | M3 48:20 — tốc độ băng | **PASS-SO giấy / BLOCKED bench** | Tự tính: puly băng 34T, Ø pitch 34×2/π = 21,645 mm; TT 83 rpm @5 V × 48/20 = 199,2 rpm; v = 83×2,40×π×21,645/60000 = **0,226 m/s giấy** (cũ 36:20 = 0,169 m/s). Đai GT2 L190 giải khoảng cách tâm **60,34 mm**, góc ôm puly nhỏ ≈163°, khớp spec. Đạt mục tiêu giấy ≥0,22 nhưng **bench có tải 8 bóng/pin thấp/dòng/nhiệt/kẹt vẫn BLOCKED** — không PASS thật, mô-men yêu cầu tăng +33,3% so 36:20 cùng lực đai. |
| 6 | Bảng thông số (spec) | **PASS-SO đếm / BLOCKED nội dung** | 381 dòng: **PASS-SO 190, BLOCKED 190, PARTIAL/DRAFT 1, FAIL 0** (2 FAIL M3 của partial-10 đã chuyển BLOCKED bench, không tự PASS). Theo mục: CHI_TIET 288, KHOP_MOI_NOI 40, TOAN_XE 25, TIEP_XUC 16, DIEN_CO 12. Nửa bảng còn BLOCKED nên spec chưa đóng. |
| 7 | STL hình học / sẵn sàng in | **PASS-SO envelope / FAIL in lắp được** | Parse trực tiếp 170 STL candidate: bbox khớp `size_mm` part_map (lệch >0,01 mm: 0 file), cạnh biên/non-manifold: 0 file lỗi. Nhưng **122/170 STL là hộp đặc 12 tam giác** (tự đếm theo số tam giác; trong 143 vị trí layout có **101** hộp đặc) — chưa lỗ/khe/gân chế tạo, nên bố trí mặt in là bố trí envelope, chưa phải file in lắp được. |
| 8 | STL vượt khổ 256 mm | **FAIL in nguyên khối** | Đúng **5 STL >256 mm**: `C01L` 15×380×15, `C01R` 15×380×15, `C02L` 12×380×12, `C02R` 12×380×12, `F01` 12×300×20. Bốn ống cột 380 mm + F01 300 mm phải tự chế/tách nối, không in nguyên khối trên bàn 256×256×256. |
| 9 | Bố trí mặt in (bed layout) | **PASS-SO overlap/đếm / FAIL-BLOCKED gói partial-11** | Layout 143 dòng/143 ID trên **10 mặt in** (14/17/12/17/23/12/27/17/2/2), khớp `plate_summary.csv` từng mặt; kiểm overlap hình chữ nhật độc lập: **0 overlap, 0 vượt bàn 256×256**, chiều cao lớn nhất 34 mm ≤256. Tier A 103 + tier B composite-layout-only 40. Tuy nhiên print/* là bản **partial-10**: classification còn `M3P36`, thiếu `M3P48`; 7 dòng lệch size/mass so candidate (`SUPSW`, `M3BR`, `SUPM3L/R`, `M3BD1/2`, `M3SHBR`), riêng footprint layout `SUPSW` 16×24 không khớp size candidate 20×3×16. Cần chạy lại classification/layout cho partial-11 + coupon/slicer thật trước khi gọi là gói in. |
| 10 | Sweep giao thoa | **PASS-SO mô hình / BLOCKED khe chế tạo** | `sweep_pairs.csv` 994 cặp (gập 508, mở 486): DECLARED_JOINT 741, ENVELOPE_CONTACT 55, DESIGN_CONTACT 17, SEPARATED 181 — không cặp nào phân loại giao thoa thật. `dynamic_sweep.csv` 454 dòng/6 demo: DECLARED_JOINT 245, ENVELOPE_CONTACT 2, DESIGN_CONTACT 18, SEPARATED 189. Kết luận 0 giao thoa thật >0,5 mm phụ thuộc khai báo khớp/envelope; khe dây/vít/caster khi chế tạo vẫn BLOCKED (`clearance.csv`: 10 PASS, 2 BLOCKED wire/hard clearance). |
| 11 | Điện / điều khiển | **BLOCKED, còn FAIL tài liệu** | Báo cáo điện viết trên partial-10 (M3 0,169 FAIL) + phương án A trên giấy; candidate 48:20 chưa bench điện. Bảng kiểm bench **28/28 BLOCKED**; bảng tải mode: 1 `FAIL_BAO_VE` (đảo M3 R2 chưa dwell/giới hạn xung), 4 `BLOCKED_RUI_RO_CAO`. Rail/dòng/sụt áp/reset/pinmap/receiver latency chưa đo; không tự thêm UBEC/tụ/driver ngoài BOM khi chưa BTC. |
| 12 | Luật / cấu hình cứng | **BLOCKED** | Mô hình giữ 4 TT + 5 servo, 1 ThingBot/1 PS2/2×18650 theo hồ sơ; nhưng Luật V4 gốc/phiếu 24 mục/BTC chưa có, 117/288 chi tiết còn provisional, interface chưa đo kit/sân. Không khẳng định hợp lệ thi. |

## Phân loại 288 chi tiết (print, bản partial-10 — chưa cập nhật partial-11)

- `PRINT_3D_CANDIDATE` 143, `BUY_KIT` 59, `SELF_MAKE_STANDARD_STOCK` 35, `SELF_MAKE_CUT_MACHINE` 26, `SELF_MAKE_CABLE` 7, `BUY_OR_FORM_SPRING` 4, `SELF_MAKE_WIRING` 4, `ENVELOPE_ONLY` 3, `BUY_FASTENER_ENVELOPE` 6, `SELF_MAKE_HYBRID_SPLIT` 1 (tổng 288).
- Phân loại nghiêm ngặt: `PRINT_3D` 103, `SELF_MAKE_COMPOSITE_UNRESOLVED` 40, `SELF_MAKE` 62, `BUY_KIT` 53, `ENVELOPE_SEGMENT` 30. `custom_print=True` (170) không đồng nghĩa in FDM thật.

## Việc gỡ chặn (theo thứ tự)

1. Chạy lại classification + bed layout trên candidate partial-11 (thay `M3P36`→`M3P48`, sửa 7 dòng lệch + footprint `SUPSW`, sửa `clearance.csv` bao mở Z 425,6→425,99), bổ sung lỗ/khe/gân cho 101 hộp đặc thuộc diện in.
2. Đo kit thật + coupon giao diện (boss/seat/TT/guide/puly/M3/S3/thin/caster) rồi mới mở in chi tiết thật; 5 chi tiết >256 mm đi đường tự chế/tách nối.
3. Bench quyết định: M3 48:20 có tải 8 bóng/pin thấp (tốc độ/dòng/nhiệt/kẹt), cân 4 điểm khay 0/8, rail/dòng/reset, S3 đúng một bóng, tời/pawl/phanh treo tải, lái PS2 trên sân.
4. Luật V4/BTC: xác nhận bao hình, puly/đai phụ, công tắc/receiver, UBEC/tụ/MG90S/cảm biến, thay pin.

**Giữ nhãn `PARTIAL/DRAFT — SIM_UNCALIBRATED` cho tới khi các cổng BLOCKED/FAIL trên có bằng chứng thật. Báo cáo này không tự duyệt staging.**

## Phụ lục tích hợp staging (agent tích hợp, sau kiểm độc lập)

- `PRINT/CLASSIFICATION_288.csv` trong staging đã cập nhật `M3P36` -> `M3P48`; `PRINT/BED_LAYOUT_256.csv` 143 vị trí/10 mặt đã sửa footprint `SUPSW` 20x16 và khối lượng delta partial-11, kiểm overlap 0, 0 vượt bàn 256.
- `QA/clearance.csv` bao mở Z đã sửa 425,6 -> 426,0.
- Route staging: PRINT_256=103, PRINT_256_CONDITIONAL_COMPOSITE=40, SELF_MAKE=57, SELF_MAKE_LONG=5, BUY_KIT=53, FASTENER=6, REFERENCE_ONLY=24 (tổng 288).
- Các FAIL/BLOCKED còn nguyên: 122/170 STL hộp đặc, tier B composite chưa tách vật liệu, coupon/slicer/đo kit/bench/Luật V4 chưa có. Phụ lục này không đóng cổng nào.
