# HG1 R4 — Firmware điều khiển (CONTROL/firmware)

## Trạng thái: CHƯA nạp phần cứng — BLOCKED pinmap đo thật

Thư mục này chỉ có **giả mã** (`ps2_control_pseudocode.txt`) mô tả logic điều khiển theo
`../ps2_mapping.md` và `../state_machine.md`. Đây **không phải** firmware chạy được:

- Pinout/GPIO/pulse/rail của ThingBot **chưa đo** → `../pinmap_verified.json` toàn `null`,
  status BLOCKED. Không bịa GPIO/pulse, không suy từ board khác.
- Chưa biết API/thư viện chính thức của ThingBot, chu kỳ điều khiển thật, hành vi receiver
  khi mất sóng, watchdog — tất cả chờ tài liệu board + đo thật (G6).
- Góc/pulse servo S1–S5 theo preset/tư thế, thời gian mở S3 của macro nhả 1 bóng, vùng
  chết cần thật, duty map TT: chưa hiệu chỉnh.
- Không nạp, không chạy thử trên xe thật từ giả mã này. Điều khiển sân chỉ PS2; remote/web
  chỉ dùng bench/sim nếu có, không dùng thi.

## Nội dung giả mã

`ps2_control_pseudocode.txt` gồm:

1. Hằng số giới hạn mục tiêu: tiến ≤0,28 m/s không tải5V (tải đo sau), lùi 0,18 m/s, thu đạt ~0,226 (giấy) m/s (M3 48:20, **đạt giấy 0,20, bench BLOCKED**, bench cản bắt buộc)/0,10 m/s tải nặng, a ≤ 0,75 m/s²,
   jerk ≤ 5 m/s³, α ≤ 3 rad/s², K = 0,128 m (giữ nguyên khi caster dời z105→90,
   wheelbase 175→160), xung đảo R2 ≤ 0,3 s, timeout mất PS2 >150 ms (mục tiêu
   dừng ≤200 ms, nối lại cần neutral), ARMED_WAIT 10 s, trận 180 s, giữ END_HOLD 5 s.
   Điểm dừng máng riêng từng đích: cam/R1 ~96, R2 ~165, R3 ~176 mm. S5 chỉ gạt
   cam cóc khóa tang/bánh 96, không giữ tải. Tất cả là **mục tiêu thiết
   kế chưa đo**, không phải số đo.
2. Máy trạng thái BOOT_NEUTRAL → ARMED_WAIT → RUN → CLIMB_PREP → DEPLOY → LATCH → LIFT →
   TRAVERSE → END_HOLD + failsafe mất PS2/hết giờ, không tự chạy lại.
3. Gán nút PS2 + interlock theo trạng thái; không strafe (bỏ qua RX/RY cho lái).
4. Macro ○ nhả đúng 1 bóng, xung đảo R2 tự cắt, preset S1 theo nấc.
5. Hàm trừu tượng phần cứng (`hw_*`) để trống có chủ đích — chỉ điền khi có pinmap đo thật.

## Điều kiện mở khóa để viết firmware thật

1. Đo board ThingBot thật + tài liệu chính thức: port/GPIO/pulse/rail → điền
   `pinmap_verified.json`, đổi status khỏi BLOCKED có bằng chứng đo.
2. Đo dòng/rail theo mode, độ trễ link PS2, hành vi receiver khi mất sóng.
3. Hiệu chỉnh servo S1–S5, macro S3, duty map TT (encoder/PID chỉ nếu hợp lệ + BTC cho phép).
4. Đối chiếu luật mới nhất với BTC (snapshot 08/12/2026).
5. Thử theo `../ps2_tests/ps2_test_plan.csv` từng bài, có người giám sát; khóa cơ giữ tải
   kiểm độc lập, không thử treo trên người.
