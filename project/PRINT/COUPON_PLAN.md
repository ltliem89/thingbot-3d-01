# Kế hoạch coupon in trước — partial-12 climb-v2 candidate

> PARTIAL/DRAFT — SIM_UNCALIBRATED; trạng thái mọi coupon: **CHUA_IN**. Coupon giao diện nào đạt mới mở in chi tiết thật của giao diện đó.
> Khổ máy khóa 256×256×256 mm. Đã có 10 coupon STL trong `COUPONS/` xếp 2 mặt (`COUPON_PLATE_LAYOUT.csv`, `COUPON_MANIFEST.csv`); CP-CAS chưa có STL, BLOCKED đo đế caster. Chưa chốt máy/vật liệu/profile nên chưa gọi READY_TO_PRINT.

| Thứ tự | Mã | Coupon | Tiêu chí đạt | Cổng |
|---:|---|---|---|---|
| 1 | CP-BOSS | Boss M3 OD9/OD10, clearance 3.4, pilot 2.5 | Siết/tháo 5 lần không nứt, insert không xoay/tuột | Coupon đạt mới in chi tiết thật của giao diện tương ứng |
| 2 | CP-SEAT | Seat 625 Ø16.0 và Ø16.1 + gờ/nắp | Ổ 625 ép nhẹ, quay trơn, endplay 0.2-0.5 mm | Coupon đạt mới in chi tiết thật của giao diện tương ứng |
| 3 | CP-TT | Hốc TT + nắp kẹp + trục mẫu | Khe ôm 0.3-0.5 mm/bên, đồng tâm ổ 625, tháo/lắp 3 lần | Coupon đạt mới in chi tiết thật của giao diện tương ứng |
| 4 | CP-GUI | Cột 15x15/12x12 + guide/shim | Khe 0.15-0.30 mm/bên, trượt không kẹt, khóa giữ tải | Coupon đạt mới in chi tiết thật của giao diện tương ứng |
| 5 | CP-PUL | Puly GT2 M3/S1 + hub/trục/đai | 20 vòng hai chiều không leo/tuột, lệch mặt đai <=0.5 mm | Coupon đạt mới in chi tiết thật của giao diện tương ứng |
| 6 | CP-M3A | Cặp truyền M3 48:20 tâm 60,34 slot 58,9–61,9 + bracket/trục | Backlash/runout đo được, không nhảy răng khi tải bench; chưa chốt khi chưa bench | Coupon đạt mới in chi tiết thật của giao diện tương ứng |
| 7 | CP-S3 | Pocket S3 tâm ngón 51/khe sáng 45 + cam/link | Đúng 1 bóng lặp lại, không double-feed/kẹt; bench bóng thật | Coupon đạt mới in chi tiết thật của giao diện tương ứng |
| 8 | CP-CAS | Đế caster 4 lỗ theo số đo thật | BLOCKED tới khi đo đế; chạm sàn ±0.3 mm, tải tĩnh không nứt/lún | Coupon đạt mới in chi tiết thật của giao diện tương ứng |
| 9 | CP-CHA | Khớp khung hông-dầm ngang | Hở <=0.3 mm, chéo lệch <=0.5 mm, tháo/lắp 3 lần | Coupon đạt mới in chi tiết thật của giao diện tương ứng |
| 10 | CP-JAW | Kẹp cờ S2 + cóc/pawl S5 | Mất điện vẫn giữ, servo mở/nhả được, không trượt khi kéo/treo thử | Coupon đạt mới in chi tiết thật của giao diện tương ứng |
| 11 | CP-THIN | Tấm PETG 1.5 mm dài B05/SHELL1 mẫu cong vênh | Không cong làm mất khe bóng; nếu FAIL tách B05/nối sleeve hoặc đổi hướng/vật liệu | Coupon đạt mới in chi tiết thật của giao diện tương ứng |

Chi tiết stack gá–shim–vít–jig từng giao diện: `COUPON-B-PAIR.md` cùng thư mục.

## Coupon riêng partial-11

