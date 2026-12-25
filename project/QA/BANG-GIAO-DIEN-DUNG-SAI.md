# BẢNG GIAO DIỆN & DUNG SAI — ThingBot HG-1 R4

> Ngày lập: 24/12/2026 (ca đêm), theo finding con 8 (chế tạo) tích hợp ở `QA/NHIEMVU6-TICH-HOP.md`.
> **PROVISIONAL** = số thiết kế tạm, phải đo kit thật rồi mới chốt. **BLOCKED** = chưa có số/đo, cấm in chi tiết phụ thuộc.
> Nguyên tắc chung: **định vị tách khỏi kẹp** — mặt/gờ/chốt định vị vị trí, vít chỉ tạo lực kẹp;
> không dùng thân vít trong lỗ clearance làm định vị chính xác. Mọi khớp quan trọng in coupon B-PAIR
> (`PRINT/COUPON-B-PAIR.md`) đúng stack gá–shim–vít–jig trước khi in chi tiết thật.

## 1. Bảng giao diện

| Giao diện | Kích thước / yêu cầu | Định vị | Kẹp / giữ | Trạng thái |
|---|---|---|---|---|
| **TT mount** (4× TT vàng 1:120; M1/M2 lái, M3 băng, M4 tời) | Thân TT **70×22×18 mm**, trục dẹt **Ø5,4** (PROVISIONAL — đo thân, tai bắt, độ nhô trục từng con); hốc ôm thân = thân + 0,3–0,5 mm/bên; mặt tỳ trục phải vuông góc trục bánh/băng/tang | Gờ/mặt tỳ thân TT + mặt đầu hộp số; trục ra định tâm bởi ổ 625 phía ngoài (bánh/tang), không treo tải lên trục TT | Đai/strap hoặc nắp kẹp qua thân + vít M3 vào boss (xem hàng M3); cấm siết ép méo vỏ hộp số | PROVISIONAL — BLOCKED đo tai/nhô trục kit thật |
| **Caster plate 4 lỗ** (2× caster cầu Ø25, cao 34, đặt **z90**) | Đế 4 lỗ: **khoảng cách lỗ chưa đo — BLOCKED**; chiều cao tổng 34 mm tính từ mặt đế tới điểm chạm sàn; bracket giữ đế ở cao độ sao cho bi chạm sàn cùng mặt phẳng bánh Ø65 trong ngân sách ±0,3 mm (mục 2) | Mặt đế tỳ phẳng lên bracket; 2 lỗ chéo dùng chốt/vít định vị, 2 lỗ còn lại clearance | 4 vít M3 + đai ốc/ insert; lực gờ 5 mm = 1,33× tải caster (con 5) truyền qua đế → bracket phải có gân, không bắt vào tấm mỏng đơn | BLOCKED — đo đế thật + định mức tải + thử gờ 5 mm |
| **Ổ 625 seat** (trục bánh Ø5, trục băng/tang) | Seat **Ø16,0–16,1 mm** cho vòng ngoài 625 (Ø16); boss quanh seat **OD ≥24 mm**; chiều sâu seat ≥ bề rộng ổ, có gờ chặn một phía | Seat Ø16,0–16,1 định tâm vòng ngoài; gờ đáy seat định vị dọc trục một chiều | Nắp/gờ giữ phía còn lại hoặc vòng hãm; giữ dọc trục + endplay theo mục 2; không ép seat <Ø16,0 gây bó ổ | PROVISIONAL — coupon seat bắt buộc |
| **Vít M3** (toàn xe) | Lỗ clearance **Ø3,4**; lỗ pilot tự ren **Ø2,5** (chỉ cho nhựa, không cho khớp chịu tải lặp); boss vít thường **OD ≥9 mm**; boss có insert ren **OD ≥10 mm** | Chốt/gờ/mặt tỳ định vị; lỗ Ø3,4 chỉ cho vít qua, không định vị | Vít M3 + long đen khi kẹp tấm mỏng; khớp tháo lắp nhiều lần dùng insert/đai ốc, không dùng pilot Ø2,5 | PROVISIONAL — coupon boss/insert bắt buộc |
| **Servo pocket MG996R** (S1 máng, S4 tay cờ, S5 cam-cóc) | Hốc = thân servo đo thật + 0,3–0,5 mm/bên; tai servo tỳ mặt phẳng; hành trình thiết kế **120°** (S1 tăng 25:20, S4 giảm 20:30, S5 cam) — chừa khoảng quét horn/cam hết 120° không chạm khung | Mặt đáy hốc + mặt tỳ tai; tâm trục servo là chuẩn, đo từ tâm trục, không đo từ vỏ | Vít qua tai servo vào boss/insert; S5 servo **không giữ tải** (cóc giữ), pocket chỉ chống xoay thân servo | PROVISIONAL — BLOCKED đo thân/tai/horn kit thật |
| **Servo pocket SG90** (S2 spring clamp, S3 escapement) | Hốc = thân SG90 đo thật + 0,3–0,5 mm/bên; S2 lò xo giữ kẹp, servo chỉ mở; S3 escapement nhả từng bóng, cửa không kẹt bóng Ø40 | Mặt đáy hốc + tỳ tai; tâm trục là chuẩn cho tay gạt escapement/spring clamp | Vít tai servo; lò xo S2 neo vào điểm neo riêng, không neo vào horn nhựa đơn thuần | PROVISIONAL — BLOCKED đo kit + thử lò xo/escapement |
| **Cột mast 15×15 / 12×12 + guide** | Cột ngoài **15×15**, cột trong **12×12** (2 đoạn 380+380, overlap ≥120); khe guide **0,15–0,30 mm/bên**; guide tối thiểu 2 điểm cách nhau dọc overlap, không guide một điểm | Mặt trong guide định hướng trượt; khóa cứng (HARD_LOCK) bằng chốt/cóc riêng, guide không chịu khóa | Chốt khóa xuyên/ kẹp có kiểm soát; shim chỉnh khe về 0,15–0,30/bên, cấm siết kẹp làm khe <0,15 gây kẹt | PROVISIONAL — coupon guide bắt buộc |
| **Tang tời + dây + neo dây** | Tang **Ø20, rộng 34**; cóc ăn **trực tiếp tang/bánh 96**; dây quấn không chồng chéo ngoài rãnh; **neo dây** bằng kẹp/chốt cơ khí riêng tại tang và tại móc, không chỉ nút thắt/ma sát | Trục tang trên 2 ổ 625, tâm tang thẳng hàng ròng rọc/móc; mặt bích tang giữ dây không tuột ngang | Cóc giữ tải (S5 cam nhả); lực căng tính phải ghi **góc dây/hiệu suất/hệ số động** (chênh 33% chưa giải quyết — con 2) | PROVISIONAL — BLOCKED cỡ dây, lực căng, thử giữ tải |
| **Bánh Ø65 / hub** (2 bánh lái) | Bánh vàng Ø65, bề rộng/hub **chưa đo — BLOCKED**; trục Ø5 + 625; tâm bánh z-70, caster z90 → trục dọc 160 mm danh nghĩa | Hub định tâm trên trục Ø5; mặt trong bánh tỳ gờ trục | Vít/đai ốc đầu trục + giữ dọc trục mục 2; không truyền mômen chỉ bằng ma sát ép nhựa | BLOCKED — đo hub/bề rộng bánh thật |
| **Máng S1 + điểm dừng cam** | Điểm dừng riêng cam/R1 **~96**, R2 **~165**, R3 **~176 mm** (PROVISIONAL, con 2); MG996R tăng 25:20 | Cam điểm dừng cơ khí định vị từng nấc, servo đưa tới nấc | Cóc/bi định nấc giữ vị trí khi dừng, servo không phải phần tử giữ duy nhất | PROVISIONAL — BLOCKED đo rãnh/sân thật |

