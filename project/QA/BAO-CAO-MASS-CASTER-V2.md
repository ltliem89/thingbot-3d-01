# ThingBot HG-1 — Mass/Caster v2 (đợt 7, partial-13)

Nhãn: **PARTIAL/DRAFT — SIM_UNCALIBRATED**. Offset là mục tiêu có coupon gate, chưa cân thật; caster chưa cân 4 điểm. Không ghi đè partial-13, chưa Drive, một bản ứng viên patch trong thư mục này, toàn xe mẫu số 307 chi tiết.

## Kết luận

**PASS-SO (trên giấy, coupon-gated):** mass **2.414,73 → 2.364,73 g** (mục tiêu ≤2.380 g, dư 15,27 g; kèm 8 bóng 2,7 g = 2.386,33 g, dư 13,67 g tới 2.400 g), CG **−4,61/140,35/−25,82 → −4,25/138,83/−24,41 mm**, caster ước khay0 **28,14% → 29,04%**, khay8 **28,28% → 29,17%** (cả hai trong 28,8–29,2%). Không khối lượng chết, không chạm đường bóng, đường tải giữ dải đặc.

**FAIL/BLOCKED còn lại:** chưa coupon/cân từng offset, chưa cân 4 điểm caster, C05 chờ đo tiết diện xà, WP2/F01 chờ cân/nhận diện chi tiết thật, board/connector/paddle clearance BLOCKED, Luật V4/bao hình chưa chốt. Chưa READY_TO_PRINT/COMPETE.

## Số trước/sau

| Chỉ số | Partial-13 | Mass-caster-v2 | Mục tiêu |
|---|---:|---:|---|
| Mass khay0 ước | 2.414,73 g FAIL | **2.364,73 g** | ≤2.380 g PASS-SO |
| Mass +8 bóng (2,7 g/bóng) | 2.436,33 g FAIL | **2.386,33 g** | ≤2.400 g PASS-SO |
| CG ước mm | −4,61/140,35/−25,82 | **−4,25/138,83/−24,41** | — |
| Caster khay0 | 28,14% | **29,04%** | 28,8–29,2% PASS-SO |
| Caster khay8 (bóng z=−2) | 28,28% | **29,17%** | 28,8–29,2% PASS-SO |
| Bao AABB gập | 290×454×290,82 | **290×454×290,82** | không đổi PASS-SO |
| Sweep chồng lấn mới >0,5 mm | — | **0 NEW_REVIEW** | 0 PASS-SO |

Caster = (CGz+70)/157, trục lái z=−70, caster z=+87. Độ nhạy: offset chỉ đạt 80% → mass 2.374,73 g, caster 28,90/29,03% vẫn đạt; bỏ tier1b (RATCH1/C03) → 2.374,73 g, caster 28,80/28,94% sát biên dưới. Vì vậy tier1b là dự phòng biên, không phải trang trí.

## Offset thật từng chi tiết (chi tiết + coupon gate: `offsets_coupon_gates.csv`)

| ID | Trước → sau | Thiết kế |
|---|---:|---|
| F01 | 40,4 → 28,3 g | Twin PETG cheeks 3 mm, khe 6 mm, cửa sổ giữ, spacer/insert tại chân/giữa/S4/pivot; bỏ ống alu. Tính: má net 3.120 mm²×3×1,27 = 11,9 g/má, cặp 23,8 + 4,5 spacer = 28,3 g |
| SHELL1 | 12,4 → 9,6 g | Da 1,5→1,2 mm, vành chu vi/rãnh paddle giữ gân 1,5 mm, cửa sổ không đổi. Mục tiêu cũ 8,0 g bị loại: cần da 1,0 mm hoặc +2.310 mm² cửa sổ ăn gân |
| A08 | 33,1 → 28,0 g | Pocket mặt dưới 2→1,5 mm vùng không tải 10.000 mm²; dải 2 mm dưới pin/chân cột/TT/tấm hông/trụ khay giữ nguyên, mặt trên phẳng, làn bóng trước không chạm |
| C05 | 22 → 18 g | Hai má alu cửa sổ 44×18×3 + dải crown alu 70×16×2 tại điểm chạm xà, giữa hở, chốt/latch giữ. Hình học 16,1 g + dự phòng 1,9 g |
| C06L/R | 14 → 9 g mỗi | POM rỗng: vành thành 3 mm ID Ø24, hub Ø12 lỗ Ø5, web 2,5 mm, hốc mặt trong, tread đủ 16 mm không lỗ xuyên. Tính ≈8,7 g |
| WP2 | 18 → 13 g | PETG in: vành răng ID Ø38, hub Ø16, web pocket 3 mm/6 nan ≈12,3 g; hoặc alu thương mại khoan 6×Ø10 web −5,1 g. Cân chi tiết hiện tại trước |
| RATCH1 (tier1b) | 14 → 10 g | 6×Ø7 qua web 3 mm, răng vành/hub/dải pawl đặc |
| C03L/R (tier1b) | 14 → 11 g mỗi | Pocket mặt dưới 28×16×2,5, dải bu-lông/chân cột đặc |
| TB1 | 10,1 → 9,1 g | Khay ThingBot v2 cantilever 115×2×52 cửa sổ + 2 gân dọc, trụ+góc sau, không trụ trước trong làn bóng; sửa lệch khay/board của partial-13 |

