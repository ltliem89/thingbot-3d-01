# Checklist nghiệm thu in / lắp / bench — ThingBot HG-1 partial-16

Ngày lập: 25/12/2026. Trạng thái: **PARTIAL/DRAFT — chưa tự duyệt**. Tick chỉ khi có bằng chứng ghi kèm (ảnh/video/log/số đo). Mục FAIL/BLOCKED dừng tại cổng, không nhảy bước, không hạ ngưỡng. Không in toàn bộ robot trước khi coupon cổng tương ứng đạt.

## Cổng 0 — Trước in: số và linh kiện thật

- [ ] Linh kiện thật đã duyệt từng món; SKU/nguồn/giá/tồn/lead ghi sổ; chưa mua khi chưa có quyết định mua/RFQ.
- [ ] Đo kit thật: ThingBot, đầu thu PS2, TT 1:120, MG996R, SG90, caster Đồ Sáng Tạo (cao/đế/lỗ/trail/càng/bánh), bánh Ø65, bóng Ø40, cờ. Số đo ghi nguồn, thay bao suy ra.
- [ ] Bao điện trừ hao đạt trên mô hình: ThingBot 90×90×45/khay 120×100, PS2 60×45×25, công tắc 30×25×20, đế pin 24×75×28×2, TT 80×40×30×4, MG996R 60×30×55×3, SG90 38×20×42×2, máng dây ≥15×15.
- [ ] Sweep giao thoa gập/mở/chuyển động: bao điện, đường bóng/băng/cánh, cột, vòng quét caster Ø48–56, dây qua khớp động hai đầu hành trình — 0 giao thoa thật.
- [ ] Puly thị trường chốt: tời 20:60 đai 194 tâm 55,5; băng 36:36 đai 512 tâm 220; M3 48:20 đai 190 tâm 60,34; S1 25:20; cờ 20:30. Bao puly/flange/hub/vít kiểm.
- [ ] Sổ khớp K01–K28 đủ: vòng bi 625/POM vẽ thật, giữ hai chiều, chống xoay, backlash, tháo bảo trì.
- [ ] Câu hỏi BTC còn mở ghi rõ: mâu thuẫn hình cao Luật, phiếu 24 mục, tiết diện xà, sâu/rộng rãnh, hộp phân phối, rail ThingBot, cảm biến/dự phòng. Chưa gửi = ghi CHUA_GUI.

## Cổng 1 — Coupon in (máy 256×256×256)

- [ ] Slicer profile ghi rõ: vật liệu, nozzle, layer, wall, infill, hướng, support; mọi chi tiết in ≤256 hoặc tách/nối có bản vẽ.
- [ ] Đợt A khối lượng: CP-SHELL → CP-A08 → CP-F01 cân/thử cứng; chỉ giữ offset đạt, mục FAIL quay lại khối lượng trước offset.
- [ ] Đợt B giao diện: boss 625 đế Ø16–16,1, insert M3 boss OD10, gá TT/servo/caster đế 37×32, khay điện 120×100, máng dây U + tai dây rút.
- [ ] Đợt C băng/máng: puly 36T/48T/20T lỗ 5, pocket S3 khe 45, kênh bóng 43–48.
- [ ] Đợt D khớp/vòng bi: trục Ø5 + 625 + vai/phe E, chốt Ø4/Ø6, đệm POM cột, cóc/ratchet, neo ferrule.
- [ ] Đợt E leo: fixture FX-CLIMB theo tiết diện xà đo thật; CP-LATCH giả định cũ không tính PASS.
- [ ] Mỗi coupon: cân, đo kích thước, ảnh, PASS/FAIL theo sổ khớp; layout in tính lại sau coupon đạt.

## Cổng 2 — Lắp ráp

