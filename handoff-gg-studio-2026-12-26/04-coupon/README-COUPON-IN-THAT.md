# GÓI COUPON IN THẬT P17-E — sprint 26/12/2026 (một bản hiện hành)

**PARTIAL/DRAFT — SIM_UNCALIBRATED. CHƯA IN THẬT.** Liêm đã duyệt in coupon + mua kit sáng 26/12/2026; gói này sẵn sàng đưa máy in/thuê in. Đây là coupon một phần, không phải STL toàn robot, chưa qua G1, chưa hợp lệ thi. Nước FAIL, khóa leo Đất. Baseline P17-D: 362 chi tiết, bao gập 290×454×289 mm, mass ước 2.370,82 g, caster SIM 28,04/28,20% (chưa cân thật).
Nơi lưu: staging máy Mỹ `hidden_files/sprint-5h-26-12/coupon/` — Mỹ đưa Drive trước, không GitHub.

## Kiểm độc lập 26/12 (trimesh, đọc lại file gốc)
- 14/14 STL P17-E voxel + 8/8 STL CAD NHIEMVU55: watertight, winding nhất quán, bbox ≤256³, đáy z=0.
- **PHÁT HIỆN LỖI E02 voxel: 5 khối rời** — 4 boss Ø10 (z 3→10) lơ lửng trên cửa sổ đáy, in sẽ rời/rơi. **KHÔNG in E02 voxel.**
- Đã dựng lại `E02_thingbot_tray_120x100_CAD` (build123d, 120×100×15, boss/pad dính liền đáy, cửa sổ tránh boss): 1 khối, watertight, overhang 0, thể tích 34,94 cm³ (voxel 32,54; +7,4%). Mass coupon ước 16,8–26,2 g — chỉ coupon fit/cứng, không dùng nguyên trạng cho robot.
- Overhang mặt úp trên bàn (nz<−0,5): E04 cầu 810 mm² (10×81, mục đo bridging), E03 721 mm² (mặt dưới gân/cửa sổ), còn lại 0.

## Số lượng in thật: 22 thân, 14 file, 3 mặt 256×256
| Mặt | Chi tiết | SL |
|---|---|---:|
| 1 FIT caster | E01 cầu+gá CAD, E01b vòng Ø56, E05 chân cột CAD (1 mirror), E07a gá, shim 0,5/1,0/1,5 | 2+2+2+2+2+2+2=14 |
| 2 Khay/công tắc/cầu | E02 CAD sửa, E03 CAD, E04 CAD (1 không support đo bridging, 1 mirror có support) | 1+1+2=4 |
| 3 Máng dây | E06a WIRE2, E06b WIRE4, E06c WIRE6, E06d WIRE7 | 4 |

Layout tọa độ + hình: `04-KIEM-DINH/layout_3mat_256.json/.svg` (lề 8 mm, khe 6 mm, đã kiểm không chồng/không tràn 248 mm). Bảng SL: `04-KIEM-DINH/bang-so-luong-in.csv`.
Thể tích đặc tổng 169,4 cm³; nhựa ước 81–127 g (+brim/support ~10% → chuẩn bị ≥150 g).

## Thứ tự in (dừng sớm nếu sai)
1. **Mặt 1 trước** — đo fit caster/shim/chân cột ngay; slot không khớp pitch lỗ caster thật thì STOP, sửa revision, không in mặt 2–3.
2. Mặt 2 — fit ThingBot/công tắc, đo võng cầu E04.
3. Mặt 3 — luồn bó dây thật qua máng R30.
Đánh dấu L/R + mã + ngày lên từng thân bằng bút ngay khi gỡ bàn. Shim ghi độ dày.

## Profile in
- **Đợt đo kích thước: PLA** (ít cong, đúng số): đầu 0,4; lớp 0,20 (shim 0,5 in lớp 0,10–0,12); thành 4; top/bottom 5; infill gyroid 40% (E02/E06 25%, shim 100%, E01b 30%); 205–215°C / bàn 55–60°C; quạt 100% từ lớp 3; brim 5 mm cho shim/E04/E05; tốc độ thành ngoài ≤40 mm/s.
- **Đợt chịu tải nếu robot dùng PETG:** in lại riêng E01/E05/E07a bằng PETG 235–245°C / bàn 75–85°C, quạt 30–50%, cùng thành/infill; số võng PLA không thay số PETG.
- **Support:** chỉ E04 bản #2 (tree/organic dưới cầu 81 mm, interface 0,2) và E03 nếu slicer báo mặt dưới gân (tree, chỉ vùng gân). E04 bản #1 cố ý KHÔNG support để đo bridging/võng. Còn lại không support, mặt phẳng xuống bàn đúng hướng file.
- Không scale, không sửa XY compensation trong đợt đo đầu; ghi máy/profile/lô nhựa vào phiếu.

## Sau in
Đo/cân/fit theo `03-PHIEU-DO/PHIEU-DO-COUPON-26-12.md`, ghi raw CSV, chụp 4 mặt kèm thước. PASS coupon ≠ PASS robot/G1/hợp lệ.

## Còn thiếu vật lí (không gỡ bằng giấy)
Máy in/khổ thật + nhựa; caster Đồ Sáng Tạo thật (trail/pitch/mass); ThingBot/công tắc/bó dây thật; cân/thước kẹp; số võng/tải/chu kỳ; cân 4 điểm; bench điện/M3; BTC xác nhận. Chưa có các số này thì chưa freeze/in toàn robot.