Tổng giảm 50,0 g. Mọi offset `provisional=True` trong model patch; coupon nào FAIL thì khối lượng mục tiêu của mục đó không được tính.

## Dịch cụm điện (không khối lượng chết)

- TB2 board **+3 mm z** (center z 14→17); TB1 khay v2 center z=11, size 115×2×52 (z −15..37, đỡ board z −0,5..34,5); SUPTB1/2 trụ sau z=−9; SUPTB3/4 thành gusset gốc khay z=−1, size 6×14×18.
- SW1/SUPSW **+12 mm z** (switch center z 48→60, bracket 52..68), vẫn x=−88,5 ngoài paddle x±75.
- RX1/SUPRX/SUPRX2 **+2 mm z** (receiver center z 108→110, shelf z 91..129 trong bao trước 131).
- CELL1/2 + khay pin **không dịch**: thử +1 mm tạo chồng lấn mới BAT1W2/A09LT và BAT2W2/A09RT trong sweep vi phân nên đã loại; pin đã ở z=95 phía trước.

## Sweep/envelope

AABB xoay xấp xỉ, chi tiết thay đổi/dịch so với toàn bộ 307 chi tiết, ngưỡng chồng >0,5 mm, so vi phân với model gốc: **0 NEW_REVIEW**, 14 DECLARED_JOINT (trụ–sàn/khay, switch–bracket, gusset–rib), 44 PREEXISTING_AABB (khớp/envelope cũ của partial-13, không phải lỗi mới của patch này; vẫn phải rà CAD thật trước in). Bao gập AABB **290,0×454,0×290,82 mm**, min (−145,0,−159,82), max (145,454,131) — không phình bao. Sweep AABB không thay CAD/STEP/lắp thật; paddle/connector/dây vẫn BLOCKED bench.

## PASS / FAIL / BLOCKED

- **PASS-SO:** mass ≤2.380 g và kèm bóng ≤2.400 g trên giấy; caster khay0/khay8 trong 28,8–29,2%; bao không đổi; 0 chồng lấn AABB mới; độ nhạy 80% offset vẫn đạt mass/caster.
- **FAIL:** chưa có bằng chứng thật nào cho offset/caster (mục tiêu giấy); SHELL1 8,0 g và F01 cửa sổ trên ống alu là không thực tế như đã ghi — đã thay bằng da 1,2 mm và twin-cheek.
- **BLOCKED:** coupon cân/độ cứng từng offset (CP-F01/SHELL/A08/C05/C06/WP2/RATCH/C03/TB), đo tiết diện xà cho C05, cân/nhận diện F01+WP2 thật, board/connector/paddle/dây clearance, cân 4 điểm khay0/khay8 + lệch trái-phải, Luật V4/định nghĩa cân bóng.

**Một việc gỡ chặn:** in/gia công coupon offset theo `offsets_coupon_gates.csv`, cân từng mục và chỉ giữ mục đạt; song song cân 4 điểm caster khay0/khay8. Mục nào FAIL thì dùng độ nhạy 80%/tier1b đã tính, không thêm khối lượng chết.

## File

- `model_mass_caster_v2.json` — model patch 307 chi tiết
- `delta_mass_caster_v2.csv` — delta từng chi tiết thay đổi/dịch
- `offsets_coupon_gates.csv` — thiết kế, phép tính khối lượng, coupon gate, rủi ro
- `sweep.csv` — sweep AABB vi phân
- `verification.json` — số trước/sau, độ nhạy, envelope
- `build_mass_caster_v2.py` — script tái lập toàn bộ

## Kiểm chéo độc lập

Hai agent độc lập kiểm offset và dịch cụm: (1) offset — A08 pocket + C06 POM rỗng sound; F01/SHELL1 mục tiêu cũ không thực tế, đã thay twin-cheek/da 1,2 mm; C05/WP2 conditional đo/cân. (2) dịch cụm — cụm pin bị kẹt bởi thanh ngang trước (khe 0,5 mm) nên không dịch, khớp thiết kế này; TB là đòn bẩy chính nhưng trụ trước rời sàn và paddle sweep là caveat — thiết kế này dùng khay cantilever + tier1b phía sau để chỉ dịch board +3 mm thay vì TB +15 mm, giảm rủi ro paddle; dynamic paddle sweep + chiều cao connector so trục BSLO vẫn BLOCKED phải chạy lại trước chốt.
