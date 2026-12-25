# HG1 R4 — Sơ đồ dây (CONTROL/wiring)

- Trạng thái: **sơ đồ logic dạng bảng/text, CHƯA đấu nối/kiểm trên xe thật**.
- Chân vật lý (port/GPIO/pulse) của ThingBot **chưa đo** → cột "Chân ThingBot" để
  `TBD (null)` toàn bộ, khớp `../pinmap_verified.json` (status BLOCKED).
  **Không bịa GPIO/pulse, không suy từ board khác.**
- Khóa điện: pin 2×18650 nối tiếp → công tắc → ThingBot → M1–M4/S1–S5/receiver PS2.
  **Không UBEC ngoài, không driver ngoài, không đấu servo trực tiếp pin.**
  Nếu rail ThingBot không tương thích servo/TT thì hỏi BTC và chọn linh kiện hợp lệ,
  không vượt rating bằng PWM (handoff 07).

## 1. Sơ đồ khối dạng text

```
[Pin 2x18650 nối tiếp] --(dây nguồn chính, nhãn PWR)--> [Công tắc nguồn]
[Công tắc nguồn] ------(nhãn PWR-SW)-----------------> [ThingBot: nguồn vào TBD]
[ThingBot: port TBD] --(M1)--> [TT lái trái]      [ThingBot: port TBD] --(S1)--> [MG996R máng]
[ThingBot: port TBD] --(M2)--> [TT lái phải]     [ThingBot: port TBD] --(S2)--> [SG90 kẹp cờ]
[ThingBot: port TBD] --(M3)--> [TT thu/nâng]     [ThingBot: port TBD] --(S3)--> [SG90 cổng bóng]
[ThingBot: port TBD] --(M4)--> [TT tời]          [ThingBot: port TBD] --(S4)--> [MG996R tay cờ]
[ThingBot: port TBD] --(PS2)--> [Receiver PS2]   [ThingBot: port TBD] --(S5)--> [MG996R gạt cam cóc tang/96]
```

Không có khối UBEC/driver/sensor ngoài trong sơ đồ thi đấu. Encoder/vị trí/màu chỉ thêm
nếu cắm được ThingBot **và** BTC cho phép — hiện BLOCKED, không vẽ vào sơ đồ thi.

## 2. Bảng dây chi tiết

| Nhãn dây | Từ | Chân ThingBot | Tới | Loại dây/đầu cắm | Trạng thái |
|---|---|---|---|---|---|
| PWR-BAT | Pin 2×18650 (holder thật, đo sau) | — | Công tắc nguồn | TBD sau khi đo holder/công tắc | BLOCKED đo |
| PWR-SW | Công tắc nguồn (mặt đuôi, bảo vệ chống bấm khi va chạm) | Nguồn vào TBD (null) | ThingBot | TBD; định mức công tắc chưa đo | BLOCKED đo |
| M1 | ThingBot | TBD (null) | TT lái trái | TBD theo đầu cắm board/TT thật | BLOCKED pinout |
| M2 | ThingBot | TBD (null) | TT lái phải | TBD | BLOCKED pinout |
| M3 | ThingBot | TBD (null) | TT thu/nâng bóng | TBD | BLOCKED pinout |
| M4 | ThingBot | TBD (null) | TT tời leo | TBD | BLOCKED pinout |
| S1 | ThingBot | TBD (null) | MG996R máng xả | Dây servo theo linh kiện thật, có vòng dự phòng vì máng động | BLOCKED pinout |
| S2 | ThingBot | TBD (null) | SG90 kẹp cờ | Vòng dự phòng theo hành trình tay cờ | BLOCKED pinout |
| S3 | ThingBot | TBD (null) | SG90 cổng bóng | Đi cùng máng S1, vòng dự phòng | BLOCKED pinout |
| S4 | ThingBot | TBD (null) | MG996R tay cờ | Vòng dự phòng theo hành trình tay | BLOCKED pinout |
| S5 | ThingBot | TBD (null) | MG996R gạt cam cóc khóa tang/bánh 96 (S5 không giữ tải) | Đi cùng cột leo, vòng dự phòng theo hành trình vươn | BLOCKED pinout |
| PS2-RX | ThingBot | TBD (null) | Receiver PS2 | TBD theo receiver thật; không che RF bằng nhôm | BLOCKED pinout |

Cỡ dây (AWG), chiều dài, loại đầu cắm, điện áp rail motor/servo/logic, dòng tối đa:
**chưa đo → không ghi số**. Bài tính dòng trong handoff 07 chỉ là ví dụ, không dùng chọn
dây/pin/driver. Đo dòng thật từng actuator + dòng đồng thời theo mode (khóa mode tránh tải
đồng thời) trước khi chốt dây.

## 3. Bố trí và định tuyến (đề xuất handoff 07 — chưa quét va chạm cuối)

- ThingBot: khay tháo nhanh trung tâm đề xuất x−55..+55, y45..100, z−65..−30 mm (gần đường
  băng hồi — phải quét với toàn cánh, dây, M4, khay); nếu không đủ, dời vách bên
  x±65..95, y110..160, ngoài đai và đường bóng. Không đóng volume ảo vào STL.
- Receiver PS2 đề xuất x+55, y115, z−110; công tắc mặt đuôi x−50, y50, z−140 (mm, hệ
  X trái/Y lên/Z tiến). Hộp mở 4 vít M3 hoặc khóa nhanh, có vent, không che RF bằng nhôm.
- Pin thấp, holder thật đo sau; giữ nguồn R3 thấp.

## 4. Quy tắc định tuyến bắt buộc

1. Dây cách **mọi chi tiết chuyển động ≥ 5 mm** sau khi đã quét hết hành trình
   (cánh băng, máng S1/S3, tay cờ S4/S2, cột/móc S5/M4, đai/puly) — khe dây ≥5 mm là
   điều kiện cổng G4.
2. Kẹp/cố định dây dọc đường đi; bọc bảo vệ ở gờ kim loại/sắc; không để dây chạm đai,
   puly, cánh băng, đường bóng.
3. Servo động (S1–S5) có **vòng dây dự phòng** đủ hành trình, không kéo căng đầu cắm ở
   bất kỳ tư thế nào (kiểm stow/fire_R1/R2/R3, approach/insert, extend).
4. **Nhãn dây hai đầu** đúng mã bảng §2 (PWR-BAT, PWR-SW, M1–M4, S1–S5, PS2-RX);
   nhãn không che đầu cắm, đọc được khi tháo khay ThingBot.
5. Không đi dây qua khoang bóng/khay; không để dây thành vật cản bóng Ø40.
6. Trước cấp nguồn lần đầu: xác nhận điện áp rail theo tài liệu ThingBot + số đo, rồi mới
   nối servo/TT; thử zero từng actuator; kiểm thứ tự PS2 và mất liên lạc
   (trình tự lắp handoff 07 bước 6).

## 5. Điểm BLOCKED

- Toàn bộ chân/port/GPIO/pulse/rail: chưa đo (`pinmap_verified.json`).
- Kích thước board/holder/receiver/công tắc, bán kính uốn dây, cỡ dây: chưa đo.
- Quét khe dây ≥5 mm trên CAD toàn xe R4: chờ ghép G4.
- Dòng thật/sụt áp/reset board theo mode: chờ đo G6, có giám sát, không ghì trục đo stall.
