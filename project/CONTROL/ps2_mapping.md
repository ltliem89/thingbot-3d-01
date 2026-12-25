# HG1 R4 — Gán nút tay cầm PS2 (CONTROL)

- Trạng thái: **thiết kế điều khiển số, CHƯA thử trên phần cứng thật** (G6 chưa chạy).
- Nguồn khóa: roadmap R4 (HARD_LOCK) + handoff `08_PHYSICS_FIRMWARE.md` §Máy trạng thái PS2,
  `07_ELECTRICAL_STRUCTURE.md` (phân bổ M1–M4/S1–S5), `DATA/motor_layout.csv`,
  `DATA/moving_actuator_poses.csv`.
- Điều khiển thi đấu **chỉ bằng PS2** qua mạch ThingBot. Không camera/AI/Wi-Fi/Bluetooth
  điều khiển thi, không driver/UBEC ngoài (luật snapshot 08/12/2026 — đối chiếu BTC nếu có
  luật mới; chưa xác minh lại = BLOCKED, xem `pinmap_verified.json`).
- Pin/GPIO/pulse của ThingBot **chưa đo** nên tài liệu này chỉ gán *chức năng logic*,
  không gán chân vật lý. Mọi chân vật lý = `null`/BLOCKED trong `pinmap_verified.json`.

## 1. Phân bổ cơ cấu chấp hành (khóa, không đổi)

| ID | Loại | Chức năng | Ghi chú nguồn |
|---|---|---|---|
| M1 | TT | Lái trái trực tiếp bánh vàng Ø65; ThingBlock M1 | motor_layout: x=+86 mm (hệ X trái, Y lên, Z tiến) |
| M2 | TT | Lái phải trực tiếp bánh vàng Ø65; ThingBlock M2 | motor_layout: x=−86 mm, gương M1 |
| M3 | TT | Hút/nâng bóng; ThingBlock M3, dùng bản 0.6+ (bản trước lỗi M3/S5) | motor_layout BLOCKED_HUB |
| M4 | TT | Nâng/tời leo; ThingBlock M4 | motor_layout PROPOSED/BLOCKED_CAD |
| S1 | MG996R | Máng xả (chọn cao độ/preset) | PROPOSED/BLOCKED_CAD |
| S2 | SG90 | Kẹp cờ | theo tay cờ; leveling linkage chưa chốt |
| S3 | SG90 | Cổng/cửa điều tiết bóng (gate) | đi cùng máng; vị trí theo tư thế stow/fire_R1/R2/R3 |
| S4 | MG996R | Tay cờ | trục độc lập |
| S5 | MG996R | Gạt cam cóc khóa tang/bánh 96 | đi cùng cột; **S5 không giữ tải** — cóc khóa trực tiếp tang/bánh 96 giữ tải, servo chỉ gạt cam |

Tổng đúng **4 TT + 5 servo**, pin 2×18650 nối tiếp. Không thêm motor/servo thứ 10.

## 2. Bảng gán nút