- **CP-M3A (48:20):** puly GT2 48T/20T thật, đai 190 mm, tâm 60,34 mm, slot 58,9–61,9 mm; đo tốc độ băng không tải/8 bóng/pin thấp, dòng trung bình/đỉnh, sụt áp, nhiệt, trượt/nhảy răng, kẹt ≥30 lượt thu. Cổng: trung vị có tải ≥0,22 m/s, tối thiểu ≥0,20, P10 ≥0,19, kẹt lặp/can thiệp = FAIL. FAIL thì dự phòng 47:20 đai 186 tâm 58,87.
- **CP-CASTER-SHIFT:** cân 4 điểm khay 0/8 sau dịch mạch +6 mm, receiver +15 mm, công tắc hông trái trước; caster thật phải 28–30% cả hai trạng thái, lệch trái-phải ghi riêng.
- **CP-SW:** công tắc tại (-88.5, 50, 48): khe cánh gạt/con lăn/pin, chống va, với tay tắt khẩn; định mức dòng BLOCKED đo kit.
- Coupon đạt trên giấy/mô phỏng không đóng bench; ghi vật liệu, máy, profile, hướng in, số đo và ảnh cho từng coupon.


## Coupon/fixture leo climb-v2 (đợt 5)
Chi tiết climb-v2 mới là envelope MAKE/BUY, chưa STL/STEP riêng. Fixture `COUPON-FIXTURE-BENCH-LEO.csv` CL-01..CL-08 là cổng đóng: cột telescopic, PIN/Bowden, tời hai tang 24:72 + dự phòng 20:80, cóc/phanh, ma trận xà C07/C07R, fixture tích hợp Đất, TRAVERSE khóa (FAIL), cân mass/CG/caster. Chưa fixture đạt thì không phát hành in/lắp cụm leo.


## Coupon/fixture leo climb-v3 (đợt 6)
Chi tiết climb-v3 mới là envelope MAKE/BUY, chưa STL/STEP riêng. Fixture `COUPON-FIXTURE-BENCH-LEO-V3.csv` + coupon offset tầng 1 (`MASS_OFFSETS_CLIMB_V3.csv`) là cổng đóng: chốt PIN ngắn, overlap 60, cáp pitch/fleet, tời hai tang 24:72 + dự phòng 20:80, cóc/phanh, ma trận xà C07/C07R, fixture tích hợp Đất, cân mass/CG/caster. Mass chưa offset FAIL 2400; chưa coupon offset đạt thì không phát hành in/lắp cụm leo.


## Coupon partial-14 (đợt 8, QA wave7)
Offset mass-caster-v2 là **mục tiêu coupon-gated chưa cân** (`OFFSETS_COUPON_GATES_PARTIAL14.csv`): cân từng mục, chỉ giữ mục đạt; chưa đạt thì mass 2414,73 g FAIL và caster 28,14% biên mỏng. Coupon leo 7 STL ở `COUPONS_CLIMB/` (`COUPON_CLIMB_MANIFEST.csv`, 1 mặt 256); CP-LATCH-01 là ma trận rãnh giả định, không phải tiết diện xà thật. Insert alu/POM/thép/EVA/lò xo chưa bản vẽ gia công, lỗ mating kit/xà provisional. Layout 152/9 filament ước 913.6 g/27.39 giờ chưa slicer. Chưa coupon đạt thì không phát hành in/lắp.


## Coupon partial-15 (đợt 10, insert + offset, QA wave9)
Coupon offset 9 STL ở `COUPONS_OFFSET/` (thứ tự CP-SHELL + CP-A08 + CP-F01 trước); coupon insert theo `INSERT_DRAWINGS/COUPON_GATE_INSERT.csv`. **5 FAIL gốc offset chỉ đóng khi coupon đạt**, không đóng bằng STL. C03 BLOCKED-cấu thành tới khi cân insert alu đế + CP-C03 đạt cường độ. Định nghĩa khối lượng: `mass_est_g`/`mass_total_g` đã gồm extra (C05 16,90 = 14,00+2,90; WP2 9,63 = 8,83+0,80), cấm cộng trùng. Layout 160/10 filament ước 970.5 g/29.18 giờ chưa slicer.