- [ ] Chassis: khung dưới đáy y=6 vát 45°, bánh lái Ø65 + 2×625/bên, caster mặt gá y=35 + shim, vòng quét trống kiểm bằng dưỡng Ø48/Ø56.
- [ ] Băng: trục BSLO/BSHI + 625 hai đầu, puly 36:36 đồng pha, cánh PAD1–8 pitch 64, M3 48:20 tâm 60,34, con lăn hút + trục trung gian.
- [ ] PET comb đáy y=4,0 hoặc chặn cứng 3,5; chia đoạn mềm; không cày khi ấn nền lún 2.
- [ ] Khay/máng: S1 25:20, S3 cam/ngón pocket 45, cửa CH0/CH3, lò xo đóng mặc định mất điện.
- [ ] Cờ: S2 kẹp over-center + lò xo, S4 20:30, thanh song song, cột 135/lá 90×60.
- [ ] Cột/tời/móc: ống telescopic + đệm POM, chốt Ø6 + chỉ thị, tời 20:60, tang/spool đồng trục, cóc/phanh, cáp 2:1 + neo ferrule, móc/con lăn/ngón C07.
- [ ] Điện: ThingBot khay 120×100 ngoài đường bóng, PS2, công tắc mặt ngoài, đế pin kẹp chắc, máng dây U + mốc mỗi 80–100/góc cua/cách nối 20–30, nhãn hai đầu dây, vòng chùng khớp động.
- [ ] Kiểm sáu mặt + gập/mở: bao gập ≤292×292×470, mở một chiều ≤500, cao ≤850; không cạnh sắc, không chi tiết rời, bóng tháo được khi tắt nguồn.
- [ ] Cân từng cụm + tổng; cân 4 điểm khay 0/8 bóng: caster 28–30% mỗi trạng thái, trái/phải 48–52%.

## Cổng 3 — Bench điện và cơ cấu

- [ ] Rail servo 5 V: dòng từng servo + đồng thời, sụt áp, reset/brownout, nhiệt; pin thấp nhất vẫn đạt.
- [ ] M3 48:20 tải 8 bóng pin thấp ≥30 lần thu: tốc băng ≥0,20 mọi lần, trung vị ≥0,22, dòng/nhiệt/kẹt log.
- [ ] S3 đúng 1 bóng ≥98/100 ở chứa 1/4/8; xả đúng rãnh 15/95/130; mất điện ngón/cửa đóng.
- [ ] Cờ: kẹp 25–40 N, kéo tuột ≥15 N, cắm lỗ Ø45 ≥45/50, nghiêng ≤45°.
- [ ] Leo fixture: triển khai → khóa chốt → móc → nhả chốt → nâng → mất điện giữ 60 s + rung → hạ có kiểm soát → rút; ghi lực/dòng/thời gian/trượt/biến dạng.
- [ ] PS2: mất tín hiệu dừng an toàn, hồi phục neutral ≥300 ms + Start, không tự mở cổng/khóa khi trạng thái chưa xác nhận; TRAVERSE/Nước khóa cứng.
- [ ] Khớp chu kỳ theo sổ K01–K28: bánh lái, băng, con lăn, S1/S3/S2/S4/S5, cột, tời/cóc/phanh, puly động/dẫn, neo cáp.

## Cổng 4 — Chạy sân EVA mềm lún ~2 mm

- [ ] Đo chênh lún caster/bánh lái ≤0,5; chỉnh shim caster.
- [ ] Tiến/lùi thẳng 20 lần: caster tự xếp hướng, không lệch quá mức lái sửa, PET comb/khung không cọ.
- [ ] Quay tại chỗ 20 lần mỗi chiều (creep + ramp): không kẹt/reset/va vòng quét, dòng/sụt log.
- [ ] Qua gờ 1 mm và 2 mm mỗi loại 20 lần: không kẹt/giật/reset.
- [ ] Dừng trước gờ núi 15 mm mọi hướng tiếp cận; không caster/bánh lái đâm leo gờ.
- [ ] Thu 8 bóng trung vị ≤13 s P90 ≤18 s; vòng chất lượng, cờ, leo Đất theo mốc chiến thuật; va chạm/kẹt/can thiệp ghi log không xóa.
- [ ] Thăm dò 10 rồi confirmation 20 riêng sau đóng băng robot/caster/firmware/mapping; không cộng dồn hai đợt.

## Cổng 5 — Đóng gói bàn giao

- [ ] Một bản hiện hành: mô hình, STEP/STL/DXF, bảng thông số, sổ khớp, hướng dẫn lắp, phiếu tick, trang 3D tải mới kiểm tương tác.
- [ ] Nhãn trung thực: PARTIAL/DRAFT tới khi coupon/bench/nguyên mẫu/BTC đủ; TRAVERSE/Nước FAIL ghi rõ.
- [ ] Nguồn mọi số: Luật gốc/đo thật/coupon/bench; số giấy ghi giấy.
- [ ] Kiểm độc lập: khối lượng/CG/caster, bao, giao thoa, đường bóng, truyền động, khóa leo, STL đóng/bbox/hướng lắp, sáu mặt, trang 3D.
