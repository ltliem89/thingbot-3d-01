# Hướng dẫn lắp ráp ThingBot HG-1 — partial-15

> **Dành cho học sinh và giáo viên hướng dẫn. Đọc kỹ dòng này trước khi làm.**
>
> Đây là **bản mẫu số đang thử**, nhãn **PARTIAL/DRAFT — SIM_UNCALIBRATED**. Chưa phải bản sẵn sàng in toàn xe, chưa phải bản sẵn sàng thi, chưa khẳng định đúng luật thi.
>
> **Quy tắc vàng: làm mẫu thử nhỏ trước. Mẫu thử chưa đạt thì dừng ở đó. Không in hàng loạt, không lắp ép, không treo robot thật.**

## 1. Giải thích mấy từ hay gặp

- **Coupon:** mẫu thử nhỏ của một chỗ nối hoặc một chi tiết. In/gia công mẫu nhỏ trước để xem có vừa, có chắc, có nhẹ đúng mục tiêu không.
- **Đạt:** mẫu thử qua đúng tiêu chí ghi trong bảng, có số đo và ảnh ghi lại.
- **FAIL:** đã thử và **không đạt**. Dừng cụm đó, sửa thiết kế hoặc đổi phương án, thử lại từ mẫu nhỏ.
- **BLOCKED:** **chưa đủ điều kiện để thử hoặc kết luận**, ví dụ chưa đo kit thật, chưa đo xà, chưa có luật gốc. Không được tự đoán số rồi làm tiếp.
- **Insert:** miếng kim loại/POM/EVA/lò xo gắn vào thân in 3D để chịu lực, làm trục, làm đệm hoặc làm chốt.
- **Fixture:** khung gá thử riêng, ví dụ gá cột leo để thử duỗi–khóa–móc–nâng–hạ trước khi lắp lên xe.

## 2. Việc phải làm trước tiên: đo đồ thật

Chưa đo thì nhiều lỗ nối vẫn là số tạm. Giáo viên kiểm tra và ghi số đo thật của:

1. Mạch ThingBot, đầu thu PS2, công tắc nguồn, đầu nối và dây.
2. Động cơ TT vàng: thân, tai bắt, trục, lỗ/vít.
3. Servo MG996R và SG90: thân, tai bắt, đầu trục, tay servo.
4. Bánh vàng Ø65, bánh cầu Ø25: đường kính, chiều cao, đế bắt và lỗ vít của bánh cầu.
5. Vòng bi 625, puly GT2 48T/20T, đai 190 mm, trục và vít.
6. Bóng thi thật: đường kính và khối lượng từng bóng.
7. Cột cờ, ống nhôm cột leo, tiết diện xà Đất, rãnh bóng, lỗ cắm cờ và kích thước sân nếu được đo.
8. Máy in, vật liệu, hướng in và thông số cắt lớp sẽ dùng thật.

**Dừng ngay nếu:** chưa đo đế bánh cầu mà muốn chốt lỗ bắt bánh cầu; chưa đo xà mà muốn chốt móc; chưa đo mạch/đầu nối mà muốn chốt khay mạch; chưa có bóng thật mà muốn kết luận máng không kẹt.

Mỗi mẫu thử phải ghi: ngày, người làm, máy, vật liệu, hướng in, thông số in, số đo, khối lượng, ảnh, kết quả **Đạt / FAIL / BLOCKED**. Không ghi thì coi như chưa thử.

## 3. Thứ tự coupon — không nhảy bước

Chỉ mở in/gia công chi tiết thật của một chỗ nối khi coupon của chỗ nối đó đã đạt. Coupon của cụm khác đạt không thay thế được.

### Đợt A — Ba mẫu giảm khối lượng làm trước

Làm trước vì nếu ba mẫu này không đạt, khối lượng xe trên giấy không còn đúng.

