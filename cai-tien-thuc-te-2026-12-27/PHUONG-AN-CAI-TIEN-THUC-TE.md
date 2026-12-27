# Phương án cải tiến ThingBot HG-1 hiệu quả cao, chế tạo thật

## Kết luận
Chưa chế tạo nguyên trạng. Kiến trúc đúng hướng (2 bánh Ø65 vi sai + 2 caster, FIFO một làn, escapement A/B, cờ kẹp lò xo, tời khóa pawl, leo Đất) nhưng 4 cổng vật lí 0/4 PASS. Ưu tiên sửa P0 dưới đây, coupon từng cụm, bench thật, rồi mới nguyên mẫu.

## P0 — sửa trước coupon
1. **FIFO tự cấp bóng:** lòng trong 43,5–44,5 mm (bóng lớn nhất +3 mm), dốc liên tục 2,5–3,5° theo chiều xả, cua U ramp liên tục, nắp chống bypass cao thêm để khe trên bóng 4–5 mm (hiện 0,675 mm), tấm lệch hướng 30–45° cửa vào, chặn ngõ cụt, phễu cửa ra, flap một chiều. Định nghĩa sức chứa 7 FIFO + 1 pocket, cờ báo đầy, bóng 9 không ép kênh.
2. **Cổng FIFO→máng + state machine S1/S3:** S1 tới góc → chờ 150–250 ms → A mở/B đóng nạp 1 → A đóng → dwell → B mở xả → B đóng. Cữ index cam/R1/R2/R3 lặp góc ≤0,5°, phanh máng 0,035–0,055 N·m, lưỡi mềm giảm tốc cam/R1 (tốc độ ra ước 1,19 m/s).
3. **Cờ hạ cắm thật:** kẹp → nâng tránh va → định vị → hạ cắm tới cữ sâu → dwell → nhả → nâng tay rỗng → gập. Không nhả ở vị trí nâng 65°. Đo cột/lỗ thật (lỗ Ø45 sâu 45 theo gói luật, cần đo sân).
4. **Logic leo:** cho phép Đất, cấm tuyệt đối Nước/traverse trong firmware + viewer + chốt cơ khí. Sửa lỗi chặn Đất khi Nước chưa PASS.
5. **Khối lượng/CG:** giảm ≥60 g xuống ≤2.375 g, ưu tiên phần cao để hạ CG 144,6→~120 mm, giữ caster 28–30% cân 4 điểm. Khoét khung không chịu lực, mica/PET tấm phẳng, liền khối giảm vít, infill 15–25% vùng nhẹ. Không giảm gá caster/TT/servo/tời/cột.
6. **Caster/di chuyển:** đo trail/vòng quét thật, shim 0,5 mm, cân 4 điểm; thử A/B caster TPR Ø25 và Ø32 hốc lõm giữ cao độ; gối ngoài 625ZZ cho trục bánh; ramp gia tốc 0,3–0,4 m/s², trim cặp TT lệch rpm <3%, quay vòng cung/3 điểm nếu spin kẹt caster.

## Thông số vật lí chốt để bench
- Lái Ø65: 90 rpm→0,306 m/s; 110,7→0,377 không tải; có tải kỳ vọng 0,255–0,317 m/s. Mục tiêu EVA trung vị ≥0,30, thấp nhất ≥0,27 m/s. Không dùng 200 rpm cho 1:90.
- Cản lăn EVA ước 1,07–1,89 N; mô-men 0,18–0,31 kg·cm/động cơ, tăng tốc 0,5 m/s² tới ~0,51 gần định mức 0,6. Lực kéo ổn định ≤1,5 N đạt, >2,2 N FAIL sửa caster.
- Caster tải tổng ~6,98 N (29,24%), mỗi caster 3,49 N; trail 10 mm làm tải tiến/lùi lệch ~30,6/28,0% nếu cơ sở 220 mm.
- M3 đai 512/C220 đúng (36T). Tăng tốc 48:20: v=0,00288×rpm; cần ≥69,4 rpm tải cho 0,20 m/s, ≥76,4 cho 0,22. Jack 16:32 mặt roller 1,309× băng, stripper khe 32 mm. Tensioner ±3 mm khóa cứng, đồng trục ≤0,3 mm. Sửa BOM 36:36 và 16:32.
- Tời 20:80 + cáp 2:1, tang r15: M4 cần ~0,556 kgf·cm, dự trữ ~1,35× chưa đạt 1,5×. Thử tang r13 (dự trữ ~1,56×, chậm hơn 13%). Pawl thép ăn răng ≥2,5 mm, hai pawl lệch nửa bước tụt ≤1,31 mm, neo cáp thử ≥40 N.
- Điện: vận hành tuần tự 2,0–3,5 A rail, đỉnh kiểm soát 4–6 A, kẹt đồng loạt >8 A cấm xảy ra. Ramp TT 200–300 ms, khóa liên động lái/tời/servo, giới hạn góc cách cữ 5–10°, timeout cơ cấu. Pin 18650 xả cao cặp cố định, chênh <0,02 V, dừng pack <6,4–6,6 V có tải.

## Chiến thuật hiệu quả
Một màu một lượt FIFO. Lượt xanh R3→R2→R1 (15+10+5) rồi cờ 40 = 70 trước hệ số. Lượt cam tối đa 40. Cắt thu 2:10, về xà 2:30, leo Đất giữ ≥5 s. Tiếp cận cụm bóng 25–30 mm/s, không đâm hàng bóng tốc độ cao.

## Còn FAIL/BLOCKED
Mass FAIL; FIFO hình học vận hành FAIL; cờ trình tự FAIL; caster/FIFO/jack/điện BLOCKED; MG90S chờ BTC; giới hạn dòng ThingBot chưa công bố; Nước FAIL khóa; chưa coupon/bench/cân/nguyên mẫu/thi thử 20 trận.
