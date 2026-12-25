# Bảng thông số partial-16 — ThingBot HG-1

Ngày lập: 25/12/2026. Trạng thái: **PARTIAL/DRAFT — SIM_UNCALIBRATED, chưa tự duyệt**. Partial-16 là bản sửa thiết kế số từ partial-15 theo: Luật gốc cập nhật 08/12/2026, bao điện trừ hao Liêm chốt 25/12, caster mới Đồ Sáng Tạo, nền EVA mềm lún ~2 mm, puly GT2 thị trường. Cột "Trạng thái" phân biệt PASS-SỐ (đạt trên số/mô hình) với BLOCKED vật lí (chưa đo/coupon/bench). Không số nào trong bảng là bằng chứng thi thật.

## 1. Luật gốc và bao hình

| Hạng mục | Luật gốc 08/12/2026 | Partial-16 mục tiêu | Trạng thái |
|---|---|---|---|
| Bao xuất phát | 300×300×500 mm, không tính lá cờ đặt sẵn, không nạp bóng | Dấu chân ≤292×292, cao gập ≤470; partial-15: 290×290,82×454 | PASS-SỐ, chờ đo nguyên mẫu |
| Bao mở khi thi | Mở một chiều ≤500, chiều còn lại ≤300, cao ≤850 gồm cơ cấu bám xà | Mở sâu ≤480, rộng ≤292, cao ≤760; partial-15: 290×714×425,99 (rộng×cao×sâu) | PASS-SỐ; mâu thuẫn hình Luật ghi cao xuất phát 850 — BLOCKED xác nhận BTC |
| Khối lượng | Không giới hạn nếu không hư sân | Mục tiêu nội bộ ≤2.400 g; partial-15 ước 2.364,73 coupon-gated, chưa cân | BLOCKED cân thật |
| Sân | 2.400×2.400, rào 300, Starting 700×300/liên minh, Loading 375×375, Fire 600×600 | Hai robot dấu chân 292 đặt cạnh = 584 < 700 | PASS-SỐ |
| Núi/rãnh | Núi ~400×400 cao 160; rãnh 15/95/130; lỗ cờ Ø45 sâu 45 | Preset máng S1 ba cao độ; dừng trước gờ núi 15, không leo gờ | PASS-SỐ cao độ; BLOCKED rộng/sâu rãnh + bench điểm rơi |
| Bóng | Ø40, 100 cam + 200 xanh | Kênh bóng chỉnh 43–48; pocket S3 khe sáng 45 | BLOCKED bench đúng 1 bóng |
| Cờ | Dài 70–100, rộng 2/3 dài, cột 120–150, nghiêng ≤45° sau cắm | Lá 90×60, cột 135, tay cờ 230 trục cao 330 | PASS-SỐ tầm hình học; BLOCKED cắm thật |
| Xà | Dài 1.300, cao 650, Đất ~430/Nước ~870, bám Đất rồi traverse Nước | Kế hoạch chính leo Đất; TRAVERSE/Nước khóa | FAIL traverse; BLOCKED tiết diện/vật liệu xà |
| Điện | 1 ThingBot, 1 PS2, đúng 2×18650 nối tiếp ≤9 V danh định, ≤4 TT, ≤5 servo SG90/MG996R, đấu trực tiếp, không driver/tăng-hạ áp | 4 TT 1:120; 3 MG996R + 2 SG90; không MG90S/UBEC/driver/tụ | PASS-SỐ số lượng; BLOCKED rail/dòng/sụt/reset bench |
| Kiểm tra | 2 vòng kiểm + check-in 10 phút/trận, vừa dụng cụ đo, cờ kiểm riêng | Checklist nghiệm thu kèm theo | BLOCKED phiếu 24 mục/BTC |

## 2. Bao điện trừ hao (Liêm chốt: trừ hao/lấy lớn, không thu nhỏ ép vừa)

