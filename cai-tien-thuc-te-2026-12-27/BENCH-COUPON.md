# Coupon và bench — cổng mở chế tạo

Thứ tự: C0 hiệu chuẩn máy/vật liệu → C1 caster pitch/trail/quét → C2 TT hub/gối → C3 servo horn/tai → C4 jack/stripper → C5 FIFO/escapement → C6 tời/pawl → C7 ngàm mica/PET → C8 cụm tích hợp nhỏ. Coupon FAIL dừng cụm đó, không in toàn xe. Khổ in 256³ gồm brim/skirt.

| Cổng | Ngưỡng PASS |
|---|---|
| Caster | cân 4 điểm 28–32% rỗng, quét 360° không chạm, quay 360° ≤6 s 10/10, seam 2 mm 10/10, gầm sau lún ≥3–4 mm |
| Lái | 2 m EVA trung vị ≥0,30 m/s, thấp nhất ≥0,27, lệch <100 mm/2 m, lực kéo ≤1,5 N |
| M3/thu | 30 lượt băng mọi lượt ≥0,20, trung vị ≥0,22 m/s; thu 100 bóng ≥95, mục tiêu ≥98, 0 kẹt can thiệp |
| FIFO/xả | 30 lượt 8 bóng đúng thứ tự; xả 100 ≥98 đúng một, mỗi đích 30 ≥29, 0 xả 0/2/sai màu |
| Cờ | 30 lượt ≥27, mục tiêu ≥29, đứng sau rút tay, lệch ±15 mm |
| Leo Đất | 30 chu trình không rơi, tụt ≤2 mm, giữ 60 s, mất điện giữ tải |
| Điện | 3 trận 2,5 phút 0 reset/rớt PS2, mất gói >150 ms dừng, ARM neutral ≥300 ms + Start, không tự chạy lại |
| Thi thử | 20 trận/chu trình ≥18 không DNF, thu/xả ≥95/100, cờ ≥9/10 |

Mỗi coupon/bench ghi raw: revision/hash, số đo 3 lần, ảnh/video/log, verdict, lỗi, sửa CAD, retest. Chỉ khi 4/4 cổng PASS thật mới xét nguyên mẫu/nhân bản.
