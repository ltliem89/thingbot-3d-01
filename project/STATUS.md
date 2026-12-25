# STATUS — R4-partial-15-insert-offset-candidate

> **MỘT BẢN HIỆN HÀNH ỨNG VIÊN: R4-partial-15-insert-offset-candidate** — 307 chi tiết, 164 STL in + 27 STL MAKE tham chiếu + 4 STL thanh dài SELF_MAKE_LONG + 26 coupon STL + 81 STL insert tham chiếu + 33 DXF, STEP toàn xe 307 solid ×2, mass ước 2364.73 g **coupon-gated chưa cân** (chưa offset 2414,73 g FAIL 2400), CG -4.24/138.83/-24.40 mm, caster ước 29.04%/29.17%, layout print-only 160 vị trí/10 mặt 256 mm filament ước 970.5 g/29.18 giờ chưa slicer, M3 48:20 giấy 0,226 m/s, M4 climb-v3.1 24:72 dual-spool, TRAVERSE/Nước khóa cứng leo Đất, spec 427 dòng {'PARTIAL/DRAFT': 1, 'PASS-SO': 158, 'BLOCKED': 267, 'FAIL': 1}. Insert đã có bản vẽ nhưng lỗ mating provisional; 5 FAIL gốc offset chỉ đóng khi coupon đạt; C03 BLOCKED-cấu thành. Nhãn PARTIAL/DRAFT — SIM_UNCALIBRATED; chưa READY_TO_PRINT/COMPETE/hợp lệ thi; coupon/cân/fixture/bench/Luật V4/đo kit-sân BLOCKED. Release partial-10/12/13/14 không bị ghi đè; bản này chưa Drive.

> **Gói cuối sprint 5 giờ 25/12/2026:** báo cáo chi tiết ở `QA/BAO-CAO-CHI-TIET-CUOI-SPRINT-5H-25-12-2026.md`, hướng dẫn lắp ráp ở `PRINT/HUONG-DAN-LAP-RAP-PARTIAL15.md`. Số partial-15 ở banner trên không đổi.

---




## LỊCH SỬ — STATUS partial-11 (ĐÃ BỊ THAY THẾ bởi partial-15 ở banner đầu file; số liệu dưới đây là số cũ, KHÔNG dùng cho bản hiện hành)
Revision R4-partial-11-staging-sprint5h-25-12-2026, sprint 5 giờ 25/12/2026 (hạn 16:05). PARTIAL/DRAFT — SIM_UNCALIBRATED.
Chassis: 2 bánh vàng Ø65 TT1:120 trực tiếp x±128 z−70 + 2 caster cầu Ø25 cao34 x±115 z+87, wheelbase157, track256, vi sai không strafe.
Bao gập 290×454×290,8 mm, bao mở 290×714×426,0 mm (X ngang/Y cao/Z sâu; BTC cách đo BLOCKED).
CG/mass ước: 2375,15 g (dư 24,85 g tới 2400, chưa cân; +8 bóng giả định 2396,75 g), CG −5,10/138,42/−24,60, caster 28,92% khay0 / 29,05% khay8 (ước, cân 4 điểm BLOCKED).
M3: GT2 48:20 đai190 tâm60,34 slot58,9–61,9, băng giấy 0,226 m/s tại 5V; mô-men TT yêu cầu +33,3%; bench tải/pin thấp/dòng/nhiệt/kẹt BLOCKED. Dự phòng 47:20 đai186 tâm58,87.
Caster shift: mạch ThingBot +6 mm, receiver +15 mm, công tắc (-88.5,50,48); pin giữ nguyên. Dây/đầu nối/anten BLOCKED đo kit.
288 chi tiết, 165 STL in trong PRINT/STL + 5 STL tham chiếu thanh dài SELF_MAKE_LONG, STEP 288 solid ×2, sweep tĩnh gập508/mở486 + động 200 pose/6 demo 0 giao thoa thật >0,5 mm (mô hình), Node tests chạy lại trên staging (xem QA/INDEPENDENT_VERIFICATION.md).
Bảng thông số 381 dòng: PASS-SO 190, BLOCKED 190, PARTIAL/DRAFT 1, FAIL 0 (2 FAIL M3 cũ -> BLOCKED bench).
In 256 mm (đợt 4): lệnh in print-only 103 chi tiết/9 mặt (ước 722.1 g/20.17 giờ), 40 tier B composite chỉ layout envelope 143 chưa phát hành, 10 coupon STL đã sửa mesh sạch CHUA_IN (CP-CAS BLOCKED đo đế caster), 5 thanh >256 ở PRINT/SELF_MAKE_LONG tự chế/tách nối. 67/67 STL in hộp đặc nghiêm ngặt đã có STL chế tạo thật; FAIL còn lại: 34 hộp đặc composite tầng B + 21 tự chế/envelope, 36 PRINT không-hộp chưa chắc lỗ mating; chưa slicer/profile/coupon in thật.
Điều khiển PS2 v2: sơ đồ 1 trang, logic 15/15 + SIM 52/52 = 67/67 số; TRAVERSE/Nước khóa cứng (chưa truyền động dọc xà), leo Đất là kế hoạch chính; FAIL vươn cột/nhả chốt/chốt móc trong trận.
Blocker: Luật V4/phiếu 24 mục, rail/dòng ThingBot, sân/xà/rãnh/lỗ cờ, đo kit, bench M3/S3/tời/khóa/điện, coupon/in/lắp nguyên mẫu, ARENA va chạm FAIL-SIM.
Nhãn PARTIAL/DRAFT — SIM_UNCALIBRATED — không DIGITAL_RELEASE, không READY_TO_PRINT, không READY_TO_COMPETE. Staging trên máy Mỹ, chưa Drive, một ZIP staging hiện hành; release partial-10 giữ nguyên.

Chốt định nghĩa cân (đợt 4): 2.400 g có tính bóng hay không BLOCKED BTC-15; ghi riêng không bóng 2.375,15 g (dư 24,85) và tray8 giả định 8×2,7 g tâm khay z−2 = 2.396,75 g (dư 3,25 nếu tính bóng); caster tray8 29,05% chỉ với giả định đó; cân 4 điểm tray0/tray8 + cân bóng thật là cổng đóng.


## QA độc lập climb-v2 — FAIL cứng, chưa hoàn chỉnh
Đọc `QA/QA-DOC-LAP-CLIMB-V2.md`. FAIL: (1) hành trình PIN cần rút ≥23 mm, S5 chỉ kéo 6,54 mm @−25°/13,09 mm @−50°; (2) pitch radius cáp chưa chốt, lệch đồng bộ −23,6 mm/duỗi nếu r là đáy rãnh, fleet angle 4,57°; (3) sweep 0 REVIEW giả tạo; (4) mass 2.372,25 g chỉ khi đạt 48,9 g mục tiêu giảm, không đạt 2.421,15 g vượt 2.400; (5) cửa sổ cờ→móc 18 s chưa chốt thời điểm duỗi; (6) control đã đồng bộ ghi FAIL này, C07 provisional đã sửa True. Giữ PARTIAL/DRAFT — SIM_UNCALIBRATED, không gọi climb hoàn chỉnh/READY. Chưa có climb-v3 sửa trong gói này.
