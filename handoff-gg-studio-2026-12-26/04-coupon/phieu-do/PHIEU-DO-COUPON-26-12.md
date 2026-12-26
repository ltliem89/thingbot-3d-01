# PHIẾU ĐO COUPON P17-E — bản in thật 26/12/2026

PARTIAL/DRAFT — SIM_UNCALIBRATED. Ngưỡng là ngưỡng sàng lọc của Mỹ, không phải luật BTC. Thiếu món nào ghi BLOCKED món đó, không điền 0, không lấy số catalog/SIM thay số đo.
Ghi trước đo: máy in/profile/vật liệu/lô nhựa/ngày-giờ/người in/đo/kiểm; thước kẹp ≤0,05 mm, cân ≤0,1 g; ảnh 4 mặt + mặt lỗ kèm thước. Đo 3 lần, ghi cả 3 số thô vào PHIEU-RAW-COUPON-P17E.csv.

## 1. Kích thước (PASS khi mọi lần đo trong dung sai)
| Mã | Danh nghĩa (mm) | Dung sai |
|---|---|---|
| E01 ×2 | bao 38×44×12; pad 34×32; slot Ø4,4 tại (±11,±12) | bao ±0,3; slot ±0,2 |
| E01b ×2 | ID Ø56, OD Ø62, cao 6 | ID +0,3/−0 |
| E02 CAD | bao 120×100×15; lòng ≥118×98; boss Ø10 lỗ Ø3,4 tại (±45,±35); notch 20 | bao ±0,4; lỗ ±0,2 |
| E03 | bao 80×61×9; lỗ công tắc 31×26 | lỗ ±0,3, ≥30,5×25,5 |
| E04 ×2 | bao 140×16×13,5; khe ray 81; hở dưới cầu 10,5 | khe ±0,5; hở ≥10,0 |
| E05 ×2 | bao 40×40×10; hốc sâu 2,5; 4 lỗ Ø4,4 | bao ±0,3; lỗ ±0,2 |
| E06a–d | lòng máng ≥11,5×13; cung tâm R30; chừa đầu nối 20 mỗi đầu | R 30±1 |
| E07a ×2 + shim ×6 | 32×37×3; shim 0,5/1,0/1,5 | bao ±0,3; dày shim ±0,05, cong ≤0,2 |

## 2. Cân từng thân 3 lần (g) — so dải ước, lệch thì ghi profile thật, không sửa mass robot
E01 4,9–7,7 · E01b 1,6–2,5 · E02 CAD 16,8–26,2 · E03 8,1–12,6 · E04 4,1–6,4 · E05 5,5–8,7 · E06a 5,2–8,2 · E06b/d 4,3–6,7 · E06c 4,6–7,2 · E07a 1,4–2,2 · shim 0,2–1,1.

## 3. Fit linh kiện thật (không cưỡng ép/mài — phải mài là FAIL)
- Caster Đồ Sáng Tạo vào E01/E07a+shim 0/0,5/1/1,5: pitch lỗ thật X×Z, Ø lỗ, trail, bao quét Ø so vòng E01b Ø56, cao tổng, mass, rơ trục; xoay 360°×20 mỗi chiều, tải đứng 10 N, rơ dọc ≤0,3.
- ThingBot thật vào E02: tháo/lắp 10 lần, đầu nối không kẹt, notch không cọ dây; tải giữa khay 2/5 N, võng ≤1,0 tại 5 N.
- Công tắc thật qua lỗ E03: bật 50 lần, không kẹt/nứt góc lỗ.
- Bó dây thật qua E06a–d: uốn R30, chừa đầu nối ≥20 đo thước, kéo neo 5 N ×20 chu kỳ, dây không bị mép cắt.
- E01 kê 2 đầu ray ép giữa pad 5/10/20 N: võng ≤0,5 tại 10 N, dư ≤0,1. E04 ép giữa cầu 5/10 N: võng ≤0,5 tại 10 N, hở còn ≥9,5; so bản bridging không support vs bản có support. E05 bắt vít kéo 25/50 N, ép 100 N: không tuột/nứt, dịch ≤0,5.
- Mỗi coupon lắp/tháo vít 10 lần, ghi độ lỏng.

## 4. STOP ngay
Nứt vỡ khi tải, vít/insert tuột, dây bị cắt, caster kẹt cứng, nguy cơ điện/đứt tay: dừng, chụp hiện trường, không tăng tải.