| Thứ tự | Mẫu | Việc thử | Đạt khi | Nếu FAIL |
|---:|---|---|---|---|
| A1 | **CP-SHELL** | Cân, xem cong/võng, độ cứng vỏ SHELL1, khe cánh gạt | Khối lượng và độ cứng đạt mục tiêu trong hồ sơ offset; cánh gạt không cọ | Dừng SHELL1. Không tính phần giảm khối lượng của SHELL1 |
| A2 | **CP-A08** | Cân, uốn/xoắn sàn A08 khi đặt pin và lực chân cột/động cơ | Sàn không võng/nứt; vùng chịu lực còn đặc đúng bản vẽ | Dừng A08. Không tính phần giảm khối lượng của A08 |
| A3 | **CP-F01** | Cân, nối hai nửa cột cờ, thử uốn/xoắn và giữ tải cờ 30 phút | Mối nối không lỏng/nứt; đầu cột không võng quá mức cho phép | Dừng F01. Không lắp cột cờ lên xe |

> Năm lỗi thiết kế gốc ở phần giảm khối lượng **chỉ được coi là đã sửa khi coupon đạt**. Có file STL đẹp không có nghĩa là chi tiết thật đã đạt.

### Đợt B — Mẫu chỗ nối cơ bản

| Thứ tự | Mẫu | Việc thử | Đạt khi | Nếu FAIL/BLOCKED |
|---:|---|---|---|---|
| B1 | **CP-BOSS** | Lỗ vít M3, miếng ren kim loại | Siết/tháo 5 lần không nứt; miếng ren không xoay, không tuột | Dừng các chi tiết dùng kiểu lỗ này |
| B2 | **CP-SEAT** | Hốc vòng bi 625 | Vòng bi ép nhẹ, quay trơn, độ rơ dọc 0,2–0,5 mm | Dừng trục/bánh liên quan |
| B3 | **CP-TT** | Hốc động cơ TT, nắp kẹp, trục mẫu | Khe ôm 0,3–0,5 mm mỗi bên; tháo/lắp 3 lần; trục đồng tâm | Dừng hốc TT, đo lại động cơ thật |
| B4 | **CP-CHA** | Khớp khung góc 90° | Hở ≤0,3 mm; lệch chéo ≤0,5 mm; tháo/lắp 3 lần | Dừng khung, sửa khớp |
| B5 | **CP-THIN** | Tấm mỏng dài kiểu má băng/vỏ | Không cong làm mất khe bóng | Đổi hướng in/vật liệu hoặc tách nối; chưa in má dài |
| B6 | **CP-CAS** | Đế bánh cầu theo số đo thật | Bánh chạm sàn đúng cao độ; tải tĩnh không nứt/lún | **Hiện BLOCKED** vì chưa có mẫu chốt theo đế thật. Chưa chốt lỗ bánh cầu |

### Đợt C — Mẫu băng thu bóng và máng xả

| Thứ tự | Mẫu | Việc thử | Đạt khi | Nếu FAIL/BLOCKED |
|---:|---|---|---|---|
| C1 | **CP-PUL** | Puly, trục, đai | Quay 20 vòng hai chiều không leo đai/tuột; lệch mặt đai ≤0,5 mm | Dừng truyền đai |
| C2 | **CP-M3A** | Cặp puly GT2 48:20, đai 190 mm, khoảng tâm 60,34 mm, rãnh chỉnh 58,9–61,9 mm | Có tải vẫn đạt tốc độ băng; không nhảy răng, không kẹt lặp lại | Thử phương án dự phòng 47:20 theo hồ sơ; chưa lắp băng lên xe |
| C3 | **CP-S3** | Cửa thả từng bóng, khe sáng 45 mm | Mỗi lần đúng 1 bóng; không ra 2 bóng, không kẹt | Dừng máng/cửa xả |
| C4 | **CP-JAW** | Kẹp cờ và cóc giữ | Mất điện vẫn giữ; servo mở/nhả được; kéo thử không trượt | Dừng kẹp cờ/cóc liên quan |

