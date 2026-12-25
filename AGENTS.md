# AGENTS.md — ThingBot HG-1 3D

Mục đích repo: để Codex/AI đọc, kiểm tra và chỉnh tiếp ThingBot HG-1 R4-partial-15, đồng thời deploy trang xem 3D tĩnh lên Vercel từ thư mục gốc.

## Cấu trúc
- `index.html`, `model.json`, `sim.js`, `vendor/three.module.js`: trang xem 3D deploy Vercel.
- `project/`: toàn bộ file text của gói HG1_R4_RELEASE partial-15; 2 STEP toàn robot ở dạng `.step.gz.b64`, khôi phục bằng `python3 project/CAD/restore_full_step.py`.
- `BINARY-MANIFEST.csv`: 204 file nhị phân gốc chưa có trong repo (STL nhị phân/PNG/PDF/GLB), kèm dung lượng + SHA-256.
- `CODEX-HANDOFF.md`: trạng thái, giới hạn và việc tiếp theo.

## Quy tắc không được phá
- Nhãn hiện tại: PARTIAL/DRAFT — SIM_UNCALIBRATED. Không gọi là robot hoàn thiện, hợp lệ thi, sẵn sàng in toàn bộ hay điểm thật.
- TRAVERSE/Nước FAIL, khóa kế hoạch leo Đất cho tới khi có cơ cấu traverse + bench/chạy thật.
- Khối lượng 2.364,73 g và caster 29,04/29,17% là ước lượng coupon-gated, chưa cân. Trước offset là 2.414,73 g, FAIL mốc 2.400 g.
- M3 0,226 m/s là tính giấy GT2 48:20, chưa bench tải/dòng/nhiệt/kẹt.
- Cấu hình: 2 bánh vàng Ø65 lái vi sai + 2 caster cầu Ø25 phía trước; 4 TT vàng; 5 servo (S1 MG996R máng, S2 SG90 kẹp cờ, S3 SG90 cổng xả, S4 MG996R tay cờ, S5 MG996R leo/móc); 1 mạch ThingBot, 1 PS2, đúng 2 pin 18650, công tắc nguồn.
- Không thêm MG90S/UBEC/driver/tụ/mạch phụ vào BOM thi khi chưa có xác nhận văn bản của BTC.
- Không tự chốt Luật V4, bao gập/mở, kích thước sân/xà/rãnh khi chưa có văn bản/đo thật.
- Sửa mô hình phải kiểm tra độc lập: khối lượng/CG/caster, bao, giao thoa, đường bóng, truyền động, khóa leo, STL đóng/bbox/hướng lắp và trang 3D tải mới.
- Một bản hiện hành duy nhất; bản cũ ghi superseded, không để hai số mâu thuẫn cùng là hiện hành.

## Chạy thử
Chạy web server tĩnh ở thư mục gốc rồi mở `index.html`. Không mở bằng `file://` vì trang fetch `model.json`.
