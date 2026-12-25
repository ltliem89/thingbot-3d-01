# COUPON B-PAIR — ĐẶC TẢ IN THỬ GIAO DIỆN (ThingBot HG-1 R4)

> Ngày lập: 24/12/2026 (ca đêm), theo finding con 8 (chế tạo). Bảng giao diện: `QA/BANG-GIAO-DIEN-DUNG-SAI.md`.
> **B-PAIR** = coupon in **theo cặp hai nửa khớp nhau thật** (nửa A + nửa B của cùng một giao diện),
> in cùng vật liệu, cùng hướng in, cùng thông số với chi tiết thật, và lắp thử **đúng stack thật**:
> **gá (fixture) – shim – vít – jig** như khi lắp xe. Coupon đơn lẻ một nửa, in khác hướng/khác vật liệu,
> hoặc lắp không shim/không vít đúng cỡ thì **không tính là đạt**.
> Thứ tự bắt buộc: **coupon đạt → mới in chassis/khung**. Chưa coupon đạt = chưa READY_TO_PRINT.

## 1. Quy tắc stack chung cho mọi coupon

1. **Đúng stack:** gá giữ coupon ở tư thế như trên xe → shim đúng độ dày dự kiến → vít/đai ốc/insert đúng cỡ thật (M3 clearance Ø3,4, pilot Ø2,5, insert trong boss OD≥10) → jig kiểm (thước lá, trục Ø5 mẫu, ổ 625 thật, servo/TT/caster thật nếu có).
2. **Đúng điều kiện in:** cùng máy, vật liệu, chiều cao lớp, số wall, infill, hướng in như chi tiết thật; ghi lại thông số lên coupon/nhật ký.
3. **Định vị tách khỏi kẹp:** khi thử phải chứng minh gờ/mặt tỳ/chốt định vị, vít chỉ kẹp; tháo–lắp lại **3 lần** vẫn đạt tiêu chí.
4. **Ghi kết quả:** mỗi coupon ghi PASS/FAIL + số đo thật (không ghi "vừa"); FAIL thì sửa số trong bảng giao diện rồi in lại coupon, không sửa thẳng chassis.

## 2. Danh sách coupon và tiêu chí đạt

