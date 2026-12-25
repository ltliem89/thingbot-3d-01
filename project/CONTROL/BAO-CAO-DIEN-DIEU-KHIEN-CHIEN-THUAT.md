> **Cập nhật partial-11 staging:** M3 đã đổi 48:20, tốc độ băng giấy 0,226 m/s; các số 36:20/0,169 trong báo cáo dưới là lịch sử partial-10. Bench điện M3 48:20 tải/pin thấp/dòng/kẹt vẫn BLOCKED.

> **Đợt 4 (25/12/2026):** số hiện hành M3 48:20/0,226 m/s giấy, không Pause thi đấu (sơ đồ PS2 v2). Mọi số 36:20/0,169/Pause TBD dưới đây là **lịch sử partial-10**, không dùng làm hiện hành.

# ThingBot HG-1 — Điện / điều khiển / chiến thuật sprint 5 giờ

**Thời điểm:** 25/12/2026, sprint hạn 16:05.  
**Phạm vi:** partial-10 hiện hành và phương án A M3 trên giấy; tối ưu thu/thả, dễ điều khiển, chiến thuật 2 vòng + cờ + leo Đất.  
**Nhãn:** PARTIAL/DRAFT — SIM_UNCALIBRATED. Không ghi đè release, không tự duyệt, không khẳng định hợp lệ thi/READY_TO_PRINT/READY_TO_COMPETE.  
**Giới hạn cứng giữ nguyên:** 1 ThingBot, 1 PS2, đúng 2×18650, 4 TT, 5 servo (S1/S4/S5 MG996R; S2/S3 SG90). Không thêm UBEC/driver/tụ/MG90S/cảm biến khi chưa có BTC xác nhận.

## 1. Kết luận điều hành

- **PASS-SO:** kiến trúc trạng thái, khóa climb/lift, macro S3 khóa M3, xung đảo R2 tự cắt, mất PS2 neutral và không tự chạy lại đã có trong CONTROL và test số 52/52.
- **FAIL:** M3 hiện tại **0,169 m/s**, dưới tối thiểu 0,20 và mục tiêu có tải trung vị ≥0,22 m/s. Phương án A giấy 0,211–0,228 m/s chỉ là ứng viên; đầu dưới chưa đạt mục tiêu 0,22 và chưa bench mô-men/dòng/kẹt.
- **BLOCKED:** dòng/rail/sụt áp/reset/nhiệt ThingBot, pinmap/pulse/duty map, góc servo thật, thời gian mở S3, độ trễ/hành vi receiver PS2, Luật V4/phiếu 24 mục, đo kit/sân/xà/rãnh và bench nguyên mẫu.
- **Một việc gỡ chặn duy nhất:** chốt sơ đồ chấp hành/nút bấm/recovery một trang cho DEPLOY→LATCH→LIFT→TRAVERSE→hạ→abort, rồi bench có giám sát trên đúng kit thật theo sơ đồ đó để đo điện áp/dòng/reset và M3 có tải 8 bóng/pin thấp. Bench trước khi chốt sơ đồ sẽ đo một hệ điều khiển chưa lái trọn được.

## 2. Bằng chứng đã đọc và kiểm tra đã chạy

Đã đối chiếu kế hoạch sprint 5 giờ, `CONTROL/ps2_mapping.md`, `CONTROL/state_machine.md`, `CONTROL/pinmap_verified.json`, `CONTROL/wiring/WIRING.md`, firmware giả mã, `SIM/parameters.json`, `QA/release_report.md`, bảng thông số partial-10 và sổ phê duyệt/tồn đọng R2.

Chạy lại test hiện có trên bản sao tạm để không ghi đè release:

```text
node SIM/tests/run_tests.mjs
TOTAL pass=52 fail=0
```

