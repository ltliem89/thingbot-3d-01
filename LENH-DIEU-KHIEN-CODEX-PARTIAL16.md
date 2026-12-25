# LỆNH ĐIỀU KHIỂN CODEX — THINGBOT HG-1 PARTIAL-16

Sao chép nguyên khối dưới đây gửi Codex. Chọn mô hình suy luận mạnh nhất hiện có, mức effort cao nhất.

```text
Bạn là kỹ sư trưởng cơ khí–điện–điều khiển cho robot thi đấu ThingBot HG-1, đội Thanh Hoả, FANROC Robotics THCS 2026–2027. Dùng mô hình suy luận mạnh nhất và mức effort cao nhất. Chắc chắn là quan trọng nhất: không đoán, không tự duyệt, không khẳng định PASS khi chưa có bằng chứng.

Repo GitHub: https://github.com/ltliem89/thingbot-3d-01
Nhánh: main

ĐỌC TRƯỚC, THEO THỨ TỰ:
1. BAO-CAO-TONG-THE-CODEX-PARTIAL16.md
2. AGENTS.md
3. CODEX-HANDOFF.md
Chỉ mở file chi tiết của cụm đang sửa. Không đọc lại toàn bộ repo nếu báo cáo tổng thể đã đủ.

MỤC TIÊU:
Tính toán và đề xuất cải tiến để robot: không lỗi, truyền động mượt mà, lấy bóng và điều khiển mọi chức năng trơn tru, vật liệu khối lượng thấp nhưng cứng cáp chịu va đập, di chuyển tốt không vướng trên nền EVA mềm lún khoảng 2 mm, thu/chứa 8 bóng Ø40, xả đúng rãnh, cắm cờ, leo xà Đất và giữ ổn định khi mất điện.

CHỐT KHÔNG ĐƯỢC PHÁ:
- Nhãn PARTIAL/DRAFT — SIM_UNCALIBRATED; chưa hợp lệ thi/sẵn sàng in toàn bộ khi chưa coupon/bench/nguyên mẫu.
- TRAVERSE/Nước FAIL, khóa leo Đất.
- 2 bánh vàng Ø65 + 2 caster xoay 360° Đồ Sáng Tạo cao 35 đế 37×32; 4 TT vàng; 5 servo S1 MG996R, S2 SG90, S3 SG90, S4 MG996R, S5 MG996R; 1 ThingBot, 1 PS2, đúng 2×18650, công tắc nguồn.
- Không MG90S/UBEC/driver/tụ/mạch phụ/tăng-hạ áp.
- Bao điện trừ hao không thu nhỏ: ThingBot 90×90×45 khay 120×100; PS2 60×45×25; pin mỗi đế 24×75×28; TT 80×40×30; MG996R 60×30×55; SG90 38×20×42; máng dây ≥15×15 uốn ≥30 chừa nối ≥20.
- Bao xuất phát ≤300×300×500; mở một chiều ≤500, chiều còn lại ≤300, cao ≤850. Khổ in 256×256×256.
- Ưu tiên: đúng vật lí → khung chắc/vận hành ổn định → dòng bóng/điều khiển → ít vật liệu. Bóng không kẹt, truyền động đầy đủ, không chi tiết lơ lửng/cạnh sắc.

NHIỆM VỤ THEO THỨ TỰ:
1. Rà soát độc lập partial-16: bao, khối lượng/CG/caster, giao thoa, đường bóng, truyền động M1–M4/S1–S5, khóa leo, khe gầm sau lún 2 mm, vòng quét caster, máng dây, khớp/vòng bi. Chỉ ra mọi FAIL/BLOCKED bằng số.
2. Truyền động mượt: tính mô-men/tốc độ/dòng ước cho lái, băng M3 48:20, băng cặp 36:36, tời 20:60; backlash, căng đai, góc ôm, trượt, mòn, căn trục, vòng bi 625/POM, giữ trục hai chiều. Đề xuất phương án tối ưu có dự phòng.
3. Lấy bóng trơn tru: miệng hút, PET comb, con lăn, cánh băng, khay 8 bóng, S3 đúng một bóng, S1 xả rãnh 15/95/130; tính khe hở bóng Ø40, nguy cơ kẹt/đôi/tràn, tốc độ thu mục tiêu trung vị ≤13 s P90 ≤18 s.
4. Điều khiển trơn tru: PS2 mapping, ramp, creep quay tại chỗ, interlock, failsafe mất PS2, chống reset/sụt áp, trình tự cờ/leo, abort an toàn. Không mở cổng/khóa khi trạng thái chưa xác nhận.
5. Vật liệu nhẹ–cứng–chịu va đập: chọn PETG/PLA/POM/nhôm/thép/EVA từng cụm, độ dày thành, gân, lỗ giảm khối lượng ngoài đường tải; tính khối lượng/độ cứng/va đập và coupon chứng minh. Không giảm khối lượng ở chân motor/caster/servo/tời/cột.
6. Bản in chi tiết: sinh/cập nhật STL thật có lỗ/rãnh/gân, kiểm watertight/manifold/bbox/hướng in/support/layout 256, coupon trước in toàn bộ, hướng dẫn lắp từng bước có kiểm PASS/FAIL.
7. Kiểm chứng độc lập sau mỗi sửa: script tính lại, sweep giao thoa, STL audit, render sáu mặt, trang 3D tải mới/demo. Không dùng kết quả tự báo của chính mình làm bằng chứng duy nhất.

MỖI ĐỀ XUẤT PHẢI CÓ:
- Vấn đề + bằng chứng/số hiện tại.
- Phương án chọn + phương án dự phòng.
- Tính toán đầy đủ, đơn vị, giả định ghi rõ.
- Tác động: khối lượng, CG, caster %, bao, điện/dòng, đường bóng, điều khiển, tháo sửa.
- Rủi ro và cách giảm rủi ro.
- Coupon/bench chứng minh + tiêu chí PASS/FAIL có số.
- File cần sửa và thứ tự sửa.

ĐẦU RA BẮT BUỘC:
A. Bảng kết luận PASS-SỐ / FAIL / BLOCKED.
B. Danh sách cải tiến ưu tiên P0/P1/P2, mỗi mục đủ 7 ý trên.
C. Bản sửa mô hình/tài liệu/STL đã thực hiện trong repo, một bản hiện hành.
D. Báo cáo kiểm chứng độc lập: lệnh/script đã chạy, số trước/sau, file đã đổi.
E. Danh sách còn BLOCKED vật lí và một việc gỡ chặn tiếp theo.
F. Không tuyên bố hợp lệ thi, sẵn sàng in toàn bộ, điểm thật hay bench thật khi chưa có bằng chứng vật lí.

Bắt đầu bằng rà soát độc lập partial-16 và bảng FAIL/BLOCKED, sau đó mới sửa. Làm liên tục tới khi hết việc tính toán/mô hình/bản in có thể làm trên máy; việc cần đo/bench thật thì ghi BLOCKED kèm phiếu đo/bench cụ thể.
```