Tiêu chí băng M3 trên bàn thử: tốc độ băng có tải, pin thấp: **trung vị ≥0,22 m/s, lần chậm nhất ≥0,20 m/s**. Kẹt lặp lại hoặc phải dùng tay can thiệp là **FAIL**, dù tốc độ giấy đẹp.

### Đợt D — Mẫu giảm khối lượng còn lại

Chỉ làm sau khi đã đo đồ thật liên quan. Cân từng mẫu, chỉ giữ phần giảm của mẫu đạt.

| Mẫu | Việc thử chính | Lưu ý dừng |
|---|---|---|
| **CP-C05** | Móc/crown sau khi đo tiết diện xà; treo thử tải an toàn trên gá | Chưa đo xà thì BLOCKED |
| **CP-C06** | Con lăn POM, cân, tải hướng kính, ma sát phanh | Mòn/rơ trục thì FAIL |
| **CP-WP2** | Cân puly cũ trước, thử nhảy răng/trượt hub | Chưa cân puly cũ thì chưa biết có thật sự giảm khối lượng không |
| **CP-RATCH** | Bánh cóc nhôm, độ ăn cóc, giữ khi mất điện | Không dùng bản thép nặng; mòn/nứt răng thì FAIL |
| **CP-C03** | Chân cột: thân in + miếng nhôm đế, cân cả hai, thử lực chân cột | **BLOCKED-cấu thành** tới khi cân miếng nhôm và thử đạt cường độ |
| **CP-TB** | Khay mạch, độ võng, đầu nối, khe cánh gạt | Chưa đo mạch/đầu nối thì BLOCKED |

Không cộng trùng khối lượng: một số bảng đã gồm cả thân và miếng phụ. Ví dụ C05 tổng 16,90 g đã gồm phần phụ 2,90 g; WP2 tổng 9,63 g đã gồm phần phụ 0,80 g.

### Đợt E — Mẫu cột leo và móc

Làm trên gá thử riêng, **không treo robot thật, không treo trên người**.

| Thứ tự | Mẫu | Việc thử | Đạt khi |
|---:|---|---|---|
| E1 | **CP-MAST-01 + CP-GUI** | Cột trượt, độ rơ ngang, lực duỗi | Lực đỉnh ≤20 N; giật cục ≤5 mm; không kẹt |
| E2 | **CP-PIN-01** | Chốt ngắn, rút chốt, chốt tự snap vào lỗ, đèn/chỉ thị khóa | Kéo ròng ≥7,0 mm; rút chốt ≥6,0 mm; đầu chốt thoát ≥3 mm; không báo xanh giả |
| E3 | **CP-PIN-02** | Chốt và ống cột chịu tải | Tới 150 N mỗi cột theo cổng thử tạm; không trượt >1 mm, không xé ống |
| E4 | **CP-CABLE-01** | Hai tang cáp đồng trục | Sai đồng bộ ≤3 mm sau duỗi 260 mm + nâng 80 mm; cáp không leo lớp/cọ vành |
| E5 | **CP-CABLE-02** | Neo cáp, lò xo, chỉnh dài ±6 mm | Lực căng trước 5 ±2 N; chỉnh xong không tự lỏng |
| E6 | **CP-LATCH-01** | Móc tự khóa trên ma trận rãnh thử | Bắt móc ≥27/30 lần; không báo xanh giả |
| E7 | **FX-CLIMB-01** | Gá tích hợp cột–tời–móc | Duỗi → khóa → móc → nhả chốt → nâng → mất điện vẫn giữ → hạ → thu cột; trượt giữ ≤2 mm trong 60 giây |

**CP-LATCH-01 chỉ là ma trận rãnh giả định để thử nguyên lý. Nó không phải tiết diện xà thật.** Chưa đo xà Đất thì chưa chốt móc.

## 4. Chỉ in/gia công chi tiết thật theo cổng