Các test liên quan trực tiếp: E-03/E-03b mất link >150 ms neutral và dừng; E-04 hết 180 s END_HOLD; E-05 không start trước 10 s arm; NV6-03 chưa đóng cóc thì không nâng; NV6-04 mất điện cóc/móc/kẹp giữ, cấp lại cần neutral; NV6-05 nối lại PS2 cần neutral; NV6-06 Pause giữ macro; NV6-07 mất PS2 khi treo không tụt; NV6-02 xác nhận M3 0,169 FAIL mục tiêu 0,20. Đây là PASS logic/kinematics trong mô phỏng chưa hiệu chỉnh, không phải PASS phần cứng.

## 3. Số công bố, số model và số chưa biết

### 3.1. Số công bố trong hồ sơ

- ThingBot ESP32-C3 Core+Shield: nguồn vào **5–9 V**; servo nhãn **GND–5 V–S1..S5**; receiver PS2 **3,3 V**. Dòng tối đa rail servo/cổng motor chưa công bố trong hồ sơ.
- ThingBlock 0.6+: M1 lái trái, M2 lái phải, M3 hút, M4 nâng, S1–S5. Port/GPIO/pulse thật vẫn `null`.
- TT vàng 1:120: **83 rpm tại 5 V**, thân 70×22×18 mm, trục dẹt Ø5,4; thiết kế **≤6 V**, không giả định chịu trực tiếp 8,4 V của 2S đầy.
- MG996R: 40,7×19,7×42,9 mm, 55 g, mô-men công bố 9,4 kg·cm tại 4,8 V và 11 kg·cm tại 6 V; hành trình thiết kế 120°. S1 dùng khoảng 111,7°, S4 97,5°, S5 60°.
- SG90 S2/S3: hồ sơ chưa có thông số kit/dòng/mô-men đủ tin cậy.

### 3.2. Số model/tính toán

- Khối lượng ước 2.373,65 g; CG −4,9/138,3/−25,6 mm; caster ước 28,27% khay 0 và 28,40% khay 8. Chưa cân thật.
- Bánh Ø65 với TT 83 rpm/5 V cho tốc độ không tải lý tưởng **0,282 m/s**. Tốc độ có tải, sụt áp và độ bám chưa đo; không dùng 0,282 làm tốc độ thi.
- M3 hiện tại tăng tốc 36:20: băng 149 rpm, **0,169 m/s**; test TR-04 tính mô-men băng khoảng 0,47 kg·cm và lực tại tâm cánh khoảng 2,2 N theo giả định mô-men TT 1,0 kg·cm/hiệu suất 0,85. Đây là sàng lọc, không phải đo.
- Phương án A giấy 0,211–0,228 m/s; giá trị đại diện 0,222 m/s. Với pitch cánh 64 mm, tần suất cánh lý tưởng tăng từ 2,64 lên 3,47 cánh/s; thời gian một bóng đi hết đường 482 mm giảm từ 2,85 xuống 2,17 s nếu không trượt/kẹt. Thu 8 bóng thực tế vẫn bị chi phối bởi lái tới bóng, bóng vào miệng, trượt, kẹt và hàng chờ; không suy trực tiếp thành thời gian thu.
- Tời model 7,2 mm/s; nâng 80 mm mất khoảng 11,1 s trong test kinematics. Chưa phải tốc độ nâng toàn xe thật.
- Công tắc ≥10 A chỉ là mục tiêu chọn linh kiện trong PD-17, chưa chứng minh công tắc thật đạt định mức.

### 3.3. Không được bịa

Không cộng dòng định mức TT/MG996R/SG90 từ trí nhớ, không đưa tổng ampere, không chốt ngưỡng sụt áp/reset và không chốt duty cap bằng số khi rail/cổng/duty map chưa đo. Công thức bench phải dùng là:

```text
I_total(mode,t) = I_logic+RX(t) + Σ I_TT(mode,t) + Σ I_servo(mode,t)
ΔV_pack+loom(t) ≈ I_total(t) × R_pack+holder+switch+loom
```

