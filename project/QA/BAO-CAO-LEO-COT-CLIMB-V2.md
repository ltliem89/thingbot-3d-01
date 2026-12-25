# ThingBot HG-1 — Cơ cấu leo/cột climb-v2

**Nhãn:** PARTIAL/DRAFT — SIM_UNCALIBRATED. Không ghi đè staging partial-11 hay release partial-10, chưa Drive, không tự duyệt, không khẳng định hợp lệ thi/READY_TO_PRINT/READY_TO_COMPETE.  
**Phạm vi:** xử lý bốn FAIL control-v2: vươn cột, nhả PINL/PINR, đóng/xác nhận C07, TRAVERSE. Trần giữ nguyên 4 TT + 5 servo, không thêm actuator.

## 1. Kết luận

- **PASS-SO kiến trúc:** M4 hai tang quấn ngược chiều đồng bộ cáp + S5 cam/Bowden nhả chốt + C07 latch thụ động có chỉ thị. Không cần clutch trượt, lò xo vươn cột hay cột mở sẵn trong phương án chính.
- **FAIL TRAVERSE/Nước:** vẫn không có truyền động dọc xà đáng tin trong trần actuator/mass hiện tại. Khóa cứng TRAVERSE, kế hoạch chính leo Đất, cấm Nước.
- **BLOCKED thật:** Luật V4/bao xuất phát/bao mở, tiết diện/chiều cao/vật liệu xà, lực ma sát cột, lực Bowden, mô-men/dòng/nhiệt M4, rail ThingBot, coupon/fixture/bench treo và cân thật.

Một việc gỡ chặn ưu tiên: dựng fixture cột–tời–móc đúng hình học candidate, đo lực duỗi/thu, nhả chốt, bắt móc, nâng/hạ/giữ mất điện; song song chốt BTC bao xuất phát và xà Đất.

## 2. Phương án tối ưu đã chọn

### 2.1. M4 hai tang quấn ngược chiều, đồng bộ 2:1

- Đổi truyền M4 **16:96 → 24:72 (3:1)**; puly pitch Ø15,28/45,84 mm, tâm trục 55 mm, đai mục tiêu khoảng 210 mm. Dự phòng bench: **20:80 (4:1)** nếu dòng/nhiệt/stall không đạt.
- Tang nâng rỗng **D30, r=15 mm**, rộng 30 mm. Tang vươn cột đồng trục, quấn ngược chiều, rãnh **r=7,5 mm**, flange D24, rộng 10 mm.
- Cáp vươn D1,5: tang vươn → puly dẫn D16 trên khung tại `(0,415,-144)` → thanh nối cột trên `UP_TIE` tại y70 stowed/y330 extended, z=-140.
- Đồng bộ không cần clutch:
  - Duỗi cột +260 mm: cáp nâng 2:1 phải trả **520 mm**; tang vươn cuốn **260 mm**. Tỉ lệ bán kính 15:7,5 cho đúng tỉ lệ chiều dài 2:1.
  - Nâng khung 80 mm: cáp nâng cuốn **160 mm**; tang vươn trả **80 mm**, đúng độ dài đoạn cáp vươn tăng khi khung tiến về cột trên.
  - Hạ/thu cột là chuyển động ngược, vẫn đồng bộ. Không cáp chùng hệ thống, không tang tự do, không clutch ngồi nửa chừng.
- Số giấy tại TT 83 rpm/5 V, chưa tải:
  - 24:72: tang 27,67 rpm; vươn **21,73 mm/s**, 260 mm trong **11,97 s**; nâng **21,73 mm/s**, 80 mm trong **3,68 s**.
  - Mô-men TT yêu cầu nâng toàn xe ước **0,659 kg·cm** với hiệu suất đai giả định 0,9. Trang linh kiện ghi 1,0 kg·cm nhưng chưa rõ stall/rated, nên biên giấy 1,52× **không phải PASS thật**.
  - 20:80 dự phòng: vươn/nâng 16,30 mm/s; duỗi 15,95 s; nâng 80 mm 4,91 s; mô-men TT ước 0,494 kg·cm.
  - 16:96 cũ với tang D30: vươn/nâng 10,86 mm/s; duỗi 23,93 s, quá chậm cho mốc cờ→móc.
