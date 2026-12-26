# W05 — Đường bóng: chọn khay 2×4 FIFO (quyết định giấy, 26/12/2026)

## Quyết định
**Chọn Mẫu A khay 2 hàng × 4 bóng** làm chính; ray S (Mẫu B, dốc 4,2°, R tâm 24,5, dài tâm 348 mm cho 8 bóng pitch 44) giữ dự phòng nếu khay cầu vòm/kẹt khi thử bóng thật. Lý do: khay vừa bao (4 tâm pitch 44 → footprint 172 mm trong lòng 182, dư 5/bên; 2 hàng cách 52 → 92 mm), FIFO ép thứ tự bằng chia làn thụ động + cửa S3 hai ngón, không thêm servo, dễ tháo/bảo trì hơn ray S cắt qua PAD4/TOP1R.
- Thứ tự: hàng trước thoát hết → hàng sau mới lăn vào vùng hội tụ sau ô chờ; cấm xuyên ngang bóng khác; ID ô trống + hàng chờ vật lý, cấm gán ô theo chiều dài mảng, cấm 8 bóng cùng tọa độ xuất phát.
- S1 máng: GT2 25→20 đai 106, C=30,46 (dự phòng 20→16 đai 96, C=29,97 nếu 25T không mua được); servo 111,69° → máng 139,61°. Mô-men cần ≥0,214 N·m (0,0638+0,00477, η0,8, dự trữ 2) — MG996R đạt giấy, đo tải thật mới khóa. Lặp góc ±2° → đầu máng lệch tới 6,3 mm: rơ riêng ≤2 mm.
- S3 cửa: hai ngón cách 51, dày 6, khe 45; ngón sau đóng → trước mở → trước đóng → nhả sau; cam lò xo hồi đóng khi mất điện. Lực cần T≥F·r/η (vd 5 N×8 mm/0,7=0,057 N·m) — SG90 đạt giấy, chưa đo lực thì chưa duyệt cuối.
- Khe H04 12 mm: bóng Ø40 qua khe sàn phễu — BLOCKED thử bóng thật.

## Ngưỡng bench khóa
Thu 8: trung vị ≤13 s, P90 ≤18 s, 20 lượt tách rõ. Xả ≥98/100 từng mức 1/4/8; đôi/kẹt/tràn/sai màu/can thiệp = 0. Thử đảo 2 màu, đầy, 1/4/8, kẹt, quay/phanh, mất điện (cửa tự đóng, bóng lấy ra được khi tắt điện).
