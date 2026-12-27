# Đối chiếu thingbot-v22 (read-only)

Repo tham khảo https://github.com/ltliem89/thingbot-v22.git HEAD 40c95e40832281c4dc9ed5f0ef00abb9cb91e5fe (27/12/2026). Chỉ tham khảo, không sửa/push repo đó. Đây là workbench React/Vite/Three.js mô phỏng/audit primitive + model.json partial-16, không có CAD STEP/STL chế tạo.

## Học
- Delta-ledger candidate không phá hủy, nhãn PASS-SỐ/ĐẠT THỬ/FAIL/BLOCKED, audit phản ví dụ có tọa độ V01–V14.
- Oracle chấm điểm rules.ts, máy trạng thái PS2 control.ts: deadband hysteresis, ramp riêng, ARM neutral ≥300 ms + Start, mất gói >150 ms STOP_LATCH, loại trừ M3/M4.
- M3 F1-610: ma trận 3 cỡ bóng × 8 pha, 90 rpm mô phỏng 24/24, công thức đai hở, trục ống rỗng giảm ~26,7 g, lược 13/khe 16, 5 cánh L bước 122, tiếp cận bóng 25–30 mm/s.
- M4 bánh răng B 16/48×18/48=8:1 module 0,8: nhạy ứng suất POM 13,62–15,62 MPa theo hiệu suất, khảo sát rộng 8 mm, phân biệt module 0,8 vs 32DP, checklist hỏi shop.
- Ngân sách trận 165 s + 15 dự phòng theo P90.

## Không sao chép mù
- Gốc partial-16/P17-D, không phải P17-F 420; mass/CG/caster không chuyển sang.
- Mâu thuẫn nội bộ TT 1:120/SG90/không MG90S vs TT 1:90/MG90S chờ BTC; theo P17-F + BTC.
- Mapping servo khác P17-F; chính sách khóa Đất khi Nước fail ngược kế hoạch leo Đất.
- M3 mô phỏng 2D giả định μ/lò xo/mút, chưa 9 bóng/lệch ngang/trượt đai/dòng/xả; M4 chưa duyệt mua/leo, shop chưa xác minh.
- Code web không phải firmware thi, chưa pinout/nạp bo.