## 2. Ngân sách dung sai

| Hạng mục | Ngân sách | Cách kiểm | Trạng thái |
|---|---|---|---|
| Cao độ điểm chạm sàn (bánh Ø65 ↔ caster Ø25) | Chênh cao độ **±0,3 mm** sau lắp, xe đặt trên mặt phẳng chuẩn | Thước lá/căn lá dưới từng điểm chạm, shim bracket caster | PROVISIONAL — chưa lắp thật |
| Chênh trục (đồng trục hai ổ / hai phía trục băng, tang, bánh) | Lệch tâm trục **≤0,5 mm** trên chiều dài trục; trục quay tay không điểm cứng | Quay tay 360°, đồng hồ so nếu có, kiểm điểm cứng | PROVISIONAL |
| Giữ dọc trục + endplay (trục Ø5, tang, puly) | Endplay **0,2–0,5 mm**; giữ hai chiều bằng gờ/vòng hãm/đai ốc, không để puly/bánh chạy dọc chạm khung | Đẩy–kéo dọc trục, đo thước lá | PROVISIONAL |
| Khe guide cột | **0,15–0,30 mm/bên**, trượt hết hành trình không kẹt, không lắc quá mức ở đầu cột | Căn lá 4 phía + trượt thử có tải móc | PROVISIONAL |
| Seat 625 | **Ø16,0–16,1**, ổ vào bằng ép tay/ép nhẹ, không rơ vòng ngoài, không bó | Coupon seat + quay ổ thử | PROVISIONAL |
| Định vị vs kẹp | Mọi khớp: phần tử định vị riêng (gờ/mặt tỳ/chốt), vít chỉ kẹp; tháo–lắp lại 3 lần vị trí không đổi quá ngân sách trên | Tháo/lắp lặp + đo lại cao độ/đồng trục | BLOCKED — chưa lắp thật |

## 3. Số PROVISIONAL / BLOCKED phải đo thật trước khi in chassis

1. **BLOCKED:** khoảng cách 4 lỗ đế caster + định mức tải caster Ø25; bề rộng/hub bánh Ø65; rail/dòng ThingBot.
2. **PROVISIONAL chờ đo:** thân/tai/nhô trục TT (70×22×18, trục dẹt Ø5,4); thân/tai/horn MG996R và SG90; cỡ dây tời; mốc máng 96/165/176 mm.
3. **PROVISIONAL chờ coupon:** seat Ø16,0–16,1/boss OD≥24; M3 clearance Ø3,4/pilot Ø2,5/boss OD≥9/insert OD≥10; khe guide cột 0,15–0,30/bên; hốc servo +0,3–0,5/bên.
4. Chỉ khi coupon B-PAIR đạt và các số BLOCKED ở mục 3.1 có đo thật mới được chốt bản in chassis; trước đó nhãn PARTIAL/DRAFT.