1. Chọn một cụm.
2. Kiểm coupon của mọi chỗ nối trong cụm đã **Đạt** chưa.
3. Kiểm lỗ nối đã đo đồ thật chưa.
4. In/gia công **một bộ thử** của cụm đó.
5. Cân từng chi tiết quan trọng, ghi khối lượng thật.
6. Lắp thử cụm trên bàn, quay tay trước, cấp điện sau.
7. Cụm đạt mới chuyển sang cụm tiếp theo.

**Không in toàn bộ 160 vị trí/10 mặt in chỉ vì bản bố trí mặt in đã xếp vừa.** Bản bố trí đó là bản chuẩn bị trên giấy, chưa qua máy cắt lớp và chưa in thật.

Thanh dài hơn khổ máy phải tự chế/tách nối theo hồ sơ. Không tự thu nhỏ chi tiết cho vừa máy.

## 5. Lắp cụm khung xe và bánh — chassis/drive

### Làm theo thứ tự

1. Lắp sườn trái/phải, sàn A08, thanh ngang và các khớp khung.
2. Kiểm khung vuông: đo hai đường chéo, xem hở khớp.
3. Lắp hốc động cơ lái M1/M2, trục, vòng bi và khớp nối.
4. Lắp hai bánh vàng Ø65 ở hai bên.
5. Lắp hai bánh cầu Ø25 phía trước **chỉ sau khi CP-CAS và số đo đế bánh đạt**.
6. Lắp khay pin thấp giữa xe. Chưa cắm pin khi đang lắp cơ khí.
7. Quay tay từng bánh, đẩy xe trên mặt phẳng.

### Kiểm tra trước khi qua cụm khác

- [ ] Bốn điểm chạm sàn cùng lúc, xe không cập kênh.
- [ ] Bánh quay trơn, không cọ khung/dây.
- [ ] Khung không xoắn rõ khi nhấc nhẹ một góc.
- [ ] Vít không chạm bánh, trục không rơ quá mức.
- [ ] Sàn A08 không nứt/võng khi đặt pin thử.

**FAIL thì dừng:** bánh không chạm sàn, khung lệch, hốc TT lỏng, sàn nứt, bánh cầu chưa có số đo đế. Không kê giấy/foam tạm rồi coi là đạt.

## 6. Lắp cụm băng thu bóng — intake

### Làm theo thứ tự

1. Lắp má băng trái/phải và các gối trục.
2. Lắp trục băng, puly 20T, động cơ M3 và puly 48T.
3. Lắp đai GT2 190 mm, chỉnh khoảng tâm trong rãnh 58,9–61,9 mm. Mốc thiết kế là 60,34 mm.
4. Lắp đai thu bóng, 8 cánh gạt cùng pha và các kẹp cánh PADCL1–PADCL8.
5. Lắp con lăn hút bóng, bánh răng đảo, lược và má chuyển tiếp.
6. Quay tay toàn bộ băng trước khi cấp điện.
7. Cấp điện thử không bóng, rồi thử từng bóng, sau đó mới thử nhiều bóng.

### Kiểm tra

- [ ] Đai không leo puly, không cọ má.
- [ ] Cánh gạt không chạm mạch, dây, khay pin hay khung.
- [ ] Bóng đi lên đều, không nhảy ra, không kẹt ở miệng hút.
- [ ] Thu 8 bóng: ghi thời gian từng lượt. Mục tiêu thử: trung vị ≤13 giây, P90 ≤18 giây.
- [ ] Tốc độ băng có tải/pin thấp đạt cổng CP-M3A.
- [ ] Động cơ không nóng bất thường, mạch không tự khởi động lại.

**FAIL thì dừng:** kẹt lặp lại, đai nhảy răng, cánh gạt cọ, bóng bị ép vỡ/bật ra, tốc độ có tải dưới 0,20 m/s. Không tăng tốc thêm để “bù” khi đang kẹt.

## 7. Lắp khay chứa và máng xả — hopper/chute

### Làm theo thứ tự