| Nút/cần PS2 | Chức năng | Hành vi | Trạng thái được phép |
|---|---|---|---|
| Cần trái LY (đẩy/kéo) | Tiến/lùi | Tỉ lệ theo độ lệch cần; giới hạn tiến 0,30 m/s, lùi 0,18 m/s theo TT thiết kế ≤6V | RUN |
| Cần trái LX (trái/phải) | Quay (chênh tốc M1/M2, quay tại chỗ được) | Tỉ lệ; α ≤ 3 rad/s² (mục tiêu) | RUN |
| R1 (giữ) | Hút/thu bóng M3 chiều thu | M3 48:20 đai 190 tâm 60,34, băng giấy ~0,226 m/s tại 5 V (partial-11); bench tải 8 bóng/pin thấp/dòng/kẹt BLOCKED, chưa khai tốc độ thật | RUN |
| R2 (nhấn) | Đảo M3 chống kẹt, **xung ≤ 0,3 s** | Một xung đảo duy nhất mỗi lần nhấn; tự dừng hết xung dù còn giữ nút; muốn đảo tiếp phải nhả rồi nhấn lại; chỉ khi an toàn (không đảo khi đang nhả bóng/macro đang chạy) | RUN |
| D-pad Lên/Xuống | Chọn preset S1 (máng) | Mỗi lần nhấn chuyển 1 nấc preset (stow → R1/cam → R2 → R3 theo thứ tự chốt ở G2/G4); không quét liên tục khi giữ. **Điểm dừng riêng từng đích** (tầm ngang đầu máng ~, chưa đo bench): cam/R1 ~96 mm, R2 ~165 mm, R3 ~176 mm — chênh ~80 mm, R2/R3 dừng xa hơn | RUN |
| ○ (Circle) | **Macro nhả đúng 1 bóng**: S3 mở → chờ bóng qua → S3 đóng | Một lần nhấn = một chu trình; khóa lặp trong lúc macro chạy; thời gian mở hiệu chỉnh theo thử thật (chưa đo = BLOCKED) | RUN, khi S1 đã ở preset đích |
| L1 / L2 | Tay cờ S4 (nâng/hạ tay) | L1 nâng/mở, L2 hạ/thu; tốc độ servo giới hạn, dừng ở hard-stop phần mềm theo góc đã hiệu chỉnh (chưa đo) | RUN |
| □ (Square) | Kẹp/mở cờ S2 | Nhấn chuyển trạng thái kẹp ↔ mở (toggle có chống dội); không tự mở khi đang mang cờ trừ lệnh rõ ràng này | RUN |
| D-pad Trái/Phải | S5 gạt cam cóc khóa tang/bánh 96 | **Chỉ trong climb** (DEPLOY/LATCH); ngoài climb bị khóa cứng. Nâng chỉ khi móc khóa **và** cóc đã đóng; mở cóc khi treo tải cần support xác nhận | DEPLOY, LATCH |
| △ (Triangle) | Nâng bằng tời M4 | Giữ để nâng, nhả là dừng + khóa cơ giữ tải; tốc độ tời giới hạn theo hiệu chỉnh | LIFT (và TRAVERSE nếu truyền động đã kiểm) |
| × (Cross) | Hạ bằng tời M4 **có khóa** | Chỉ hạ khi khóa cơ/support đã xác nhận và điều kiện an toàn thỏa; chưa có support thì chặn (không hạ tải treo tự do) | LIFT/TRAVERSE theo điều kiện khóa |
| Start | Arm / xác nhận sẵn sàng | BOOT_NEUTRAL → ARMED_WAIT; trong ARMED_WAIT xác nhận vào RUN khi có tín hiệu trọng tài/hết 10 s theo luật; không tự arm sau cấp nguồn | BOOT_NEUTRAL, ARMED_WAIT |
| Select | Chuyển mode / xác nhận chuyển giai đoạn | RUN → CLIMB_PREP (khi đủ điều kiện khóa liên động §4); xác nhận từng bước DEPLOY→LATCH→LIFT; không bỏ qua bước | RUN, CLIMB_PREP, DEPLOY, LATCH |

## 3. Không strafe

- Xe có 2 TT vàng 1:120 lái trực tiếp 2 bánh Ø65 (M1 trái, M2 phải) + 2 caster cầu trước; **không có
  trượt ngang (strafe) độc lập**. Cần phải (RX/RY) **không gán chức năng lái ngang**;
  firmware bỏ qua RX/RY cho chuyển động (chỉ có thể dùng cho hiệu chỉnh bench nếu có,
  không dùng thi).
- Động học lái: `vL = v − K·ω`, `vR = v + K·ω`, K = 0,128 m (lý tưởng, chưa hiệu chỉnh thật).
  Bão hòa **chung cả hai bên** khi vượt giới hạn, không bão hòa độc lập từng bên.

## 4. Vùng chết, lọc và giới hạn (mục tiêu thiết kế — chưa hiệu chỉnh thật)

| Tham số | Giá trị đề xuất | Trạng thái |
|---|---|---|
| Vùng chết cần LY/LX | 0,12 (chuẩn hóa −1..1), rescale tuyến tính ngoài vùng chết về 0..1 | TUNING — chưa đo độ trôi cần thật |
| Chống dội nút | cạnh lên (rising edge) cho nút nhấn-một-lần (R2, ○, □, D-pad, Start, Select); giữ nút không lặp lệnh | Thiết kế |
| Gia tốc xe a | ≤ 0,75 m/s² | Mục tiêu, chưa đo |
| Jerk | ≤ 5 m/s³; ramp quintic ~1 s cho 0 → 0,30 m/s | Mục tiêu, chưa đo |
| Đổi chiều tiến↔lùi | Qua 0, dừng nghỉ 50 ms rồi mới tăng tốc chiều ngược | Thiết kế |
| Tốc độ tiến/lùi | 0,30 / 0,18 m/s | Mục tiêu, chưa đo |
| Tốc độ thu M3 | Giấy ~0,226 m/s (48:20 đai 190 tâm 60,34, partial-11) — đạt mục tiêu giấy ≥0,22, **chưa bench tải** | Bench tải 8 bóng/pin thấp/dòng/nhiệt/kẹt BLOCKED; dự phòng 47:20 |
| Xung đảo R2 | ≤ 0,3 s, tự cắt | Thiết kế |
| Chu kỳ điều khiển | 10–20 ms đề xuất | Chưa đo trên ThingBot thật |
| Encoder/PID | Chỉ khai PID đóng vòng nếu có encoder hợp lệ cắm được ThingBot và BTC cho phép; không có thì duty map + kiểm sai số | BLOCKED — chưa xác minh |