Cả `I_*`, `R_*`, ngưỡng brownout/reset và giới hạn rail đều BLOCKED cho tới bench/tài liệu chính thức.

## 4. Bảng tải/dòng/sụt áp/reset theo mode

| Mode | Actuator chạy/giữ đồng thời | Rủi ro chính | Khóa/giảm đỉnh đề xuất | Phán quyết |
|---|---|---|---|---|
| BOOT/ARMED | Logic + receiver; TT neutral; servo không quét | Đỉnh cấp nguồn, pulse servo ban đầu, servo giữ vị trí cũ | Không quét servo; arm chỉ khi cần neutral; ghi reset/brownout | BLOCKED |
| Lái RUN | M1+M2; S1/S2/S3/S4 giữ vị trí | Khởi động/quay tại chỗ/đảo chiều; caster scrub; servo giữ dòng | Ramp a≤0,75 m/s², jerk≤5 m/s³; đảo chiều qua 0 + dwell 50 ms; bão hòa chung hai bánh | BLOCKED |
| Lái + thu | M1+M2+M3; servo giữ | Mode nặng thường xuyên nhất; M3 kẹt kéo rail, TT chậm, reset/rớt PS2 | Cho phép vì cần công suất thu, nhưng ramp lệch pha; trần tốc độ lái khi R1 theo bench; không servo lớn di chuyển cùng lúc | BLOCKED, rủi ro cao |
| Đảo M3 R2 | M3 đảo xung ≤0,3 s; lái có thể còn chạy | Plugging/đỉnh dòng, chưa dwell và chưa giới hạn xung liên tiếp | Dừng M3 → dwell → đảo duty bench → dwell → thu; giới hạn số xung/cooldown; ưu tiên xe dừng/chậm | FAIL bảo vệ hiện tại |
| Đổi preset S1 | MG996R S1 mang máng; có thể cùng lái/thu | Servo lớn khởi động trên rail 5 V chưa rõ định mức; máng va/bóng xô | Token servo duy nhất; tạm dừng M3 hoặc hạ trần lái khi S1 chạy; rate-limit S1; chỉ macro khi S1 đã settle | BLOCKED, rủi ro cao |
| Macro S3 | SG90 S3; M3 khóa; lái nên dừng | Mở sai thời gian gây 0/2 bóng; xe rung làm bóng kẹt pocket | Xe dừng hẳn mặc định; M3 off; S1 settle; một nhấn một chu trình; lockout tới khi S3 đóng xác nhận bằng thời gian bench | PASS-SO interlock, BLOCKED bench |
| Cờ S4/S2 | MG996R S4 + SG90 S2; có thể cùng lái/thu | S4 giữ tay 230 mm dòng liên tục; S1+S4 cùng khởi động | S4 và S2 tuần tự; không S1 đồng thời; detent/cữ cơ giảm dòng giữ; timeout chống ghì hard-stop | BLOCKED, rủi ro cao |
| CLIMB_PREP/DEPLOY/LATCH | M1–M3 khóa; M4 chưa nâng; S5 di chuyển | S5 ghì cam/cóc kẹt; xác nhận khóa chỉ bằng quan sát | Chỉ S5; timeout lệnh; không M4 nếu móc/cóc chưa xác nhận | PASS-SO cách ly, BLOCKED dòng |
| LIFT | M4 nâng toàn xe; M1–M3 neutral; servo giữ | Tải đơn lẻ nặng/dài; sụt áp làm M4 yếu/reset/rớt PS2 | M4 một mình; ramp/trần duty/thời gian liên tục theo bench; cóc cơ giữ tải, S5 không giữ | BLOCKED, rủi ro cao |
| Hạ tời | M4 đảo có khóa/support | Hạ tải treo, nhiệt/dòng, mở cóc sai thời điểm | Chỉ khi support/khóa xác nhận; ramp/duty cap riêng; qua 0 + dwell | BLOCKED |
| Mất PS2/reset/END_HOLD | TT neutral; servo giữ lệnh cuối; khóa cơ giữ | Servo ghì tải nóng; reset mất điều khiển; tự chạy lại nguy hiểm | Neutral 4 TT, hủy macro, không thả mù; nối lại cần frame neutral + Start arm | PASS-SO logic, BLOCKED phần cứng |