1. Lắp khay chứa 8 bóng H01–H04 và phễu dẫn.
2. Lắp máng CH0–CH3.
3. Lắp servo S1 MG996R, trục đỡ và tay/máng chuyển.
4. Lắp servo S3 SG90, cam, thanh nối, hai ngón cửa thả.
5. Chỉnh khe sáng cửa thả quanh mốc 45 mm theo coupon CP-S3.
6. Thử không điện bằng tay: cửa mở/đóng, ngón không cọ máng.
7. Cấp điện, thử 1 bóng, 4 bóng, rồi 8 bóng.

### Kiểm tra

- [ ] Bóng không tự lăn ra khi xe đứng yên và khi đẩy nhẹ.
- [ ] Mỗi lệnh thả đúng 1 bóng.
- [ ] Không ra 2 bóng, không kẹt bóng ở cửa.
- [ ] S1/S3 không bị ép cứng ở cuối hành trình.
- [ ] Bóng ra đúng hướng máng, không bật ngược vào khay.

**FAIL thì dừng:** ra 2 bóng, kẹt, servo kêu/ nóng do bị chặn, máng lệch làm bóng chạm thành. Không mài rộng cửa tùy ý khi chưa ghi số đo.

## 8. Lắp cụm cờ — flag

### Làm theo thứ tự

1. Chỉ lắp F01 sau khi **CP-F01 đạt**.
2. Nối hai nửa cột cờ tại miếng nối giữa, kiểm thẳng cột.
3. Lắp chân cột, thanh đỡ giữa, tay cờ F02 và kẹp F03.
4. Lắp servo S4 MG996R cho tay cờ và S2 SG90 cho kẹp.
5. Thử kẹp cờ thật: kẹp, lắc nhẹ, mở, đóng lại.
6. Thử tay cờ đưa cờ tới vị trí cắm trên mô hình/gá trước.

### Kiểm tra

- [ ] Cột cờ thẳng, mối nối không lỏng.
- [ ] Kẹp giữ cờ khi lắc nhẹ, mở ra được bằng servo.
- [ ] Tay cờ không cọ băng, máng, cột leo.
- [ ] Mất điện không làm cờ rơi ngay trong thử kẹp CP-JAW.
- [ ] Đầu cờ vào đúng lỗ mô hình, không phải dùng tay đẩy thêm.

**FAIL thì dừng:** cột võng/lỏng, kẹp trượt, servo bị chặn, cờ lệch lỗ. Chưa đo lỗ cắm cờ thật thì chưa kết luận cắm cờ đạt.

## 9. Lắp cụm cột leo, tời và móc — climb

> Đây là cụm nguy hiểm nhất. **Chỉ thử trên gá có đỡ an toàn. Không treo robot thật khi chưa qua FX-CLIMB-01. Không đứng dưới tải treo. Không treo trên người.**

### Làm theo thứ tự

1. Lắp chân cột C03L/R vào khung chỉ sau khi **CP-C03 đạt** và cân đủ thân + miếng nhôm.
2. Lắp ống cột dưới C01 và ống cột trên C02, bộ dẫn hướng và chốt ngắn PINL/PINR.
3. Lắp móc C05, hai ngón khóa C07/C07R, lò xo và chỉ thị khóa.
4. Lắp động cơ tời M4, truyền động 24:72, tang nâng DR1 và tang duỗi đồng trục.
5. Luồn cáp nâng và cáp duỗi đúng chiều quấn ngược. Đánh dấu chiều cáp bằng băng dính màu trước khi thử.
6. Lắp cóc, bánh cóc RATCH1, phanh hạ và cam S5.
7. Lắp dây kéo chốt kiểu Bowden và trống kéo chốt của S5.
8. Quay tay chậm toàn bộ hành trình trên gá.

### Trình tự thử bắt buộc trên gá

