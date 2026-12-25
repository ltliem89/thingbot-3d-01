# HG1 R4 — Máy trạng thái điều khiển (CONTROL)

- Trạng thái: **thiết kế số, CHƯA nạp/chạy trên phần cứng thật**.
- Nguồn: handoff `08_PHYSICS_FIRMWARE.md` §Máy trạng thái PS2; roadmap R4 G3/G5
  (khóa cơ giữ tải, không dựa motor/servo giữ tải; mất tín hiệu/dừng hết giờ).
- Tên trạng thái dưới đây là tên chuẩn của gói R4; handoff gọi DEPLOY/LATCH/LIFT/TRAVERSE
  là CLIMB_DEPLOY/CLIMB_LATCH/CLIMB_LIFT/CLIMB_TRAVERSE — cùng một trạng thái.

## 1. Chuỗi trạng thái chính

```
BOOT_NEUTRAL → ARMED_WAIT → RUN → CLIMB_PREP → DEPLOY → LATCH → LIFT → TRAVERSE → END_HOLD
```

Không bỏ qua trạng thái, không nhảy ngược trừ các đường failsafe ở §4.
TRAVERSE chỉ vào khi khóa cơ + truyền động dọc xà đã kiểm chứng; nếu giải pháp là
*assisted* (robot bạn hỗ trợ) phải khai rõ nhãn assisted, không coi là tự di chuyển.

## 2. Bảng trạng thái

| Trạng thái | Vào khi | Hành vi trong trạng thái | Ra khi |
|---|---|---|---|
| BOOT_NEUTRAL | Cấp nguồn / reset | Mọi TT neutral (lệnh 0); **không quét servo** về vị trí nào; chờ link PS2 hợp lệ | Link PS2 ổn định + nhấn Start (arm) → ARMED_WAIT |
| ARMED_WAIT | Start từ BOOT_NEUTRAL | Mỗi motor zero; chờ **10 s** hoặc tín hiệu trọng tài theo luật; cần/nút lái bị khóa | Hết 10 s / tín hiệu trọng tài + xác nhận → RUN. Không tự vào RUN nếu chưa đủ điều kiện |
| RUN | Từ ARMED_WAIT | Lái LY/LX, thu R1, đảo R2 ≤0,3 s, preset S1, macro ○, tay cờ L1/L2, kẹp □ (theo `ps2_mapping.md`); S5 và M4 khóa | Select + đủ interlock climb → CLIMB_PREP; hết 180 s → END_HOLD; mất PS2 → failsafe §4 |
| CLIMB_PREP | Select từ RUN, đủ interlock | M1–M3 zero; S1 stow, S3 đóng, S4/S2 tư thế an toàn; xác nhận đúng vị trí xà (người lái quan sát, không cảm biến tự khẳng định nếu chưa có) | Xác nhận (Select) → DEPLOY |
| DEPLOY | Xác nhận từ CLIMB_PREP | Vươn cột/móc tới xà; D-pad Trái/Phải điều S5; M1–M3 khóa; M4 chưa nâng tải | Móc đã tiếp cận xà + xác nhận → LATCH |
| LATCH | Xác nhận từ DEPLOY | Đóng/khóa móc S5 + chốt khóa cơ; kiểm khóa đã ăn (quan sát/cảm biến hợp lệ nếu có — chưa xác minh = không tự khẳng định) | Khóa cơ xác nhận → LIFT |
| LIFT | Khóa cơ xác nhận | △ nâng M4 (giữ để chạy), × hạ có khóa; nhả nút = dừng, **khóa cơ giữ tải thụ động**, không dựa M4/servo giữ tải | Đạt cao độ/điều kiện → TRAVERSE (nếu đã kiểm) hoặc giữ tại LIFT tới hết giờ → END_HOLD |
| TRAVERSE | Từ LIFT, khóa cơ + truyền dọc xà đã kiểm | Di chuyển dọc xà theo cơ cấu đã kiểm; M1–M3 khóa; giữ khóa cơ suốt hành trình | Tới đích/dừng giữ → END_HOLD (khi hết giờ hoặc xác nhận kết thúc) |
| END_HOLD | Hết 180 s, hoặc kết thúc hợp lệ | **Dừng mọi chuyển động ngay**, giữ khóa cơ thụ động; chấm điểm sau **5 s** giữ; không nhận lệnh lái | Chỉ ra bằng tắt nguồn/reset có người giám sát; không tự chạy lại |

## 3. Đồng hồ trận

- Giới hạn trận **180 s** tính từ thời điểm vào RUN (hoặc mốc luật quy định — đối chiếu
  BTC nếu khác snapshot; chưa xác minh = BLOCKED điểm mốc tính giờ).
- Hết 180 s: ngay lập tức không chuyển động (cắt lệnh 4 TT, không hoàn thành macro đang
  chạy dở bằng chuyển động mới), giữ khóa cơ thụ động, vào END_HOLD, giữ **5 s** trước chấm.
- ARMED_WAIT 10 s là thời gian chờ arm, không cộng vào thời gian chạy nếu luật không quy
  định khác (BLOCKED đối chiếu luật).

## 4. Failsafe — mất PS2 / mất nguồn / lỗi

