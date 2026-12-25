# NHIỆM VỤ 6 — TÍCH HỢP FINDINGS ĐỘI MUSE (ThingBot HG-1 R4)

> Ngày tích hợp: 24/12/2026 (ca đêm). Nguồn: báo cáo con 1/2/3/5/8/9/10; con 4/6/7 chưa có kết quả.
> Nhãn toàn gói vẫn **PARTIAL/DRAFT** — không READY_TO_PRINT, không READY_TO_COMPETE, không DIGITAL_RELEASE.
> Quy ước trạng thái: **PASS** = đạt bằng số/bằng chứng đã có; **FAIL** = đã kiểm và không đạt tiêu chí;
> **BLOCKED** = chưa đủ bằng chứng/đo thật/BTC trả lời nên không được chốt. Số ghi PROVISIONAL là số thiết kế chờ đo kit thật.

## 1. Bảng tích hợp từng finding

| # | Nguồn | Finding (số liệu gốc) | Quyết định tích hợp | Trạng thái |
|---|---|---|---|---|
| 1.1 | Con 1 — Lái/CG | Cắt gram (giảm khối lượng) xong tải caster trước chỉ **24,3%** | Không dùng "cắt gram" làm biện pháp chính cho phân bổ tải; cắt gram chỉ để về mục tiêu khối lượng. Phân bổ tải xử lý bằng dịch CG (mục 1.2) | FAIL (so mục tiêu 35% caster) |
| 1.2 | Con 1 — Lái/CG | Cần dịch CG **~7,4% wheelbase ≈ 13 mm** về phía caster | Chốt hướng: dịch CG **+~13 mm về phía caster (z+)** bằng dời cụm nặng (pin/tời/S5) trước khi sửa khung; caster đặt **z90**, bánh lái z-70. Sau dịch phải cân lại 4 điểm, không suy từ mô hình | BLOCKED (chưa cân thật) |
| 1.3 | Con 1 — Lái | Tốc độ **0,282 m/s là tốc độ không tải** (TT 1:120, 83 rpm/5 V, bánh Ø65) | Ghi 0,282 m/s là trần không tải, **không** dùng làm tốc độ thi; tốc độ có tải + sụt áp pin + dòng M1/M2 phải bench trên sàn thật, rồi mới chốt giới hạn sim/PS2 | BLOCKED (chưa bench có tải) |
| 1.4 | Con 5 — Cơ khí | Mục tiêu phân bổ **lái/caster = 65/35** | Nhận 65/35 làm mục tiêu chốt (thay các mốc 71/29, 76,7/23,3 cũ trong STATUS); sai lệch cho phép đề xuất ±3 điểm % khi cân thật — chờ Liêm/BTC sân chốt | BLOCKED (hiện 75,7/24,3 theo con 1) |
| 2.1 | Con 2 — Benchmark máng | Điểm dừng máng **riêng cho từng vị trí**: cam/R1 **~96 mm**, R2 **~165 mm**, R3 **~176 mm** | Máng S1 dùng **cam có điểm dừng cơ khí riêng** cho cam/R1/R2/R3 theo các mốc trên, không dựa duy nhất vào góc servo; số ~ là PROVISIONAL, hiệu chỉnh trên sân/rãnh thật | BLOCKED (chưa đo sân) |
| 2.2 | Con 2 — Benchmark dây tời | Lực căng dây giữa các cách tính **chênh 33%** | **Không chốt** cỡ dây/tang/cóc theo một con số; mọi tính toán lực căng phải ghi rõ **góc dây, hiệu suất truyền, hệ số động** và đối chiếu 2 cách tính cho khớp trước khi chốt | BLOCKED (chưa thống nhất giả thiết) |
| 2.3 | Con 2 — Servo S1 | MG996R hành trình **120°**, S1 **tăng tốc 25:20** (máng 139,61° → servo ~111,7°) | Giữ tỉ số 25:20; 111,7° < 120° nên đạt về hành trình trên số. Mômen/dòng giữ máng có bóng vẫn phải bench, cam điểm dừng (2.1) chịu vị trí thay servo khi dừng | PASS (hành trình số) / BLOCKED (mômen thật) |
| 3.1 | Con 3 — Luật | **25 gói** việc còn **BLOCKED** ở mức chốt lắp/thi | Không gói nào trong 25 gói được ghi "chốt lắp/thi" cho tới khi có trả lời BTC/đo thật tương ứng; hồ sơ giữ nhãn PARTIAL/DRAFT | BLOCKED |
| 3.2 | Con 3 — Luật | P0 gồm **PL-01, PL-04, PL-07, PL-09, PL-12, PL-13, PL-19, PL-20, PL-22, PL-24** | 10 gói P0 này là đường găng: xử lý/trả lời trước, các gói còn lại không được dùng để "bù" P0 khi xét release | BLOCKED (10/10 P0 chưa đóng) |
| 5.1 | Con 5 — Cơ khí M3 | Băng cũ **0,078 m/s** → tăng tốc **36:20** được **0,169 m/s**, vẫn **chưa đạt 0,20 m/s** | Giữ 36:20 làm cấu hình hiện tại nhưng ghi rõ **chưa đạt 0,20**; không ghi 0,20 trong hồ sơ/BOM. Cần bench cản (bóng + ma sát băng + kẹt) và dòng M3 trước khi quyết tăng tỉ số tiếp hay đổi mục tiêu | FAIL (0,169 < 0,20) + BLOCKED bench cản |
| 5.2 | Con 5 — Cơ khí S5 | **S5 không giữ tải**; **cóc (pawl) ăn trực tiếp vào tang/bánh 96** | Chốt nguyên lý: tải tời giữ bằng cóc cơ khí ăn trực tiếp tang/bánh 96, MG996R S5 chỉ quay cam nhả/đóng cóc, mất điện vẫn giữ tải. Cấm thiết kế để servo S5 chịu mômen giữ | PASS (nguyên lý) / BLOCKED (thử tải thật) |
| 5.3 | Con 5 — Caster | Caster Ø25 gặp **gờ 5 mm**: lực cần **1,33 × tải** đặt lên caster | Không khẳng định xe qua gờ 5 mm; phải thử gờ thật ở tải caster mục tiêu 35%, kiểm đế 4 lỗ + bracket; nếu không qua, xử lý bằng giảm tải caster/bo mép gờ theo luật sân, không tăng lực lái mù | BLOCKED (chưa thử gờ) |
| 8.1 | Con 8 — Chế tạo | Cần **bảng giao diện/dung sai** đầy đủ cho mọi khớp lắp | Đã lập `QA/BANG-GIAO-DIEN-DUNG-SAI.md`; mọi số chưa đo kit ghi PROVISIONAL/BLOCKED, không in chassis theo số chưa đo | PASS (hồ sơ) / BLOCKED (đo thật) |
| 8.2 | Con 8 — Chế tạo | **Coupon B-PAIR đúng stack** gá–shim–vít–jig trước khi in thật | Đã lập `PRINT/COUPON-B-PAIR.md`; thứ tự bắt buộc: coupon đạt → mới in chassis/khung | PASS (đặc tả) / BLOCKED (chưa in coupon) |
| 9.1 | Con 9 — QA | **46 test: 0 PASS / 1 FAIL (sim cũ) / còn lại BLOCKED** | Không dùng kết quả test số cũ (39/39 Node v.v.) để tuyên bố PASS hệ thống; 1 FAIL sim cũ phải sửa/chạy lại, các test BLOCKED chờ bench/đo/BTC | FAIL + BLOCKED |
| 9.2 | Con 9 — QA | **S0/S1 chặn release** | Cổng release đóng: chừng nào còn mục S0/S1 mở thì không DIGITAL_RELEASE / READY_TO_PRINT / READY_TO_COMPETE, bất kể các mục S2 đã xong | BLOCKED (chặn release) |
| 10.1 | Con 10 — BOM | **BOM 36 dòng** đúng cấu hình: 2 bánh Ø65, 2 caster Ø25, 4 TT, 3 MG996R, 2 SG90 | Giữ `PRINT/BOM_R4_36.csv` đúng **36 dòng + header**; bỏ Mecanum/đai lái/MG90S/UBEC/driver khỏi cấu hình; cập nhật ghi chú S2 spring clamp, S3 escapement, S5 cam-cóc, neo dây, guide cột, caster z90, M3 0,169 chưa 0,20 | PASS (số dòng/cấu hình) / BLOCKED (nguồn hàng, rail, định mức caster) |
| 4.x | Con 4 | **CHƯA có kết quả** | Không suy đoán finding; mọi quyết định phụ thuộc con 4 giữ nguyên trạng thái cũ và ghi BLOCKED chờ báo cáo | BLOCKED (chờ con 4) |
| 6.x | Con 6 | **CHƯA có kết quả** | Như trên — đặc biệt không chốt điện/rail/dòng khi chưa có báo cáo con 6 | BLOCKED (chờ con 6) |
| 7.x | Con 7 | **CHƯA có kết quả** | Như trên — không chốt phần mềm/sim theo giả định khi chưa có báo cáo con 7 | BLOCKED (chờ con 7) |

