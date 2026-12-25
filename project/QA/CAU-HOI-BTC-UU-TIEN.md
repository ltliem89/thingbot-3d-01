# CÂU HỎI BTC ƯU TIÊN — THINGBOT HG-1

**Trạng thái:** `CHUA_GUI`. Agent luật/BOM chỉ soạn trong sprint 5 giờ 25/12/2026; không gửi BTC/RFQ, không mua, không in thật.  
**Câu mở đầu đề xuất khi Mỹ/Liêm gửi:** “Kính đề nghị Ban tổ chức xác nhận văn bản các điểm dưới đây để đội chốt thiết kế; các số mô hình hiện tại chỉ là ứng viên PARTIAL/DRAFT, chưa khẳng định hợp lệ thi.”

## Đợt 1 — chặn chốt partial-11/in/mua

### BTC-01 — Luật gốc và kiểm tra
1. Xin Luật V4 gốc, phiên bản/ngày ban hành, phụ lục sửa đổi/Q&A và phiếu kiểm tra 24 mục.
2. Quy trình kiểm tra trước trận, dung sai đo, cách xử lý khi xe sát giới hạn và quyền sửa tại sân là gì?

### BTC-02/03 — Bao hình
1. Giới hạn bao gập và bao mở theo từng trục là bao nhiêu? Trục nào là ngang/cao/sâu?
2. Đo ở trạng thái nào: xuất phát, mở tối đa, đang cắm cờ, đang leo, sau trận?
3. Bộ phận nào tính vào bao: cờ đặt sẵn/cờ đang cầm, dây tời, móc, máng, cánh băng, bánh/caster, dây điện, vít, đầu thu PS2?
4. Xe được mở cột/máng/cờ từ thời điểm nào, trong vùng nào, có giới hạn thời gian mở không?

### BTC-08 — TT và truyền động ngoài
1. TT được phép theo mã/tỉ số/điện áp nào? Có bắt buộc đồng bộ kit không?
2. Có được dùng bánh răng/puly/đai ngoài để đổi tỉ số truyền từ TT không? Có giới hạn tỉ số tổng/từng cụm không?
3. Có được mở vỏ TT, thay hộp số, thay trục/bánh răng trong TT không?
4. Cách nhận diện TT hợp lệ và TT dự phòng/thay thế khi hỏng là gì?

### BTC-06/07 — Servo
1. Servo được phép theo loại/mã/biến thể nào? SG90 và MG996R có bắt buộc đúng hãng/mã không?
2. MG90S có được thay SG90 không? Servo quay liên tục có được tính là servo hay bị cấm?
3. Cách đếm 5 servo, servo dự phòng và thay thế khi hỏng thế nào?

### BTC-04/05 — Điện/linh kiện ngoài BOM
1. Rail servo phải lấy từ ThingBot hay được dùng UBEC/driver/tụ/BMS/cầu chì/mạch phụ?
2. Giới hạn điện áp/dòng cổng M1–M4 và S1–S5, sơ đồ đấu dây được phép là gì?
3. Công tắc nguồn yêu cầu dòng/vị trí/tiếp cận thế nào?

### BTC-09 — Pin
1. Quy định 2×18650: dung lượng/dòng xả/đế pin/dây nối thế nào?
2. Có được thay pin giữa trận/giữa các trận, mang pin dự phòng, sạc tại sân không? Ai được thay và ở trạng thái nào?

## Đợt 2 — sân, điểm và vận hành

### BTC-10/11 — Sân/núi/rãnh/cờ/xà
1. Kích thước, cao độ, dung sai và vật liệu núi, 3 rãnh, lỗ cờ, xà Đất/Nước là gì?
2. Đường kính/khối lượng bóng, đường kính pole cờ, kích thước lá cờ và tiêu chí bóng/cờ được tính là gì?
3. Điều kiện Chạm/Đất/Nước, tự đỡ, đẩy nhẹ qua vạch, giữ ổn định cuối trận và vật liệu dây tời được phép là gì?

### BTC-12/13/14 — Người chơi, điểm, sự cố
1. Human Player được làm gì, ở đâu, khi nào?
2. Điểm/penalty từng nhiệm vụ, va chạm, bóng sai màu/rãnh, cờ đổ, leo trượt, can thiệp là gì?
3. Mất PS2, mất điện, kẹt bóng, hỏng servo/TT, thay linh kiện và dừng trận xử lý thế nào?
4. PS2 dự phòng: tay cầm/đầu thu chính và dự phòng được mang, ghép nối, thay thế ra sao?

### BTC-15/16 — Vật liệu, khối lượng, cảm biến/điều khiển
1. Giới hạn khối lượng, vật liệu in 3D/mica/kim loại, cạnh sắc, chi tiết tự chế và thanh dài là gì?
2. Cảm biến nào được phép, có được tự động hóa/camera/AI/Wi-Fi/Bluetooth/mạch điều khiển phụ không?
3. Macro trên PS2 và khóa liên động phần mềm có giới hạn gì không?

## Nhãn phải giữ tới khi có trả lời

- `PARTIAL/DRAFT — SIM_UNCALIBRATED`
- `CHUA_GUI` cho BTC/RFQ chưa gửi
- `BLOCKED_BUY_FINAL`, `BLOCKED_PRINT_FINAL`, `BLOCKED_KHANG_DINH_HOP_LE`
- Không ghi `READY_TO_PRINT`, `READY_TO_COMPETE`, `DIGITAL_RELEASE` khi chưa đóng cổng tương ứng.
