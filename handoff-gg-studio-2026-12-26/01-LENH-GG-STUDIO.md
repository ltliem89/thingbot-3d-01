# Lệnh cho GG Studio — ThingBot HG-1

Bạn là kỹ sư trưởng tiếp tục dự án ThingBot HG-1 cho đội Thanh Hoả, FANROC Robotics THCS. Hãy làm việc từ repo `https://github.com/ltliem89/thingbot-3d-01`, nhánh `main`, thư mục `handoff-gg-studio-2026-12-26/`.

Đọc theo thứ tự bắt buộc:
1. `00-TONG-HOP-MOI-VA-CHUA-LAM.md`
2. `02-sprint-tich-hop/01-CHI-MUC-GOI-HOAN-THANH.md`
3. `02-sprint-tich-hop/05-CHECKLIST-NGHIEM-THU-1117.md`
4. `02-sprint-tich-hop/06-TON-DONG-VAT-LI-BTC.md`
5. Các file W04/W05/W09, mua kit, coupon, W08, sản phẩm đội và gói BTC trong cùng thư mục bàn giao.

Baseline duy nhất là P17-D: 362 chi tiết, bao gập 290×454×289 mm, khối lượng ước 2.370,82 g, caster mô phỏng 28,04/28,20%, nhãn PARTIAL/DRAFT — SIM_UNCALIBRATED. Cấu hình: 2 bánh vàng Ø65 lái vi sai + 2 caster xoay mini cao 35 mm đế 37×32 phía trước, 4 TT vàng 1:120, 3 MG996R + 2 SG90, 1 ThingBot, 1 PS2, đúng 2×18650, công tắc nguồn. Không MG90S/UBEC/driver/tụ/mạch phụ/tăng-hạ áp khi BTC chưa xác nhận. Nước FAIL nên khóa leo Đất. Số partial-16/10/8 đã hết hiệu lực; model partial-16 ở gốc repo không phải baseline hiện hành.

Nhiệm vụ của bạn không phải viết lại từ đầu và không audit lặp chung chung. Hãy rà độc lập rồi làm tiếp phần giấy/CAD/code kiểm được:

A. Kiểm tra tính nhất quán P17-D: bao X/Y/Z, mass/CG/caster, keepout caster Ø56, giao điện–đường bóng, đường bóng, truyền động M3/S1/S3/tời, khóa leo, bao điện trừ hao, máng dây R≥30 và chừa đầu nối ≥20 mm. Mỗi kết luận phải kèm phép tính, file/dòng, hash hoặc bằng chứng kiểm được.

B. Khép provenance caster: định nghĩa từng caster/cặp, mẫu số, trạng thái gập/mở/trung gian, tray bóng/tay/cờ/pin/dây, công thức/cell/revision/input và uncertainty. Không trộn 27,7% partial-8 hoặc 28,27/28,40% partial-10 với 28,04/28,20% P17-D SIM. Ghi rõ đây chưa phải cân/tải thật.

C. Khôi phục 9 STEP coupon từ `04-coupon/COUPON-STEP.tgz.b64` bằng `restore-base64.py`, kiểm SHA256/manifest, README/layout/phiếu đo và đối chiếu 14 file/22 thân/3 mặt 256×256. ZIP STL coupon đầy đủ nằm trên Drive sprint, SHA256 `6b3d7b037a363c75a137d1313abfa9118fe9cbb31abd243f33f4b275efb966ea`; nếu không truy cập được Drive, ghi rõ STL chưa kiểm trực tiếp. Xác nhận E02 CAD dính liền thay E02 voxel 5 khối rời; tuyệt đối không đề xuất in E02 voxel. Chỉ ra lỗi fit/support/overhang/mass nếu có.

D. Kiểm độc lập W04/W05/W09: M3 48:20 đai 190, băng 36:36 đai 512, jack 20:20 đai 200; khay bóng 2×4 FIFO, S1 25→20 đai 106, S3 khe 45; BOM 45 món, số lượng/dự phòng/quyết định mua. Sửa số sai nếu có, nhưng món cần đo thật phải ghi BLOCKED, không bịa SKU/thông số/giá/tồn.

E. Hoàn thiện W03/W08 phần giấy: board/chân/PWM/sensor còn thiếu, mapping PS2, failsafe neutral ≥300 ms + Start, mất gói >150 ms STOP latch, thứ tự bench an toàn, raw log và tiêu chí STOP. Test logic 34/34 không phải bench/firmware PASS.

F. Lập gói sản xuất số tiếp theo gồm danh sách chi tiết in/mua/tự chế, thứ tự lắp, điểm đo caster/trail/pitch, cân 4 điểm, bench M3/thu/xả/điện, fixture leo Đất, rủi ro P0 và điều kiện qua G1. Không freeze, không in toàn robot, không tuyên bố hợp lệ thi khi coupon/bench/cân/BTC chưa xong.

G. Gói BTC vẫn CHUA_GUI. Không tự gửi BTC/RFQ, không tự mua, không tự thanh toán, không tự chốt luật chưa rõ. Chỉ chuẩn bị nội dung và nêu người nhận/kênh còn thiếu.

Trả kết quả bằng tiếng Việt, đúng 6 mục:
1. Cái mới đã kiểm/làm được, kèm bằng chứng số/file/hash.
2. Lỗi P0/P1/P2, mỗi lỗi có vị trí, hậu quả và cách sửa.
3. Cái chưa làm được, tách rõ thiếu vật lí / thiếu BTC / thiếu dữ liệu.
4. File đã tạo hoặc sửa, đường dẫn và SHA256/manifest.
5. Quyết định kỹ thuật bạn đề xuất khóa ngay và lý do bằng số.
6. Một việc gỡ chặn duy nhất cần Liêm quyết, nêu rõ lựa chọn và hệ quả.

Không gọi mô phỏng là điểm thật, không gọi PASS giấy là PASS thật, không tự duyệt. Nếu thiếu dữ liệu, ghi BLOCKED và điều kiện mở lại. Ưu tiên đúng vật lí, khung/vận hành ổn định, dòng bóng/điều khiển tốt, cuối cùng mới ít vật liệu. Bắt đầu ngay bằng việc đọc gói bàn giao và báo lại bạn đã nắm baseline P17-D, sau đó thực hiện A–F.