Mất tín hiệu/hết giờ: **không áp ramp** nếu cần dừng an toàn — cắt lệnh ngay (xem
`state_machine.md`).

## 5. Khóa liên động theo trạng thái (interlock)

1. Ngoài RUN: LY/LX, R1/R2, D-pad Lên/Xuống, ○, L1/L2, □ bị khóa (trừ ngoại lệ climb ở mục 2).
2. D-pad Trái/Phải (S5) chỉ mở trong DEPLOY/LATCH; trong RUN/CLIMB_PREP/LIFT/TRAVERSE/END_HOLD bị khóa.
3. △/× (M4) chỉ mở từ LIFT trở đi; × còn cần điều kiện khóa cơ/support (§2).
4. ○ macro bị khóa khi: S1 đang chuyển preset, R2 đang đảo, xe đang chạy nhanh hơn ngưỡng
   an toàn nhả (ngưỡng hiệu chỉnh thật — chưa đo), hoặc S3 chưa về vị trí đóng xác nhận.
5. R2 bị khóa khi macro ○ đang chạy hoặc S3 đang mở.
6. Vào CLIMB_PREP (Select): M1–M3 về zero, S1 stow, S3 đóng, S4/S2 về tư thế an toàn,
   xác nhận đúng vị trí xà — thiếu một điều kiện thì không chuyển trạng thái.
7. Không tự chạy lại sau mất tín hiệu/cấp nguồn: mất link >150 ms (mục tiêu dừng
   ≤200 ms) neutral mọi motor; nối lại phải nhận frame neutral trước (lệnh khác
   neutral bị bỏ), rồi xác nhận lại bằng Start (arm) theo `state_machine.md`.
9. **Không có Pause thi đấu** (bỏ đợt 4 theo sơ đồ PS2 v2): dừng khẩn dùng R3 phanh, mất link >150 ms neutral, hoặc công tắc nguồn; macro không resume mù sau gián đoạn.
8. Nút ngoài trạng thái: nhấn không gây chuyển động, không xếp hàng lệnh chờ (lệnh bị bỏ,
   không thực thi bù khi vào trạng thái mới).

## 6. Điểm BLOCKED của tài liệu này

- Pin/GPIO/pulse/rail điện ThingBot: chưa đo → `pinmap_verified.json` toàn `null`, BLOCKED.
- Góc servo thực S1–S5 theo preset/tư thế (stow/fire_R1/R2/R3, approach/insert…): vị trí
  XYZ trong `moving_actuator_poses.csv` là đề xuất CAD, chưa đo góc pulse thật.
- Thời gian mở S3 cho macro nhả đúng 1 bóng, ngưỡng tốc độ an toàn nhả, vùng chết cần thật,
  độ trễ link PS2: chưa đo.
- Luật mới hơn snapshot 08/12/2026 (nếu có): chưa đối chiếu BTC.

## 7. Linh kiện thật từ link Liêm cấp
- ThingBot ESP32-C3 Core+Shield, nguồn vào 5–9V, PS2 receiver 3,3V, servo GND–5V–S1..S5; chưa công bố dòng rail/cổng motor.
- ThingBlock **0.6+**: M1 trái, M2 phải, M3 hút, M4 nâng, S1–S5; PS2 ví dụ chân 7/2/10/6, vẫn phải đối chiếu board thật.
- TT thân 70×22×18, trục dẹt Ø5,4, 1:120 83rpm/5V; thiết kế ≤6V, không giả định nhận 8,4V.
- MG996R hành trình thiết kế 120°: S1 máng139,61° qua tăng 25:20 → servo111,7°; S4 tay65° qua giảm20:30 → servo97,5°; S5 thiết kế60°.
