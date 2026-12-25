# Hướng dẫn lắp phần sửa partial-16 — ThingBot HG-1

Nhãn: **PARTIAL/DRAFT — COUPON-GATED**. Đây là bản in chi tiết cho phần mới/sửa
(gá caster, khung dưới, PET comb, khay ThingBot, máng dây, đế vòng bi 625, coupon).
**Chưa sẵn sàng in toàn robot, chưa hợp lệ thi, chưa cân/bench.** In coupon trước,
đạt từng cổng mới in/lắp chi tiết thật. Trục robot: X ngang, Y lên, Z về trước.
Trục STL: Z lên theo hướng in.

## 0. Coupon trước (bắt buộc)
1. `CP16-CASTER`: đặt đế caster thật 37×32 lên coupon, đo pitch lỗ Ø4 thật.
   Rãnh gá đang phủ tâm ±14×±11 mm; pitch thật ngoài rãnh → sửa script, in lại coupon.
2. `CP16-TRAY`: thử boss Ø9/lỗ Ø3.2, khe dây, độ cứng thành khay.
3. `CP16-DUCT`: luồn bó dây thật (nguồn + servo) qua máng U trống 15×15 và góc R30;
   dây không bị kẹp, bán kính uốn ≥30, chừa ≥20 mm trước đầu nối.
4. `CP16-JOINT`: ép vòng bi 625 vào lỗ đế Ø16.1 sâu 5.2, ép insert M3 vào lỗ thử Ø4.4,
   đo rơ trục Ø5 trong lỗ Ø5.4. Lỏng/chặt quá → chỉnh dung sai trong script.
Chỉ khi 4 coupon đạt mới in chi tiết thật theo layout 3 mặt 256×256.

## 1. Gá caster + shim (mặt y=35)
- Trục xoay caster x=±124, z=87; mặt dưới gá ở **y=35** (caster cao tổng 35).
- Đế caster 37×32 đặt chiều 32 theo X, mép ngoài ≤140, trong bao rộng 290.
- Vùng trống quét caster tối thiểu Ø48, ưu tiên Ø56: không khay pin/dây/vít lọt vùng này.
- Shim 0.5/1.0/1.5 chèn giữa gá và đế caster để cân chênh lún EVA;
  mục tiêu caster lún không hơn bánh lái quá 0.5 mm. Chỉ lắp shim cần thiết, ghi lại độ dày mỗi bên.
- Vít M4 qua rãnh Ø4.4 + đai ốc khóa; kiểm caster xoay 360° không va khung/khay pin.

## 2. Thanh khung dưới (đáy y=6, vát 45°)
- Thay thanh cũ đáy y=3 bằng `P16-RAIL-L/R` đáy **y=6**; nền lún 2 mm còn khe ~4 mm.
- Đầu vát 45° hướng ra ngoài/trước; rãnh giảm khối lượng quay xuống dưới.
- 6 lỗ Ø3.4 bắt khung bên; siết đều, kiểm xe không kênh bánh lái.

## 3. Giá kẹp PET comb (đáy y=4)
- Đáy holder ở **y=4**; PET comb 0.65 luồn rãnh 2.0, chia 8 đoạn theo khe răng.
- 5 vít kẹp Ø3.2; comb phải đàn hồi qua mối nối thảm, không cày nền khi lún 2 mm.
- Kiểm bóng Ø40 lăn qua mép comb vào băng, không kẹt ở khe đoạn.

## 4. Khay ThingBot 120×100
- Khay trong 120×100 (bbox in 132×112 do tai bắt góc), thành cao 12, gân đáy, 4 boss.
- Bao mạch trừ hao 90×90×45 đặt trong khay, ngoài đường bóng/băng/con lăn.
- Dây ra qua khe 18×6 ở 4 thành; không ép dây dưới mạch; chừa ≥20 mm trước đầu nối.
- Kiểm tháo/lắp mạch không tháo khung; công tắc/PS2 tiếp cận được.

## 5. Máng dây U15×15 + tai/móc
- Máng thẳng 120 + góc bo trong R30 dọc hai khung bên và từ ThingBot tới TT/servo/PS2/pin.
- Tai dây rút/móc C mỗi 80–100 mm, tại góc cua và cách đầu nối 20–30 mm.
- Vòng chùng qua khớp động S1/S4/S5/cột leo; kiểm hai đầu hành trình.
- Tách bó nguồn/motor khỏi bó servo/PS2; nhãn hai đầu M1–M4, S1–S5, PS2, BAT, SW.
- Khoảng hở ≥5 mm tới băng/cánh/con lăn/caster/tời, hoặc có vách chắn.

## 6. Đế vòng bi 625
- Băng bóng 4 đế, con lăn hút 2 đế, tang tời 2 đế: lỗ đế Ø16.1 sâu 5.2, lỗ trục Ø5.4.
- Ép 625 (5×16×5) ngồi hết vai; giữ trục hai chiều bằng vai/collar/vòng hãm (chi tiết giữ
  theo sổ khớp partial-16, coupon CP16-JOINT đạt mới khóa).
- Trục quay tay phải trơn, không rơ dọc quá mức, tháo thay được.

## 7. Kiểm sau lắp (chưa bench = chưa đạt)
- Cân 4 điểm khay 0/8 bóng: caster 29±1%; cân từng cụm, ghi shim đã lắp.
- EVA thật lún ~2 mm: tiến/lùi/quay tại chỗ 20 lần mỗi chiều, qua gờ 1 và 2 mm mỗi loại 20 lần;
  không kẹt/reset/cọ khung/comb, caster tự xếp hướng.
- Đo dòng TT lái, sụt áp, nhiệt; kiểm dây không lọt vùng quét caster/băng.
- FAIL bất kỳ cổng nào: dừng, sửa script/thông số, in lại coupon của cụm đó.