### Ngân sách đồng thời đề xuất cho firmware

1. **Token servo:** trong RUN chỉ một servo di chuyển tại một thời điểm. Ưu tiên S3 macro > S1 preset > S2 kẹp > S4 tay cờ; lệnh thấp hơn bị bỏ hoặc chờ ngắn, không xếp hàng dài gây chuyển động bất ngờ.
2. **Ưu tiên thu:** M1+M2+M3 được chạy đồng thời để giữ công suất, nhưng S1/S4 di chuyển thì M3 tạm dừng hoặc lái bị hạ trần theo số bench. Không chốt trần duty trước bench.
3. **Khởi động lệch pha:** không bắt đầu hai actuator lớn trong cùng chu kỳ điều khiển; ramp M1/M2/M3/M4 và rate-limit servo.
4. **Chống kẹt M3:** R2 không đảo trực tiếp từ đang chạy. Chu trình bắt buộc dừng–dwell–đảo ≤0,3 s–dwell–thu; giới hạn xung liên tiếp và cooldown theo dòng/nhiệt bench.
5. **Timeout chống ghì:** S1/S4/S5 chỉ di chuyển trong cửa sổ bench; hết cửa sổ thì dừng lệnh tiến thêm, giữ vị trí an toàn, báo lỗi cho lái bằng hành vi khóa macro/chuyển trạng thái. Không tự quét servo.
6. **Giảm dòng giữ bằng cơ khí:** S3 lò xo đóng, S2 lò xo/over-center, S5 cam không giữ tải, cóc/ratchet giữ tời, cữ/detent cho S1/S4 nếu cơ khí cho phép. Không dựa servo giữ tải treo.
7. **M4 riêng:** ramp, trần duty nâng/hạ, giới hạn thời gian liên tục/cooldown lấy từ bench; M1–M3 khóa cứng trong climb/lift.

Các khóa trên giảm đỉnh đồng thời nhưng không cứu được trường hợp một MG996R hoặc M4 đơn lẻ đã làm rail sụp. Khi đó phải hỏi BTC/đổi linh kiện hợp lệ, không tự thêm UBEC/tụ/driver.

## 5. Macro PS2 dễ điều khiển và công suất cao

Giữ gán nút hiện hành để học sinh không phải học lại: cần trái lái, R1 thu, R2 đảo chống kẹt, D-pad Lên/Xuống preset S1, ○ macro một bóng, L1/L2 tay cờ, □ kẹp cờ, D-pad Trái/Phải S5 trong climb, △/× tời, Start arm, Select chuyển giai đoạn.

### 5.1. Lái và thu

- Vùng chết cần 0,12, rescale tuyến tính; đường cong lũy thừa nhẹ ở vùng giữa để căn miệng hút chính xác, cuối hành trình vẫn đạt tốc độ tối đa bench cho phép.
- Trần tiến thiết kế 0,28 m/s không tải 5 V, lùi 0,18 m/s; trần thật phải hạ theo tốc độ có tải/sụt áp/va chạm đo được. Không ép 0,28 khi pin thấp.
- Khi giữ R1, tự áp **collect profile**: trần lái thấp hơn trần chạy trống và giới hạn quay để miệng hút quét bóng ổn định. Giá trị số chốt sau bench thu; mục tiêu là thu 8 bóng trung vị ≤13 s/P90≤18 s, không phải tốc độ xe tối đa.
- R1 giữ để thu; nhả R1 M3 dừng có ramp ngắn. R2 chỉ một xung đảo sau dwell, giữ nút không kéo dài xung.
- Không dùng RX/RY strafe. Quay tại chỗ bằng chênh tốc M1/M2, bão hòa chung hai bên để giữ hướng lệnh.