| Sự kiện | Phản ứng bắt buộc |
|---|---|
| Mất tín hiệu PS2, timeout **>150 ms** (mục tiêu dừng ≤200 ms — chưa đo thật) | Neutral cả **4 TT** (M1–M4 lệnh 0); **cóc khóa trực tiếp tang/bánh 96 giữ tải** (S5 chỉ gạt cam, không giữ tải); servo **không thả mù** (giữ lệnh vị trí cuối, không quét về 0); macro không mở cổng thêm; không thả bóng/cờ/tải |
| Có tín hiệu PS2 trở lại | **Không tự chạy lại**, không tự tiếp tục macro/hành trình; phải nhận **frame neutral** (cần LY/LX về vùng chết, không nút chạy) trước, lệnh khác neutral bị bỏ/không xếp hàng; về BOOT_NEUTRAL/ARMED_WAIT và cần Start xác nhận lại |
| Mất nguồn khi đang treo | **Cóc khóa tang/bánh 96** giữ tải thụ động, không tự nhả (thiết kế cơ khí, kiểm ở G6); S5/servo/firmware không giữ tải; cấp điện lại không tự chạy, cần neutral + arm lại |
| Dừng khẩn (không Pause thi đấu) | R3 phanh / mất link >150 ms neutral / công tắc nguồn; không thả bóng/cờ/tải mù, không resume macro mù; recovery neutral ≥300 ms + Start |
| Hết 180 s | Như §3 → END_HOLD |
| Lệnh ngoài trạng thái | Bỏ lệnh, không xếp hàng, không chuyển động (xem interlock `ps2_mapping.md` §5) |
| Reset/watchdog (nếu board có — chưa xác minh) | Về BOOT_NEUTRAL, mọi TT neutral, không quét servo, chờ arm lại |

Mục tiêu nghiệm thu E03 (roadmap): dừng an toàn khi mất tín hiệu **≤ 200 ms** — đây là
mục tiêu kiểm chứng ở G6, chưa đo trên xe thật.

## 5. Điều kiện chuyển trạng thái (guard tóm tắt)

- BOOT_NEUTRAL → ARMED_WAIT: link PS2 hợp lệ + Start. Không arm khi cần lệch ngoài vùng chết.
- ARMED_WAIT → RUN: đủ 10 s hoặc tín hiệu trọng tài + xác nhận; motor vẫn zero tại thời điểm vào RUN.
- RUN → CLIMB_PREP: Select + M1–M3 zero + S1 stow + S3 đóng + S4/S2 an toàn + đúng vị trí xà.
- CLIMB_PREP → DEPLOY → LATCH: xác nhận từng bước bằng Select; không tự động nối bước.
- LATCH → LIFT: móc khóa **và cóc khóa tang/bánh 96 đã đóng** (S5 chỉ gạt cam). Thiếu một trong hai thì △/× vẫn khóa, M4 không nâng. Mở cóc khi đang treo tải chỉ khi có support xác nhận.
- LIFT → TRAVERSE: khóa cơ + truyền dọc xà đã kiểm chứng (hoặc khai assisted). Chưa kiểm
  thì ở lại LIFT/END_HOLD, không giả lập đã traverse.
- Mọi trạng thái → END_HOLD khi hết 180 s; mọi trạng thái → failsafe §4 khi mất PS2.

## 6. Điểm BLOCKED

- Độ trễ link PS2 thật so với timeout 150 ms / mục tiêu dừng ≤200 ms, hành vi receiver khi mất sóng
  (giữ lệnh cuối hay về neutral ở tầng receiver): chưa đo.
- Cảm biến xác nhận khóa móc/vị trí (nếu có) và tính hợp lệ theo luật: chưa xác minh.
- Mốc tính 180 s và 10 s ARMED_WAIT theo luật mới nhất: chưa đối chiếu BTC.
- TRAVERSE tự di chuyển hay assisted: chờ kiểm chứng cơ cấu G3/G6.


## Cập nhật partial-12 climb-v2 (đợt 5)
Chuỗi leo khóa: DEPLOY_ALIGN (S5 cam −50°, M4 quay ngược duỗi cột 260 mm) → LOCK_EXTENDED (cam 0° HOLD, PINL/R xanh) → LATCH/HOOK_CAPTURE (C07/C07R xanh) → PRELOAD → LIFT_RELEASE (cam −25° kéo chốt) → LIFT (cam +25°, △ M4 nâng) → TOP_HOLD (cam 0°) → LOWER (cam +50°, × hạ) → UNLOAD_UNHOOK → RETRACT (cam −50°) → SAFE. Chi tiết `TRINH-TU-DIEU-KHIEN-LEO-V2.md`. TRAVERSE/Nước khóa cứng, leo Đất. Mất PS2/điện: M4 neutral, cóc/phanh/chốt/latch lò xo giữ; recovery neutral ≥300 ms + Start, không tự nhảy bước.


## Cập nhật partial-13 climb-v3 (đợt 6)
Chuỗi leo: SAFE_TRANSPORT → ALIGN → DEPLOY_MAST (S5 −40°) → LOCK_EXTENDED (S5 0°, hai chốt xanh) → HOOK_CAPTURE (hai latch xanh) → PRELOAD → LIFT_RELEASE (S5 −35°) → LIFT (S5 +25°) → TOP_HOLD (S5 0°) → LOWER (S5 +50°) → UNLOAD_UNHOOK → RETRACT (S5 −40°) → SAFE. Chi tiết `TRINH-TU-LEO-V3.md`, sơ đồ `SO-DO-DIEU-KHIEN-1-TRANG.md`. TRAVERSE/Nước khóa cứng leo Đất. Logic patch: xem `LOGIC-PATCH-CLIMB-V3.md`.