1. **Duỗi cột:** chốt được rút, cột duỗi hết, chốt snap vào lỗ duỗi.
2. **Khóa cột:** chỉ thị đúng, kéo thử nhẹ không tụt.
3. **Móc xà thử:** ngón khóa đóng dưới xà, chỉ thị xanh thật.
4. **Căng cáp:** căng vừa đủ, chưa nâng.
5. **Nhả chốt nâng:** S5 kéo chốt ra trước khi nâng khung.
6. **Nâng:** nâng chậm, xem cáp có leo lớp/cọ vành không.
7. **Mất điện:** cắt điện trên gá, tải phải được cóc/phanh/latch giữ, không tụt quá cổng thử.
8. **Hạ có kiểm soát:** hạ chậm, không rơi tự do.
9. **Thu cột:** tháo tải, nhả móc, rút chốt, thu cột, chốt snap ở vị trí gập.

### Kiểm tra

- [ ] Chưa xanh khóa móc thì không căng/nâng.
- [ ] Chốt hai bên cùng rút, cùng snap, không báo xanh giả.
- [ ] Cáp không chéo lớp, không cọ vành tang, không tuột neo.
- [ ] Cóc ăn răng rõ, mất điện vẫn giữ.
- [ ] Hạ được chậm, không giật/rơi.
- [ ] Cột không kẹt, không rơ ngang quá mức.

**FAIL thì dừng ngay:** báo xanh giả, chốt một bên không rút, cáp leo lớp, cóc trượt, mất điện tụt, móc mở khi có tải, cột kẹt. Không thử lại với robot thật để “xem sao”.

**TRAVERSE/Nước đang khóa cứng** vì chưa có truyền động dọc xà được chứng minh. Kế hoạch chính là leo Đất. Không tự mở tính năng Nước.

## 10. Lắp điện và điều khiển

### Làm theo thứ tự

1. Lắp khay mạch TB1, mạch ThingBot TB2, đầu thu PS2 RX1 và công tắc SW1 sau khi đo mạch/đầu nối thật.
2. Đi dây theo nhãn từng động cơ/servo. Dây cách bộ phận chuyển động ít nhất 5 mm, không bị cánh gạt/cáp kéo.
3. Kiểm cực pin, công tắc và đầu nối trước khi cắm pin.
4. Đo điện áp nguồn servo trước khi cắm servo.
5. Cắm từng servo một, thử hành trình nhỏ, rồi mới cắm tiếp.
6. Thử từng động cơ TT riêng, kiểm chiều quay.
7. Thử mất tín hiệu PS2: xe phải dừng an toàn, không tự chạy lại khi có tín hiệu nếu chưa làm đúng trình tự khôi phục.

### Kiểm tra

- [ ] Đúng 1 mạch ThingBot, 1 bộ PS2, 2 viên 18650.
- [ ] Đúng 4 động cơ TT và 5 servo theo cấu hình: S1/S4/S5 MG996R, S2/S3 SG90.
- [ ] Không tự thêm UBEC, mạch lái rời, tụ điện hay servo MG90S khi chưa có xác nhận luật.
- [ ] Công tắc tắt được nhanh bằng tay, không bị bánh/cánh gạt che.
- [ ] Dây không cọ đai, cánh gạt, cáp tời, cột leo.
- [ ] Mạch không tự khởi động lại khi nhiều động cơ/servo chạy.

**FAIL thì dừng:** nóng dây/đầu nối, sụt áp, mạch tự khởi động lại, servo giật, mất PS2 mà xe còn chạy. Tắt nguồn trước khi sửa dây.

## 11. Kiểm tra toàn xe sau khi lắp

Chỉ làm khi từng cụm đã đạt trên bàn/gá.

1. Cân toàn xe không bóng và có 8 bóng. Ghi rõ cân nào, sai số bao nhiêu.
2. Cân 4 điểm khi khay 0 bóng và 8 bóng. Tải hai bánh cầu mục tiêu **28–30%** tổng tải, ghi riêng trái/phải.
3. Đo bao hình gập: mốc mẫu số **290 × 454 × 290,82 mm**. Chiều rộng không vượt 300 mm.
4. Đẩy xe, quay trái/phải, tiến/lùi chậm.
5. Thu bóng, chứa bóng, thả từng bóng.
6. Cắm cờ trên mô hình/gá.
7. Leo Đất trên gá/xà thử an toàn.
8. Thử mất PS2 và tắt nguồn khẩn.
9. Ghi video hai góc và nhật ký từng lượt thử.

