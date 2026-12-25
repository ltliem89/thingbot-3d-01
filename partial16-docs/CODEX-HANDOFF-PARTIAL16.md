# Bàn giao Codex — ThingBot HG-1 partial-16

Ngày cập nhật: 25/12/2026. Trạng thái: **PARTIAL/DRAFT — SIM_UNCALIBRATED, chưa tự duyệt**. Partial-16 là hướng sửa thiết kế số từ R4-partial-15; chưa phải robot hợp lệ thi, chưa sẵn sàng in toàn bộ, chưa cân/coupon/bench/nguyên mẫu. TRAVERSE/Nước **FAIL**, kế hoạch chính leo Đất.

## Đọc trước khi sửa

1. `SO-KHOP-PARTIAL16.md` — sổ khớp K01–K28.
2. `BANG-THONG-SO-PARTIAL16.md` — thông số đối chiếu Luật gốc/bao điện/caster/nền lún/puly.
3. `CHECKLIST-NGHIEM-THU-PARTIAL16.md` — cổng nghiệm thu in/lắp/bench/sân.
4. Báo cáo nền trong `../github-thingbot-3d-01/`: `KIEM-DINH-BAN-VE-THEO-THONG-SO-25-12-2026.md`, `KICH-THUOC-SUY-RA-TU-MANG.md` mục 6–7, `THAM-DINH-DI-CHUYEN-NEN-MEM-LUN-2MM-25-12-2026.md`, `SAN-PHAM-MUA-THAT-25-12-2026.md`, `AGENTS.md`.
5. Mô hình partial-15: `../github-thingbot-3d-01/model.json` 307 chi tiết, bao gập 290×454×290,82, mở 290×714×425,99, khối lượng ước 2.364,73 g coupon-gated chưa cân.

## Chốt partial-16 không được phá

- Luật gốc 08/12/2026: xuất phát 300×300×500 không tính cờ; mở một chiều ≤500, còn lại ≤300, cao mở ≤850; khối lượng không giới hạn nếu không hư sân; sân 2.400×2.400 rào 300; núi ~400×400 cao 160, rãnh 15/95/130, lỗ cờ Ø45 sâu 45; bóng Ø40; cờ dài 70–100 cột 120–150; xà 1.300 cao 650 Đất ~430/Nước ~870 bám Đất rồi traverse.
- Điện: 1 ThingBot, 1 PS2, đúng 2×18650, 4 TT vàng 1:120, 5 servo (S1/S4/S5 MG996R, S2/S3 SG90), công tắc nguồn; đấu trực tiếp ThingBot; không MG90S/UBEC/driver/tụ/mạch phụ khi chưa có xác nhận BTC.
- Bao điện trừ hao: ThingBot 90×90×45/khay 120×100 ngoài đường bóng/băng; PS2 60×45×25; công tắc 30×25×20 mặt ngoài; đế pin 24×75×28 mỗi viên; TT 80×40×30; MG996R 60×30×55; SG90 38×20×42; máng dây U ≥15×15, uốn ≥30, chừa nối ≥20, mốc giữ mỗi 80–100/góc cua/cách nối 20–30, vòng chùng khớp động. Không thu nhỏ bao điện ép vừa mô hình.
- Caster mới Đồ Sáng Tạo xoay 360°: cao 35, đế thép 37×32 lỗ Ø4; mặt gá y=35 + shim 0/0,5/1,0/1,5; trục đề xuất x=±124 z=87; vùng trống quét Ø48 tối thiểu/ưu tiên Ø56; không khung/khay pin/dây/vít lọt vòng quét.
- Nền EVA mềm lún ~2 mm: PET comb đáy y=4,0 hoặc chặn cứng 3,5; khung dưới đáy y=6 vát 45°; chênh lún caster ≤0,5; ramp/creep quay tại chỗ; bench EVA tiến/lùi/quay/gờ 1–2 mm.
- Puly GT2 thị trường đai 6: tời **20:60** đai 194 tâm 55,5; băng **36:36** đai 512 tâm 220; M3 **48:20** đai 190 tâm 60,34; S1 25:20; cờ 20:30. Không quay lại 24:72/34:34.
- Khớp: mọi trục quay liên tục/chịu tải vẽ vòng bi 625 thật hoặc bạc POM có lý do, đế Ø16–16,1, vai/nắp/vòng hãm, giữ hai chiều, chống xoay, backlash, tháo bảo trì, coupon. Boss ghi bearing seat chưa tính đã đặt vòng bi.
- Khóa leo dương: cóc/ratchet giữ tải, S5 chỉ nhả cam, mất điện không nhả; chốt cột Ø6 lò xo + chỉ thị; servo không giữ tải treo.

## Việc tiếp theo theo thứ tự

1. Bố trí lại điện partial-16 theo bao trừ hao + máng dây thật; sweep giao thoa gập/mở/chuyển động.
2. Sửa chassis/caster/comb/khung dưới theo nền lún 2 mm; dưỡng vòng quét caster.
3. Đổi puly 20:60/36:36, tính lại tâm/đai/bao/mô-men trong mô hình; cập nhật khối lượng/CG/caster.
4. Vẽ vòng bi/giữ trục đầy đủ theo sổ khớp K01–K28; lập bản vẽ insert/vít/khe thao tác.
5. Kiểm độc lập: bao, giao thoa, đường bóng, truyền động, khóa leo, sáu mặt, STL đóng/bbox/hướng lắp, trang 3D tải mới + demo.
6. Coupon theo cổng checklist trước in toàn bộ; cân/bench/fixture/nguyên mẫu khi có linh kiện thật.

## BLOCKED vật lí — không tự đổi nhãn PASS

Đo kit/sân/xà/rãnh thật; coupon CP-SHELL→CP-A08→CP-F01 + giao diện/leo; cân từng mục/cân 4 điểm; bench rail/dòng/sụt/reset/PS2; bench M3 tải, S3 đúng 1 bóng, cờ, cột/chốt/móc/tời/khóa mất điện; fixture leo theo tiết diện xà thật; xác nhận BTC mâu thuẫn hình Luật/phiếu 24 mục/rail/cảm biến/dự phòng; nguyên mẫu + thăm dò 10 + confirmation 20.