## 2. Quyết định tích hợp chéo (áp dụng cho mọi file hồ sơ)

1. **CG/tải:** mục tiêu lái/caster **65/35**; hiện caster 24,3% → dịch CG ~13 mm về caster (z+), caster ở **z90**. Cắt gram không thay dịch CG.
2. **Tốc độ lái:** 0,282 m/s chỉ là không tải; chưa có tốc độ thi cho tới khi bench có tải.
3. **M3 băng:** 36:20 → 0,169 m/s, **chưa 0,20**; bench cản + kẹt + dòng là cổng trước khi đổi tỉ số/mục tiêu.
4. **S1 máng:** MG996R 120°, tăng 25:20, điểm dừng cam riêng cam/R1 ~96, R2 ~165, R3 ~176 mm (PROVISIONAL).
5. **S2:** spring clamp — lò xo giữ kẹp cờ, SG90 chỉ mở/nhả. **S3:** escapement nhả từng bóng. **S5:** cam-cóc, cóc ăn trực tiếp tang/bánh 96, servo không giữ tải.
6. **Dây tời:** chênh 33% chưa giải quyết; ghi góc/hiệu suất/hệ số động trong mọi tính toán; neo dây phải có điểm neo cơ khí riêng, không neo bằng ma sát quấn đơn thuần.
7. **Caster:** gờ 5 mm cần 1,33× tải — thử thật mới kết luận; định mức tải caster vẫn BLOCKED.
8. **Luật/release:** 25 gói BLOCKED, P0 = PL-01/04/07/09/12/13/19/20/22/24; S0/S1 chặn release; QA 46 test 0 PASS/1 FAIL/còn BLOCKED.
9. **Chế tạo:** bảng giao diện/dung sai (`QA/BANG-GIAO-DIEN-DUNG-SAI.md`) + coupon B-PAIR đúng stack (`PRINT/COUPON-B-PAIR.md`) là cổng trước in chassis.
10. **Chờ:** con 4/6/7 chưa kết quả → BLOCKED, không tự điền.

## 3. Blocker còn lại sau tích hợp

- Đo kit thật: bề rộng/hub bánh Ø65, đế 4 lỗ + định mức caster Ø25, thân/tai TT và servo, rail/dòng ThingBot.
- Bench: lái có tải, M3 cản/kẹt/dòng, caster qua gờ 5 mm, cóc S5 giữ tải, S2 spring clamp, S3 escapement.
- Sân/BTC: rãnh/mốc máng R1–R3, xà, lỗ cờ, trả lời 25 gói (ưu tiên 10 P0).
- Báo cáo con 4/6/7.
- Sửa 1 FAIL sim cũ và chạy lại bộ 46 test.
