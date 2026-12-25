# Kiểm định độc lập + cải tiến HG1 R4-partial-7-audit

Ngày: 24/12/2026 tối. Phạm vi: so partial-6, Mecanum/R4-partial-3 và HG-1 cũ; dòng bóng, di chuyển, chạm sàn/kẹt, thành phần, truyền động, khe hở, bao hình, CG/tải bánh, điện, khung khoét lỗ 1,5/2/3 mm.

**Kết luận:** dòng bóng partial-6 **không thông** do sàn chắn, thiếu tấm lưng, tấm đỉnh đặc xuyên cánh, H03 đặc/sim teleport. Partial-7 đã sửa các lỗi hình học đó và quét tĩnh/động 0 giao thoa thật, test 39/39. Nhãn vẫn **PARTIAL/DRAFT — chưa DIGITAL_RELEASE, không READY_TO_PRINT, không READY_TO_COMPETE** vì khối lượng 2,628 kg vượt mục tiêu 2,4 kg, cơ cấu S2/S3/S5 và khóa tời chưa thiết kế thật, physics solver chưa hiệu chỉnh, rail ThingBot/caster/BTC/sân chưa đo.

| ID | Hạng mục | Trước | Hiện tại | Bằng chứng/số đo | Đạt/chưa | Sửa gì | Blocker còn lại |
|---|---|---|---|---|---|---|---|
| AUD-01 | Kết luận dòng bóng | Partial-6: KHÔNG thông (4 lỗi chặn thật) | Partial-7: thông hình học miệng→khay→máng trong model/sim | Miệng160; làn sàn mở z>5; pocket28/30,82; H03 mở54; funnel+2 cổng; test AUD-02/05/06 | ĐẠT SỐ / CHƯA ĐO THẬT | Mở sàn, tấm lưng, ngón gạt, flap, phễu, cổng miệng | Bench 100 bóng ≥95, kẹt/hỏng/eject |
| AUD-02 | Miệng hút | 160mm, caster ngoài làn, PET lip2,5mm | Giữ160; PET comb top1,525mm, mép vát yêu cầu | Caster x102,5..127,5; cánh x±75; comb x±82 | KHÁ SỐ | Hạ comb, ghi mép vát | PET flex/bóng leo lip chưa đo |
| AUD-03 | Roller Ø60 | Dài166 chồng má3mm/bên; GR1 không nối trục | Dài156 hở má2mm/bên; trục dưới→20:20 jack→20:28 đảo chiều | Gap comb36,15; nén foam3,85; surface~0,335m/s tại băng0,169 | ĐẠT SỐ / CHƯA BENCH | Rút roller, hoàn thiện truyền động | Gap36/36,5/37/38 và dòng/kẹt |
| AUD-04 | Sàn A08 | 180x4x240 y14..18 z-130..110 chắn làn | Deck sau212x2x135 z-130..5, làn trước mở, 3 gân3mm | Bóng y2,5..42,5 không còn sàn z>5 | ĐẠT SỐ | Cắt bỏ phần sàn trước, khoét cửa sổ, thêm gân | Độ võng deck/infill chưa đo |
| AUD-05 | Băng/cánh | Không tấm lưng; pocket20; bóng rơi giữa 2 băng | Tấm lưng1,5 cửa sổ, mặt trước offset8; tâm bóng28, đầu cánh30,82 | Giữ pocket2,82mm trên giấy; cánh1,5 có rãnh ngón gạt | KHÁ SỐ | Thêm BCK1, rãnh cánh x±30 | EVA/retainer và rung thật chưa thử |
| AUD-06 | Đỉnh băng | TOP1/TRN1 đặc xuyên vòng cánh | Bỏ tấm đặc; 2 ngón gạt1,5 x±30 qua rãnh cánh | Quét động demo2 0 giao thoa thật | ĐẠT SỐ / CHƯA BENCH | Thay transition bằng stripper fingers | Strip 100 bóng, bóng kẹt đỉnh |
| AUD-07 | Khay | 180x140 giữ8; sim lún đáy dốc~6,5mm | Giữ8; slot y228 hàng sau/219 hàng trước; flap1,5 che slot đáy | Slot x±66/±22 z-28/24, hở vách≥2 | KHÁ SỐ | Sửa slot sim, thêm flap một chiều | Flap mỏi/kẹt cánh, giữ8 khi lái |
| AUD-08 | Khay→máng | H03 đặc; không phễu; sim teleport | H03 mở x±27 y190..230; phễu1,5; cổng miệng s12 + cổng s132 | Sim funnel→chute AUD-06 PASS; đúng1 bóng theo trạng thái | ĐẠT SỐ / CHƯA BENCH | Khoét H03, phễu, cổng miệng, bỏ teleport | Gate ≥95/100 đúng1, hinge/link S3 |
| AUD-09 | Lái/sàn | Ø65 + caster Ø25 tiếp sàn; arch hở2mm; khung đáy y3 | Giữ tiếp sàn y0; arch1,5 cửa sổ hở2,25mm; gusset caster3mm | Quét sàn min y0; trục dọc175; miệng hở | KHÁ SỐ | Gusset caster, arch khoét giữ gân | Arch hở<5, gầm thấp, caster kẹt bậc/bóng |
| AUD-10 | Tốc độ lái | TT1:120 83rpm/5V; mục tiêu cũ0,35-0,40 chưa chứng minh | Sim cap tiến0,28/lùi0,18; không giả định8,4V | Không tải5V0,282m/s; tải dự0,20-0,24 nếu cổng~5V | CHƯA ĐẠT NGHIỆM THU | Chốt thiết kế TT≤6V | Điện áp/dòng cổng motor + rpm tải |
| AUD-11 | M3 băng | 36:20 băng0,169m/s; torque~0,50kg.cm | Giữ36:20; roller nối trục; lực tâm cánh~2,2N | 149rpm/5V; torque0,47kg.cm; test TR-04 PASS | KHÁ SỐ | Hoàn thiện roller drive | Jam/current/heat; mục tiêu0,20 cần2,13x |
| AUD-12 | M4 tời | 16:96 drumØ20 reeving2:1 | Giữ; bearing plate3mm, shaftØ5, pawl/pin khóa cơ | Nâng~7,2mm/s không tải; sim đã sửa20→7,2; torque motor sàng lọc0,38-0,76kg.cm | KHÁ SỐ / CHƯA TẢI | Thêm plate/shaft rõ đường lực | Stage transfer, khóa mất điện, cable WLL |
| AUD-13 | Servo S1-S5 | 3 MG996R+2 SG90; MG996R120° | S1 25:20 servo111,7; S4 20:30 servo97,5; S5 60; S2/S3 SG90 | 5/5 servo; MG90S loại trừ chờ BTC | ĐẠT SỐ / CHƯA ĐIỆN | Bracket S1, cổng miệng liên động S3 | Rail5V dòng, stall, jitter/reset |
| AUD-14 | Điện ThingBot | ESP32-C3 input5-9V; servo5V S1-S5; rail BLOCKED | ThingBlock0.6+ M1-M4/S1-S5; pin chia2 bên hông thấp trước | 2x18650; không UBEC/driver theo snapshot | BLOCKED | Khay pin2mm hai bên, RX shelf/bracket, switch bracket | Rail/motor voltage-current, BTC UBEC/cap/sensor |
| AUD-15 | Khung hông | Hộp đặc16x64x226 mass placeholder45g | Web3mm cửa sổ + rail3mm-wall + gusset caster3mm; băng đặc TT z-95..-45 | 52 phần thickness3; cửa sổ thật trong STL/STEP/viewer | ĐẠT SỐ / CHƯA FEA | Khoét vùng thấp tải, giữ gân/rail/băng TT | Coupon TT/caster, cong vênh in lớn |
| AUD-16 | Sàn/xà | Sàn đặc, xà chưa rõ đường lực | Deck2mm cửa sổ+gân3; xà trước/sau3mm cửa sổ+rail; miệng x±80 mở | Không khoét chân cột/caster/TT | KHÁ SỐ | Khoét xà ngoài vùng bắt, thêm rail | Độ cứng xoắn/võng chưa đo |
| AUD-17 | Má băng/hopper | Má/hopper đặc, nhiều chi tiết nổi | Má1,5 cửa sổ+boss ổ; hopper2mm cửa sổ/slot thật; post/arm đỡ | Bearing boss Ø24; slot sau x±78; opening54 | KHÁ SỐ | Thêm boss/post/arm, slot thật | Má1,5 rung/mỏi, flap, dung sai ổ |
| AUD-18 | Máng/cờ/cột/vỏ | Máng đặc; cột/cờ thiếu đỡ; vỏ xuyên cánh | Máng đáy1,5/vách2 cửa sổ; cột cờ3mm-wall+foot/brace; vỏ1,5 slot cánh | Không khoét S4/pivot/foot/tời/cột | KHÁ SỐ | Khoét vùng nhẹ, giữ đường lực, slot vỏ | S1/S4 torque thật, cột jam/pullout |
| AUD-19 | Bề dày | Chưa ghi thickness; hộp đặc | Cuốn bóng1,5; cứng2; khung/dầm3; PET comb0,65 | 23 phần1,5;17 phần2;52 phần3;1 PET0,65 | ĐẠT SỐ | Gán thickness từng phần, test AUD-01 | In thật layer/adhesion/strength |
| AUD-20 | Bao hình gập | 290x454x290,5 | 290x454x290,5 | X±145 Y0..454 Z-159,5..131 | ĐẠT SỐ | Giữ bao, M3 là điểm sau nhất | Luật gập500 vs850, dây/ốc ngoài bao |
| AUD-21 | Khối lượng | Báo2,33kg; parts2,206kg, thiếu WIRE trong CG | 2,628kg gồm FAST/WIRE, đai, cột nhôm thành1,0 | Mục tiêu2,2-2,4kg: vượt228g | CHƯA ĐẠT MỤC TIÊU | Mass hình học cửa sổ + đỡ thật + FAST/WIRE | Cân thật; giảm≥98g không yếu đường lực |
| AUD-22 | CG/tải bánh | CG -6,8/147,6/-30,9; caster~23% | CG -6,2/134,2/-32,2; caster21,6% drive78,4% | Mỗi caster~0,28kg, mỗi bánh lái~1,03kg tĩnh ước | KHÁ SỐ / CHƯA 29-71 | Pin hai bên trước, RX trước, nhẹ đuôi | Cân từng bánh khay0/8, caster rating |
| AUD-23 | So Mecanum partial-3 | 4 MecanumØ60, trục110, strafe, front~39%, CGy139,8 | 2 Ø65 vi sai+2 caster, trục175, front23,3%, CGy129,8 | Đơn giản/bám lái hơn; mất sửa ngang; caster nhỏ dễ kẹt | KHÁ | Giữ chốt Liêm 18:37, không quay R3 | Lái học sinh, quay90, caster jam |
| AUD-24 | So HG-1 cũ | Miệng238, EVA comb, khung275x265 cao~675, 4 servo kit | Miệng160, tấm lưng+ngón gạt, 290x454 gập, 5 servo | R4 gọn/preset rõ hơn; HG-1 miệng rộng/EVA giữ bóng tốt hơn | KHÁ | Bổ sung nguyên lý giữ bóng, không hợp nửa vời | EVA retainer có cần thêm không |
| AUD-25 | Quét giao thoa | Tĩnh+động0 thật nhưng bóng/floor/top/H03 chưa kiểm | Tĩnh/động200 pose/6 demo; 0 REAL_INTERFERENCE | Declared joints nhiều; khe tối thiểu/dây/vít chưa chứng minh | ĐẠT SỐ | Frame cells SAT, sửa va thật không khai báo né | Khe dây, dung sai in, declared joints chế tạo |
| AUD-26 | Sim/test | 33/33 nhưng discharge teleport, path xuyên hình | 39/39; path pocket, funnel, roller drive, AUD checks | SIM_UNCALIBRATED; solver/timestep BLOCKED | KHÁ SỐ | Sửa sim/test theo hình học | Physics solver, hiệu chỉnh thật |
| AUD-27 | STEP/STL/GLB | 112 solid,54 STL, stale STEP còn | 181 solid,112 STL/STEP chi tiết custom, GLB/model/viewer đồng bộ | STEP faceted, vỏ kín kiểm mở lại khi đóng gói | ĐẠT SỐ | Dọn stale, frame windows thật | CAD kernel analytic, dung sai in |
| AUD-28 | Luật/BTC | Luật V4/24 mục chưa có; envelope conflict | Giữ PARTIAL/DRAFT, không READY_TO_PRINT/COMPETE | Servo/TT/pin/PS2 khớp snapshot; MG90S chờ BTC | BLOCKED | Ghi blocker, không tự chốt | BTC văn bản + đo sân/xà/rãnh/lỗ cờ |
| AUD-29 | Đai S1/S4/M4 | S1 đai phi chuẩn; S4/M4 thiếu đai trong model | S1 tâm30,5 đai L106; thêm envelope đai S1/S4/M4 | S4/M4 belt length/rating/tensioner chưa chốt | KHÁ SỐ / BLOCKED | Chỉnh tâm S1, thêm S1BD/FPBD/WPBD | Đai chuẩn, tăng đai, định mức |
| AUD-30 | Cơ cấu S2/S3/S5 | Kẹp/cửa/móc chỉ khối bao, sim chạy không cơ cấu | Giữ provisional, ghi BLOCKER rõ | Chưa horn/linkage/parallelogram/clutch/pawl ăn khớp | BLOCKED | Không tự nhận đạt; audit ghi P0 | Thiết kế cơ cấu thật + bench |
| AUD-31 | Cột leo/tời | Ống đồng tâm đặc, khối lượng nhôm ghi thiếu~170g | Ống nhôm15x15x1,0/12x12x1,0 mass57/45g mỗi ống | Overlap120; guide/lock/cable tangent/pawl chưa thật | BLOCKED | Sửa mass, ghi wall/coupon | Buckling, trượt kẹt, khóa mất điện, neo dây |
| AUD-32 | STL chế tạo | Hộp đặc, không lỗ/boss/gân, stale A06 | Frame cửa sổ thật, dọn stale; lỗ ốc/boss ổ chưa mô hình đầy đủ | 112 STL; declared joints phải kiểm khi chế tạo | CHƯA READY_TO_PRINT | Khoét cửa sổ, dọn stale, ghi giới hạn | Lỗ/boss/hốc bi, coupon, dung sai |
| AUD-33 | Tài liệu hệ cũ | Lock/BOM/firmware còn Mecanum/20:24/1,8/K0,1845 | Lock/BOM/control/parameters cập nhật hệ hiện tại, lịch sử ghi rõ | K0,128; M3 36:20; S4 20:30; cap0,28 | ĐẠT SỐ | Đồng bộ tài liệu | BTC/đo thật |

## Số chốt partial-7
- 181 chi tiết model, 112 STL/STEP chi tiết custom, STEP toàn xe 181 solid (faceted).
- Bao gập 290×454×290,5 mm; sàn min y=0.
- Khối lượng ước 2.627,7 g; CG x-6,2/y134,2/z-32,2 mm; caster trước 21,6%, bánh lái 78,4%.
- Quét tĩnh + động 200 pose/6 demo: 0 giao thoa thật >0,5 mm.
- Test Node 39/39 PASS, gồm AUD-01..06.
- Không push/deploy/Drive.


## Trang thai partial-8 (NHIEMVU=6, dem 24/12/2026)
Chi tiet tung PL: QA/PL-STATUS-PARTIAL8.csv. Tom tat: PL-22/23 PASS-SO; PL-03/04 FAIL (mass2383.8g bien16.2g, caster27.7% chua29+-1); 21 PL con lai BLOCKED bench/BTC/do that. Con4/6/7 chua ket qua BLOCKED cho. Nhan PARTIAL/DRAFT.