Số khối lượng mẫu số **2.364,73 g** là số ước tính khi các mẫu giảm khối lượng đều đạt, **chưa cân xe thật**. Nếu mẫu giảm khối lượng chưa đạt, không được dùng số này để nói xe nhẹ đạt. Trước giảm khối lượng, mẫu số là **2.414,73 g**, vượt mốc 2.400 g.

Tải bánh cầu ước tính **29,04% khi 0 bóng / 29,17% khi 8 bóng** cũng là số trên giấy. Chỉ cân 4 điểm thật mới kết luận được.

## 12. Bảng dừng nhanh

| Thấy hiện tượng | Việc phải làm |
|---|---|
| Coupon nứt, lỏng, kẹt, cong | **Dừng cụm đó.** Không in chi tiết thật của chỗ nối đó |
| Chưa đo kit/xà/bóng/mạch | **BLOCKED.** Đo trước, không đoán số |
| Băng kẹt lặp lại hoặc ra 2 bóng | **Dừng băng/máng.** Sửa rồi thử lại từ ít bóng |
| Mạch tự khởi động lại, dây nóng | **Tắt nguồn.** Kiểm điện trước khi chạy tiếp |
| Báo xanh giả, chốt không snap | **Dừng leo.** Không căng cáp, không nâng |
| Mất điện mà tải tụt | **Dừng leo.** Sửa cóc/phanh/latch trên gá |
| Khối lượng/caster chỉ có số ước tính | **Chưa kết luận đạt.** Cân thật |
| Chưa có luật gốc/phiếu kiểm tra | **Chưa kết luận đúng luật/sẵn sàng thi** |

## 13. Hồ sơ đi kèm cần mở khi làm

Trong gói partial-15:

- `PRINT/COUPON_PLAN.md` — thứ tự và tiêu chí coupon.
- `PRINT/COUPONS/` — 10 coupon giao diện cơ bản.
- `PRINT/COUPONS_OFFSET/` — 9 coupon giảm khối lượng.
- `PRINT/COUPONS_CLIMB/` — 7 coupon leo.
- `PRINT/COUPON-FIXTURE-BENCH-LEO-V3.csv` — cổng thử leo.
- `PRINT/INSERT_DRAWINGS/` — bản vẽ miếng phụ/insert và cổng coupon của chúng.
- `PRINT/BED_LAYOUT_256_PRINT_ONLY_160.csv` — bố trí mặt in chuẩn bị, **không phải lệnh in toàn xe**.
- `CAD/part_map.csv` — danh sách 307 chi tiết, vật liệu, đường chế tạo và cổng coupon.
- `CONTROL/SO-DO-DIEU-KHIEN-1-TRANG.md` — sơ đồ điều khiển một trang.
- `CONTROL/TRINH-TU-LEO-V3.md` — trình tự leo chi tiết.

## 14. Kết luận cho đội

Partial-15 đã có đủ hồ sơ để **bắt đầu đo đồ thật và làm coupon theo thứ tự**. Nó chưa đủ bằng chứng để in toàn xe, lắp hoàn chỉnh không kiểm tra, treo robot thật hay đi thi.

Việc tiếp theo đúng thứ tự:

1. Đo kit, bóng, mạch, bánh cầu và xà.
2. Làm **CP-SHELL + CP-A08 + CP-F01**, cân và thử độ cứng/mối nối.
3. Làm coupon giao diện theo Đợt B–E.
4. Chỉ in/gia công cụm nào có coupon đạt.
5. Lắp từng cụm, kiểm từng cụm, FAIL là dừng.
6. Cân toàn xe, cân 4 điểm, thử điện/PS2, thử leo trên gá.
7. Chỉ sau các cổng trên mới bàn tới nguyên mẫu chạy sân và thi thử.