| Cụm | Bao partial-16 | Partial-15 | Việc sửa |
|---|---|---|---|
| ThingBot Core+Shield | 90×90×45; khay 120×100 | Bao 100×3×35, khay 115×52 — FAIL | Dời ngoài đường bóng/băng, sweep giao thoa, tháo/lắp + dây |
| Đầu thu PS2 | 60×45×25 | 45×15×32 — FAIL | Sửa kệ SUPRX2 |
| Công tắc nguồn | 30×25×20, mặt ngoài dễ chạm | 20×15×12 — FAIL | Dời mặt ngoài/đổi hướng |
| Đế pin 18650 ×2 | 24×75×28 mỗi đế, kẹp chắc, không tape-only, không hàn cực cell | Đế 14×62 — FAIL | Đế mới hoặc hộp 2S thật bố trí lại |
| TT vàng ×4 | 80×40×30 mỗi TT | Thân 70×22×18, chưa bao trống | Bao trống M1–M4, kiểm sát bánh/má tháp/cột |
| MG996R ×3 (S1/S4/S5) | 60×30×55 gồm horn/dây | Chỉ thân 19,7×42,9×40,7 | Khoang gồm tai/horn/dây |
| SG90 ×2 (S2/S3) | 38×20×42 gồm horn/dây | Chỉ 12×23×23 | Khoang gồm tai/horn/dây |
| Cảm biến dự phòng | 30×30×20 mỗi cảm biến, nguồn từ ThingBot | Chưa bao | Chỉ thêm khi có nhu cầu + BTC rõ |
| Máng dây | Trống ≥15×15, uốn ≥30, chừa ≥20 trước đầu nối; tai dây rút/móc C mỗi 80–100, góc cua, cách nối 20–30 | WIRE 8×8 giữ chỗ — FAIL | Máng U thật + mốc giữ + vòng chùng khớp động + nhãn M1–M4/S1–S5/PS2/BAT/SW |

## 3. Di chuyển: caster mới + nền lún 2 mm

| Hạng mục | Thông số partial-16 | Căn cứ / trạng thái |
|---|---|---|
| Caster | Bánh xe xoay 360° đa năng mini Đồ Sáng Tạo: cao tổng 35, đế thép 37×32 lỗ Ø4, 32 g, chịu 10 kg/cái công bố, 9.000 đ | Liêm duyệt thay ball caster Ø25; BLOCKED đo trail/càng/bánh thật (trang ghi Ø12,5×24) |
| Mặt gá caster | y=35 (nâng 1 so gá cũ 34) + shim 0/0,5/1,0/1,5 | PASS-SỐ; chênh lún mục tiêu ≤0,5 |
| Vị trí trục caster | Đề xuất x=±124, z=87; đế chiều 32 theo X, mép ngoài ≤140 | Điều kiện bán kính quét đo ≤22 |
| Vùng trống quét | Hình trụ Ø48 tối thiểu, ưu tiên Ø56; không khung/khay pin/dây/vít lọt vào | Partial-15 bao 44×40 — FAIL cho caster xoay |
| Bánh lái | Ø65×26, tâm x=±128 z=-70, wheelbase 157, vệt tâm 256 | PASS-SỐ |
| Khe gầm | PET comb đáy y=4,0 hoặc chặn cứng 3,5; khung dưới đáy y=6 vát 45° | Partial-15 comb 0,875/khung 3 — FAIL lún 2 |
| Tải | Mỗi caster ~0,343 kg, mỗi bánh lái ~0,839 kg ở 2,365 kg; caster 29,04/29,17% ước | PASS-SỐ tải; BLOCKED cân 4 điểm |
| Lực kéo thẳng | Cản EVA ước 0,83–1,66 N; 0,14–0,28 kg·cm/TT | PASS-SỐ; BLOCKED dòng/sụt bench |
| Quay tại chỗ | Ma sát ngang cao có thể cần ~1,10 kg·cm/TT | BLOCKED/FAIL-SỐ — bench EVA, creep + ramp |
| Gờ | Qua gờ 1–2 mm bench 20 lần/loại; gờ núi 15 không đâm/leo | BLOCKED bench |