- Cáp vươn chỉ kéo cột trên khoảng trọng lượng cụm cột 171 g = 1,68 N cộng ma sát guide. Cổng bench: lực đỉnh mục tiêu ≤20 N, không stick-slip >5 mm. Nếu ma sát cao, sửa guide/đồng trục trước khi tăng tỉ số truyền.

### 2.2. S5 cam + Bowden nhả PINL/PINR

S5 MG996R giữ vai cam cóc/phanh, thêm tang/horn kéo hai Bowden tới yoke PINL/PINR. Chốt lò xo tự vào; Bowden chỉ kéo ra tối thiểu 8 mm. Góc cam mục tiêu, phải hiệu chuẩn bench:

| Góc S5 | Chế độ | Chốt cột | Cóc | Phanh tang nâng | M4 được phép |
|---:|---|---|---|---|---|
| -50° | DEPLOY/RETRACT | Kéo ra | Nhấc | Drag nhẹ | Quay ngược duỗi / quay thuận thu |
| -25° | LIFT_RELEASE | Kéo ra | Vào | Nhả | Quay thuận nâng đoạn đầu |
| 0° | HOLD | Tự vào | Vào | Ép | Khóa |
| +25° | LIFT | Tự do trượt trên ống | Vào | Nhả | Quay thuận nâng |
| +50° | LOWER | Tự do trượt trên ống | Nhấc | Drag kiểm soát | Quay ngược hạ |

Trình tự vật lý bắt buộc:

1. Duỗi: S5 -50° kéo chốt, M4 quay ngược; gần cuối creep, dừng, S5 0° để chốt tự vào lỗ duỗi, kiểm tra chỉ thị hai bên.
2. Bắt móc khi chốt duỗi còn khóa.
3. Căng cáp nâng nhẹ để đỡ tải, S5 -25° kéo chốt, M4 quay thuận nâng. Sau khi khung dịch chuyển đủ để lỗ chốt lệch khỏi pin, S5 +25°; đầu pin trượt trên mặt ống, không được có lỗ trung gian gây kẹt.
4. Hạ: S5 +50°, M4 quay ngược có phanh drag. Chạm đất, S5 0° để chốt vào lại lỗ duỗi trước khi rời móc/thu cột.
5. Thu cột: rời xà, S5 -50° kéo chốt, M4 quay thuận; cáp nâng kéo cột trên xuống, tang vươn trả cáp đồng bộ. S5 0° khi chốt vào lỗ home.

Mất PS2/điện: M4 dừng, lò xo cóc/phanh/chốt/latch về trạng thái khóa. Nếu đang duỗi dở, tang vươn và cáp nâng cùng giữ vị trí; không bắt móc ở chiều dài trung gian.

### 2.3. C07 latch thụ động + chỉ thị

- Thay pin C07 cố định bằng hai ngón latch lò xo `C07/C07R` ở x=±24, y420, z=-123, trong mặt trong con lăn móc.
- Xà đẩy ngón latch mở khi vào họng, lò xo đóng lại dưới xà. Hình học dưới tải phải tự khóa vào stop; không dùng servo giữ tải.
- `LOCKRETL/R` thành lò xo + cờ đỏ/xanh liên động trực tiếp với ngón latch. Cờ chưa xanh thì cấm preload/nâng.
- Rời móc chỉ khi đã hạ hết tải và lái theo đường thoát không tải; tab kéo tay chỉ dùng reset sau trận. Tiết diện xà chưa đo nên hình học họng/latch vẫn BLOCKED, phải bench ma trận xà giả lập.

### 2.4. TRAVERSE/Nước

Không dùng M1/M2 khi bánh rời đất, không dùng servo travel hữu hạn để kéo dọc xà, không thêm belt dài lên cột trong đợt này. Con lăn móc có thể giúp bắt/căn nhưng phải có pad/phanh chống lăn khi latch đóng. `traverseEnabled=false`, khóa Đất, cấm Nước tới khi có truyền động dọc xà, khóa chống tuột và bench lặp lại riêng.

## 3. Model patch và kiểm số

Script tái lập: `build_climb_v2.py`. Đầu vào staging partial-11 `model.json`, đầu ra `model_climb_v2.json`, `delta_climb_v2.csv`, `sweep_climb_v2.csv`, `verification_climb_v2.json`. Không ghi đè staging/release.