### 5.2. Xả bóng

- D-pad chọn preset theo nấc, mỗi nhấn một nấc, không quét khi giữ. Điểm dừng model cam/R1 116 mm, R2 174 mm, R3 181 mm; phải hiệu chuẩn trên rãnh thật.
- Cho phép chọn preset S1 trong lúc lái tới núi để tiết kiệm thời gian, nhưng token servo buộc M3 tạm dừng/hạ tải và macro ○ chỉ mở khi xe dừng, S1 settle, S3 đóng, R2 không chạy.
- ○ là macro đúng một bóng: kiểm interlock → S3 escapement mở theo thời gian bench → đóng → lockout. Giữ ○ không tự lặp; muốn bóng tiếp theo phải nhả và nhấn lại. Điều này tránh xả thừa và giúp lái đếm bóng.
- Mục tiêu bench chu trình S3 phải đủ nhanh để 8 bóng không ăn hết ngân sách vòng, nhưng không chốt mili-giây trước khi đo pocket/bóng thật. Cổng chất lượng tối thiểu ≥95/100 đúng một bóng, không kẹt dây chuyền/double-feed; mục tiêu cạnh tranh nên cao hơn nếu bench cho phép.

### 5.3. Cờ và leo

- L1/L2 điều S4 theo rate-limit và hard-stop mềm; □ toggle S2 có chống dội. S4/S2 không chạy cùng S1; khi mang cờ, □ không tự mở ngoài lệnh rõ ràng.
- Select vào CLIMB_PREP chỉ khi M1–M3 zero, S1 stow, S3 đóng, S4/S2 an toàn và xe đúng vị trí xà.
- D-pad Trái/Phải S5 chỉ trong DEPLOY/LATCH. LIFT chỉ khi móc khóa và cóc đã đóng; △ giữ để nâng, nhả là M4 dừng và khóa cơ giữ. × hạ chỉ khi khóa/support xác nhận.
- TRAVERSE/Nước không mở bằng firmware cho tới khi cơ cấu dọc xà và lặp lại thật đạt cổng; mặc định kế hoạch Đất.

## 6. Interlock S1/S3/S5 và failsafe

### S1–S3

- S1 đang chuyển preset: khóa ○, khóa R2, không mở S3.
- S3 đang mở/macro chạy: khóa R1/R2, khóa đổi preset S1, khóa lái nhanh; mặc định yêu cầu xe dừng.
- S3 chưa đóng xác nhận: không thu tiếp, không đổi preset, không vào climb.
- Mất PS2/reset giữa macro: hủy macro, không mở thêm; S3 lò xo đóng là mặc định cơ khí cần bench chứng minh. Cấp lại không tự tiếp tục macro.
- Pause giữa macro: đóng băng trạng thái, không thả bóng/cờ/tải; resume chỉ tiếp tục đúng bước nếu trạng thái còn xác nhận, nếu không thì hủy macro và yêu cầu S3 đóng.

### S5–M4

- S5 chỉ gạt cam/cóc, không giữ tải. M4 chỉ nâng khi móc khóa + cóc đóng.
- Mở cóc khi đang treo chỉ khi có support xác nhận; ngoài điều kiện đó lệnh bị bỏ.
- Mất PS2/mất điện khi treo: M4 neutral, cóc/móc giữ thụ động, servo không thả mù.
- Cấp điện/nối PS2 lại: BOOT_NEUTRAL, frame neutral, Start arm lại; không tự nâng/hạ/tiếp tục macro.

### Mất PS2 và hết giờ