## 4. Truyền động puly thị trường GT2 đai 6 mm

Số răng phổ biến Việt Nam: 16/20/25/30/36/40/48/60/80T, lỗ gồm 5 mm. Không giữ 24T/72T/34T.

| Cụm | Puly partial-16 | Hình học giấy | Trạng thái |
|---|---|---|---|
| M3 băng tăng tốc | **48:20** (2,4×), đai 190, tâm 60,34, rãnh chỉnh 58,9–61,9 | Trục băng 199,2 rpm; tốc băng giấy 0,226 m/s | BLOCKED bench tải 8 bóng/pin thấp: ≥0,20 mọi lần, trung vị ≥0,22 |
| Cặp băng nâng bóng | **36:36** thay 34:34 | Pitch Ø22,92; tâm 220 với đai 512 (cũ tâm ~222); tốc mặt đai giấy ~0,239 m/s ở 199,2 rpm | BLOCKED bench kẹt/tràn/dòng; kiểm bao puly lớn hơn 1,27 mm bán kính |
| Tời M4 | **20:60** (1:3) thay 24:72 | Pitch Ø12,73/38,20; tâm nominal 55,5, đai 194, rãnh chỉnh 53–58 | BLOCKED bench nâng tải/dòng/nhiệt/nhảy đai |
| S1 máng | 25:20, tâm 30, đai ~106 | Servo 111,7° cho máng 139,61° | BLOCKED bench góc lặp lại |
| S4 tay cờ | 20:30 | Servo 97,5° cho tay 65° | BLOCKED bench cắm cờ |
| Con lăn hút | Bánh răng M0.6 20T/28T + đai jack 20:20 | Đảo chiều con lăn | BLOCKED bench hút 100 bóng |

## 5. Cơ cấu nhiệm vụ

| Cụm | Thông số mục tiêu | Trạng thái |
|---|---|---|
| Thu bóng | 8 bóng, trung vị ≤13 s, P90 ≤18 s, kẹt/can thiệp lặp = FAIL | BLOCKED nguyên mẫu |
| Khay/máng xả | S3 đúng 1 bóng ≥98/100; xả đúng rãnh 15/95/130 | BLOCKED bench |
| Cờ | Kẹp 25–40 N, kéo tuột ≥15 N; cắm lỗ Ø45 sâu 45 | BLOCKED bench |
| Cột leo | Ống 15×15/12×12, chồng ≥120, chốt Ø6 khóa dương, chỉ thị đỏ/xanh | BLOCKED fixture |
| Tời/khóa | Tang pitch r15 + spool triển khai r7,5 đồng trục ngược chiều; cóc ăn ≥2,5; S5 không giữ tải; mất điện giữ treo | BLOCKED treo/cắt điện/rung/hạ |
| Móc | Con lăn Ø30, ngón lò xo C07 tự khóa | BLOCKED tiết diện xà |
| Điều khiển | PS2 duy nhất; macro/interlock/failsafe; mất PS2 dừng, hồi phục neutral ≥300 ms + Start; TRAVERSE khóa cứng | Logic số 18/18 partial-15; BLOCKED bench PS2/điện |
| In 3D | Máy 256×256×256; layout partial-15 160 vị trí/10 mặt chưa slicer | BLOCKED slicer/coupon; không in toàn bộ trước coupon |

## 6. BLOCKED vật lí tổng

Đo kit thật (ThingBot/PS2/TT/servo/caster/bóng/cờ), đo sân/xà/rãnh, coupon CP-SHELL→CP-A08→CP-F01 + giao diện/khay điện/máng dây/khớp/vòng bi/leo, cân từng mục + cân 4 điểm, bench điện rail/dòng/sụt/reset, bench M3/tời/S3/cờ/cột/khóa, fixture leo, nguyên mẫu + thăm dò 10 + confirmation 20, xác nhận BTC mâu thuẫn hình Luật/phiếu 24 mục/tiết diện xà/rail/cảm biến/dự phòng.