- Chi tiết: **288 → 300**. Thêm tang vươn, cáp vươn 2 đoạn envelope, puly/bracket dẫn, thanh nối cột trên, tang kéo chốt S5, 2 Bowden, 2 yoke, latch phải.
- Khối lượng ước có mục tiêu giảm khối lượng ngoài đường tải: **2.375,15 → 2.372,25 g**, dư **27,75 g** tới 2.400 g; nếu tính 8 bóng 2,7 g thì **2.393,85 g**.
- Nếu không đạt ba mục tiêu giảm khối lượng F01/SHELL1/A08: **2.392,15 g**, dư 7,85 g; tính 8 bóng thành **2.413,75 g**, FAIL nếu giới hạn 2.400 g gồm bóng. Định nghĩa cân và khối lượng thật vẫn BLOCKED.
- CG ước: **-4,62 / 138,29 / -25,17 mm**. Caster ước: **28,92% → 28,55%**, còn trong 29±1% nhưng biên dưới mỏng; chưa cân bốn điểm.
- Chi tiết mới nằm trong bao ngang/cao đã biết: x tối đa 117 mm, z thấp nhất -152 mm, y stowed tối đa 454 mm, y extended tối đa 714 mm. Bao mở hợp lệ vẫn BLOCKED BTC.
- AABB sweep envelope tại mast dy 0/130/180/260 mm: 64 cặp chồng lấn được phân loại khớp/cáp khai báo, **0 REVIEW**. Đây là sàng lọc hộp bao bỏ qua rotation, không thay sweep CAD/STEP và lắp thật. Cáp/Bowden là envelope, routing cuối BLOCKED.

## 4. So sánh phương án bị loại

| Phương án | Ưu điểm | Lý do không chọn chính |
|---|---|---|
| Cột mở sẵn | 0 g, 0 s | BLOCKED bao xuất phát; lái cao/collision; nếu luật bắt gập là FAIL |
| Lò xo/khí nén vươn cột | Nhanh, ít truyền động | Năng lượng tích trữ chưa rõ luật/an toàn; lực/ma sát/impact khó kiểm; phản lực chống nâng; reset tay |
| M4 clutch hai tang | Kiểm soát, tang vươn lớn | Clutch/fork/detent nặng và phức tạp; nguy cơ ngồi nửa chừng; đồng bộ cáp ngược chiều đã giải quyết không clutch |
| S4/S1 servo kéo cáp vươn | Không thêm actuator | Travel hữu hạn, lực/hành trình không đủ 260 mm nếu không giảm lực; chiếm servo cờ/máng |
| TRAVERSE bằng servo/cáp | Có thể đi dọc xà trên giấy | Travel/lực/khóa chống tuột/mass chưa đủ; Nước chưa biết hình học; khóa Đất an toàn hơn |

## 5. PASS / FAIL / BLOCKED

### PASS-SO

- Kiến trúc vươn/thu/nâng/hạ đồng bộ cáp trong trần 4TT/5servo.
- Trình tự S5 cam/Bowden/chốt/cóc/phanh không servo giữ tải.
- C07 latch thụ động + chỉ thị hai bên trên giấy.
- Model patch 300 chi tiết, mass/CG/caster tính lại, AABB sweep 0 REVIEW.

### FAIL

- TRAVERSE có truyền động và Nước: FAIL/khóa.
- Gói in/lắp nguyên trạng: chưa có STL/STEP climb-v2, coupon giao diện và lắp thử.
- Nếu giới hạn khối lượng gồm 8 bóng và không đạt mục tiêu giảm khối lượng: FAIL mass.

### BLOCKED

- Luật V4, bao xuất phát/mở, xà Đất/Nước, tiêu chí treo/traverse.
- Ma sát cột, lực Bowden, lực latch, mô-men/dòng/nhiệt M4/S5, rail/reset.
- Cân mass/CG/caster, coupon, fixture, bench treo/hạ/mất điện, trận tập.

**Một việc gỡ chặn:** fixture tích hợp cột–tời–móc với xà giả lập thay thế, chạy toàn trình duỗi→chốt→bắt móc→nhả chốt→nâng→giữ mất điện→hạ→thu, đo lực/dòng/thời gian/lệch/trượt.