- Timeout thiết kế >150 ms, mục tiêu dừng ≤200 ms. Neutral cả 4 TT ngay, không ramp; hủy macro; servo giữ lệnh cuối; khóa cơ giữ tải.
- Receiver behavior khi mất sóng chưa đo: nếu receiver giữ lệnh cuối lâu hơn timeout firmware hoặc tự xuất xung lạ, FAIL bench và phải sửa cấu hình/firmware hợp lệ.
- Hết 180 s: cắt lệnh 4 TT, không hoàn thành macro bằng chuyển động mới, END_HOLD và giữ 5 s. Mốc tính giờ/10 s arm vẫn chờ Luật V4/BTC.

## 7. Chiến thuật 2 vòng + cờ + leo Đất

### 7.1. Ngưỡng chấp nhận

- Thu 8 bóng: trung vị **≤13 s**, P90 **≤18 s** cho toàn đoạn bóng đầu vào miệng tới bóng thứ tám vào khay.
- A: 2 vòng chất lượng + cờ + leo Đất; vòng đầy P90 **≤60 s/vòng**, trung vị **≤55 s**; tổng P90 **≤165 s**; cờ Đất **≤115 s**, móc **≤133 s**.
- B: vòng 2 rút gọn xanh-3, hoàn thành không can thiệp **≥19/20**, P90 vòng 2 **≤50 s**, tổng vẫn ≤165 s và cờ/móc Đất đạt.
- Vòng đầy P90 **61–62 s**: B tạm, cấm Nước, không giữ A cạnh tranh; chỉ quay lại A khi khối xác nhận riêng đạt P90≤60/trung vị≤55 và các cổng lặp lại/va chạm đạt.
- Vòng đầy P90 **≥63 s**: chuyển B. Nếu B cũng không đạt tổng/cờ/móc/lặp lại thì dừng sửa, không ép tốc độ.
- Nước chỉ mở khi cờ ≤102 s, móc ≤120 s, tổng ≤165 s, leo Nước lặp lại tối thiểu ≥17/20 và ưu tiên ≥18/20, không can thiệp/lỗi an toàn. Thiếu một điều kiện là khóa C/Đất và cấm Nước.

### 7.2. Timeline lái

- **0–45 s:** vòng 1 thu đủ 8, ưu tiên giữ 3 xanh cho rãnh; xả đúng màu/rãnh, không đuổi bóng xa làm vỡ nhịp.
- **45–60 s:** nếu chưa được nửa vòng, đổi tuyến/bỏ mục tiêu xa; bảo vệ thời gian vòng 2 và cờ.
- **60–70 s:** ngừng đuổi cam xa; chỉ lấy bóng nằm trên đường về núi.
- **70–80 s:** chỉ bóng cuối đã ở miệng hút mới lấy; **80 s dừng thu/hủy vòng 2** nếu chưa đủ điều kiện.
- **90 s:** nếu chưa ở núi, xả phần Fire còn lại theo kế hoạch an toàn, chuyển sang cờ.
- **102 s:** mốc cờ Nước; quá mốc này không mở Nước.
- **115 s:** mốc cờ Đất cạnh tranh.
- **120 s:** cứu Đất bắt đầu cắm cờ hoặc Nước bắt đầu móc nếu đã đủ cổng Nước; không dùng mốc cứu làm kế hoạch chính.
- **128 s:** chưa cắm được cờ thì bỏ cờ, leo Đất.
- **133 s:** mốc móc Đất cạnh tranh.
- **139 s:** mốc móc cứu, dự trữ thấp.
- **150 s:** chưa khóa chắc thì không thử móc mới.
- **165 s:** tổng P90 cạnh tranh; **175–185 s:** giữ yên, không lệnh mới.

### 7.3. Cách tạo ưu thế mà không đánh đổi độ tin cậy