| Mã | Coupon (cặp B-PAIR) | Stack gá–shim–vít–jig | Tiêu chí đạt |
|---|---|---|---|
| CP-TT | **TT mount**: nửa hốc ôm thân TT + nắp/đai kẹp, kèm đoạn trục dẹt Ø5,4 mẫu | Gá giữ hốc như khung hông; shim chỉnh khe ôm thân; vít M3 kẹp nắp; jig = TT thật (hoặc thân mẫu 70×22×18 đã đo) | TT vào/ra không ép méo vỏ; khe ôm 0,3–0,5 mm/bên; trục ra đồng tâm jig ổ 625, quay không điểm cứng; tháo/lắp 3 lần không nứt boss |
| CP-CAS | **Caster plate**: bracket + đế 4 lỗ mẫu theo số đo đế thật, caster Ø25 cao 34 | Gá mặt phẳng chuẩn sàn; shim cao độ bracket; 4 vít M3 đúng stack; jig = thước lá kiểm chạm sàn + tải tĩnh | **Chỉ in sau khi đo khoảng cách 4 lỗ đế thật (hiện BLOCKED)**; bi chạm sàn chênh cao độ ≤±0,3 mm so bánh mẫu Ø65; chịu tải tĩnh bằng tải caster mục tiêu (35% khối lượng xe/2) không nứt/lún; thử gờ 5 mm ghi lực/kết quả (kỳ vọng 1,33× tải — con 5) |
| CP-CHA | **Chassis joint**: đoạn khung hông + dầm ngang mẫu, khớp nối thật của chassis | Gá vuông góc; shim khe khớp; vít M3 + insert/đai ốc đúng stack; jig = ê-ke + thước đo chéo | Khớp khít không hở >0,3 mm; chéo hai đường chéo lệch ≤0,5 mm; tháo/lắp 3 lần không lỏng định vị; không nứt quanh boss |
| CP-BOSS | **Boss M3**: boss OD9 (vít thường) + boss OD10 (insert) + lỗ clearance Ø3,4 + pilot Ø2,5 | Gá kẹp coupon; không shim (hoặc shim đúng tấm kẹp thật); vít M3 thật, insert thật; jig = lực siết tay chuẩn + tháo/lắp lặp | Siết không nứt/trắng nhựa; insert không xoay/tuột sau 5 lần tháo/lắp; pilot Ø2,5 không toác; clearance Ø3,4 vít qua tự do, không dùng thân vít định vị |
| CP-SEAT | **Seat 625**: boss OD≥24, seat Ø16,0 và Ø16,1 (in cả hai cỡ trong cặp) + gờ chặn + nắp giữ | Gá giữ boss; shim endplay; vít M3 giữ nắp; jig = ổ 625 thật + trục Ø5 mẫu | Ổ vào seat bằng ép tay/ép nhẹ, không rơ vòng ngoài, không bó; trục quay trơn 360° không điểm cứng; endplay 0,2–0,5 mm; chọn cỡ seat đạt ghi vào bảng giao diện |
| CP-PUL | **Pulley**: puly GT2 mẫu (36/20 cho M3, 25/20 cho S1) + hub/trục Ø5 + đai mẫu | Gá hai trục song song đúng khoảng cách tâm; shim căn mặt đai; vít/đai ốc giữ puly; jig = quay tay + thước kiểm lệch mặt đai | Đai chạy không leo răng/tuột khi quay tay 20 vòng hai chiều; lệch mặt đai ≤0,5 mm; hub không trượt trên trục khi giữ đai; endplay 0,2–0,5 mm |
| CP-GUI | **Guide cột**: đoạn cột ngoài 15×15 + cột trong 12×12 + guide 2 điểm + shim khe | Gá cột thẳng đứng; shim chỉnh khe 0,15–0,30 mm/bên; vít kẹp guide; jig = căn lá 4 phía + trượt hết đoạn mẫu | Khe đo được 0,15–0,30 mm/bên cả 4 phía; trượt hết hành trình mẫu không kẹt khi đẩy lệch tâm nhẹ; khóa HARD_LOCK giữ được tải treo thử, guide không phải phần tử khóa |
| CP-JAW | **Jaw/kẹp**: hàm kẹp cờ S2 spring clamp (hàm + lò xo + điểm neo) và/hoặc hàm cóc S5 ăn tang/bánh 96 | Gá như vị trí trên xe; shim khe hàm; vít trục hàm M3; jig = cán cờ mẫu / tang-bánh 96 mẫu + tải treo | S2: lò xo giữ kẹp không cần servo, SG90 mở được hết, kẹp không tuột khi kéo dọc cán; S5: cóc ăn trực tiếp tang/bánh 96, giữ tải treo thử không trượt răng, cam MG996R nhả được, mất điện vẫn giữ |

## 3. Thứ tự thực hiện (cổng in)

1. **Đo kit thật trước:** đế caster 4 lỗ, hub/bề rộng bánh Ø65, thân/tai TT, thân/tai MG996R/SG90. Coupon phụ thuộc số chưa đo (CP-CAS) giữ BLOCKED, không in theo số đoán.
2. **In coupon theo thứ tự:** CP-BOSS + CP-SEAT (nền cho mọi khớp) → CP-TT + CP-GUI + CP-PUL → CP-CAS + CP-CHA + CP-JAW.
3. **Lắp thử đúng stack** gá–shim–vít–jig, ghi số đo + PASS/FAIL từng coupon; FAIL sửa bảng giao diện và in lại coupon đó.
4. **Chỉ khi toàn bộ coupon liên quan PASS** mới in chassis/khung và chi tiết thật của giao diện đó; coupon đạt của giao diện này không thay coupon của giao diện khác.
5. Lưu coupon đạt kèm xe làm mẫu đối chiếu khi in lại/thay chi tiết; ghi thông số in đã dùng vào nhật ký chế tạo.

## 4. Blocker hiện tại

- Chưa đo đế caster/hub bánh/TT/servo thật → CP-CAS BLOCKED, các coupon còn lại PROVISIONAL theo số bảng giao diện.
- Chưa in coupon nào trong ca này (file này là đặc tả); trạng thái in thật vẫn PARTIAL/DRAFT, không READY_TO_PRINT.