- Ưu thế thu bóng đến từ M3 đạt ≥0,22 m/s có tải + collect profile + tuyến bóng ngắn, không chỉ tăng tỉ số truyền. Nếu A làm kẹt/dòng/reset tăng thì quay lại cấu hình ổn định và dùng B.
- Ưu thế xả đến từ preset S1 chọn sẵn khi lái tới núi + macro ○ một bóng không double-feed. Không vừa chạy nhanh vừa xả cho tới khi bench chứng minh.
- Ưu thế di chuyển đến từ caster 29±1%, CG thấp, ramp không trượt và tuyến ít quay tại chỗ. Tốc độ không tải 0,282 m/s không phải lợi thế nếu pin thấp/va chạm làm P90 xấu.
- Ưu thế trọng lượng chỉ tính khi cân thật ≤2.400 g và caster thật trong 28–30% ở khay 0/8. Giảm khối lượng không được làm yếu khung/khớp/khóa leo.

## 8. Mâu thuẫn tài liệu phải sửa trước khi đóng gói partial-11

1. **Điểm dừng S1 lệch nhau:** `ps2_mapping.md`/giả mã còn ghi cam/R1 96 mm, R2 165 mm, R3 176 mm; sổ phê duyệt/model partial-10 ghi 116/174/181 mm. Phải chọn một bộ số model hiện hành, ghi rõ chưa bench và cập nhật mọi CONTROL/SIM/QA liên quan.
2. **Trần tốc độ lệch nhau:** mapping ghi tiến 0,30/lùi 0,18 m/s; firmware README/giả mã ghi tiến 0,28 m/s và giả mã có chỗ lùi 0,20 m/s. Tốc độ không tải lý tưởng là 0,282 m/s tại 5 V, nên 0,30 không có căn cứ ở 5 V. Chốt một trần thiết kế và trần thật sau bench pin thấp.
3. **Nối lại PS2 chưa thống nhất:** state machine yêu cầu frame neutral + Start arm lại; test NV6-05 trong sim cho phép lái lại sau neutral mà không kiểm Start. Firmware thật phải theo quy tắc chặt hơn: neutral + Start, không tự tiếp tục.
4. **TRAVERSE/Nước chưa có điều khiển:** state machine có TRAVERSE nhưng mapping không gán nút/cơ cấu dọc xà rõ ràng. Vì vậy Nước bị khóa ở mức điều khiển, không chỉ chờ bench; kế hoạch chính là Đất.
5. **Pause chưa có nút:** giả mã/test có Pause nhưng mapping ghi nút TBD. Phải gán nút không xung đột hoặc bỏ Pause khỏi bản thi, tránh lái bấm nhầm.
6. **Tỉ số S4 lịch sử còn lẫn:** SIM transmission cũ có 20:36, model/sổ hiện hành dùng 20:30 và servo 97,5°. Gói partial-11 phải đánh dấu số cũ là lịch sử hoặc loại khỏi đường tính hiện hành.
7. **Xác nhận climb bằng Select còn mơ hồ:** cùng một nút dùng vào CLIMB_PREP và xác nhận DEPLOY/LATCH. Cần chống dội, điều kiện guard riêng từng bước và không cho một lần giữ nút đi qua nhiều trạng thái.
8. **DEPLOY/LATCH/LIFT/hạ/TRAVERSE chưa có sơ đồ chấp hành một trang:** chưa rõ cơ cấu nào vươn cột khi M4 khóa tới LIFT, S5 đóng chốt móc hay gạt cam cóc tang, ai nhả pawl/phanh khi hạ trong khi S5 bị khóa ở LIFT/TRAVERSE, và nút nào chạy dọc xà. Đây là FAIL điều khiển, không chỉ BLOCKED bench.
9. **Failsafe chưa có recovery/abort:** mất PS2 khi đang treo rồi nối lại về BOOT/ARMED/RUN sẽ khóa M4/S5 và xe treo chết; vào CLIMB_PREP sai vị trí cũng không có đường quay lại RUN trước LATCH. Cần khôi phục đúng trạng thái leo sau neutral + arm và abort có guard trước khi khóa tải.
10. **Macro/failsafe S3 còn hở:** mapping chưa khóa đủ R1/lái trong macro, S1 không có phản hồi vị trí thật, S1 có thể đổi preset khi pocket có bóng, và mất link giữa macro mà servo giữ lệnh cuối có thể giữ S3 mở. Firmware phải khóa M3/lái, đóng S3 bằng lò xo/lệnh an toàn khi còn điện và hủy macro.
11. **Cờ và căn chỉnh chưa có ngân sách thao tác:** S2/S4 chưa interlock/trình tự kẹp→nâng→cắm→mở→thu, chiều D-pad S5 đóng/mở cóc chưa chốt, chưa creep/phanh chủ động cho rãnh/lỗ cờ/xà. Khoảng cờ→móc chỉ 18 s ở cả Đất và Nước, trong khi tời model 7,2 mm/s nâng 80 mm đã khoảng 11,1 s; biên căn xà/đóng cóc rất mỏng.
12. **SIM/QA còn trộn lịch sử:** `parameters.json` chứa khối R3/partial-7 và `QA/release_report.md` chứa bảng số cũ bên dưới header partial-10. Gói partial-11 phải tách rõ hiện hành/lịch sử để đội không lấy nhầm tỉ số, K quay, khối lượng/caster hoặc kết quả test cũ.

Các mâu thuẫn trên là FAIL tài liệu/điều khiển cần sửa trong sprint, nhưng sửa xong vẫn chỉ PASS-SO cho tới bench phần cứng.

## 9. PASS / FAIL / BLOCKED

### PASS-SO

- Logic trạng thái/interlock/failsafe trong CONTROL và test số 52/52.
- Cách ly climb/lift, macro khóa M3, R2 tự cắt, boot không quét servo, mất PS2 neutral/không tự chạy lại.
- Chiến thuật A/B/C và ngưỡng thu/vòng/tổng đã khóa để bench, không hạ ngưỡng vì M3 FAIL.

### FAIL

- M3 hiện tại 0,169 m/s <0,20 tối thiểu và <0,22 mục tiêu trung vị có tải.
- R2 hiện tại chưa có dwell dừng trước đảo, chưa giới hạn duty/số xung/cooldown đủ chặt.
- RUN chưa có ngân sách đồng thời servo/TT; S1/S4/M3/lái có thể khởi động chồng nhau nếu lái bấm đồng thời.
- ARENA va chạm lịch sử 83,5/trận FAIL-SIM; không dùng điểm sim làm bằng chứng chiến thuật thật.
- Tài liệu CONTROL còn mâu thuẫn điểm dừng S1, trần tốc độ, nối lại PS2, nút Pause/TRAVERSE, tỉ số S4 lịch sử, cơ cấu DEPLOY/LATCH/hạ tời, recovery/abort và ngân sách thao tác cờ→móc như mục 8.

### BLOCKED

- Rail/dòng/sụt áp/reset/nhiệt ThingBot; pinmap/pulse/duty map; góc servo/thời gian S3; receiver latency/behavior.
- Phương án A về điện/mô-men/kẹt; caster/CG/khối lượng thật; S1/S3/S4/S5/M4 bench tải.
- Luật V4/phiếu 24 mục, bao hình/trạng thái tính vào bao, UBEC/tụ/MG90S/cảm biến, thay pin, sân/núi/rãnh/lỗ cờ/xà.
- Nguyên mẫu, 10 lượt thăm dò, khối xác nhận 20 lượt và trận tập.

**Một việc gỡ chặn:** chốt sơ đồ chấp hành/nút bấm/recovery một trang cho DEPLOY→LATCH→LIFT→TRAVERSE→hạ→abort, rồi bench điện + M3 có tải theo bảng kiểm kèm theo trên đúng kit thật và đúng giới hạn 1 ThingBot/1 PS2/2×18650/4 TT/5 servo. Không có hai bước nối tiếp này thì mọi tuyên bố công suất thu/thả cao nhất, không reset và dễ điều khiển thật đều chưa đủ bằng chứng.
