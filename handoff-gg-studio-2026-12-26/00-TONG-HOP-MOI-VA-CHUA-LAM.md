# ThingBot HG-1 — Tổng hợp mới / chưa làm để GG Studio làm tiếp

**Thời điểm chốt:** 08:23 +07, 26/12/2026  
**Repo:** `https://github.com/ltliem89/thingbot-3d-01`  
**Thư mục bàn giao:** `handoff-gg-studio-2026-12-26/`  
**Baseline duy nhất:** P17-D  
**Nhãn bắt buộc:** **PARTIAL/DRAFT — SIM_UNCALIBRATED**  
**Kết luận thật:** chưa qua G1, chưa hợp lệ thi, chưa có nguyên mẫu chạy thật. Nước FAIL nên khóa leo Đất.

> Liêm đã duyệt in coupon và mua kit sáng 26/12/2026. Liêm cũng yêu cầu lúc 08:23 đưa bản tổng hợp này lên GitHub để nhờ GG Studio làm tiếp. Việc đưa lên GitHub là bàn giao làm việc, **không có nghĩa bản thiết kế đã ổn định, đã freeze, được in toàn robot hoặc hợp lệ thi**.

## 1. Cấu hình và baseline hiện hành

- 2 bánh vàng Ø65 lái vi sai + 2 caster xoay mini Đồ Sáng Tạo phía trước, cao 35 mm, đế 37×32 mm.
- 4 động cơ TT vàng 1:120: 2 lái, M3 băng bóng, M4 tời.
- 5 servo: S1 MG996R máng/xả, S2 SG90 kẹp cờ, S3 SG90 cổng xả, S4 MG996R tay cờ, S5 MG996R leo/móc.
- 1 ThingBot, 1 tay cầm PS2, đúng 2 pin 18650 nối tiếp, công tắc nguồn.
- Không MG90S, UBEC, driver ngoài, tụ/mạch phụ, tăng-hạ áp khi BTC chưa xác nhận.
- Datum: X rộng, Y cao, Z sâu.
- P17-D: 362 chi tiết; bao gập 290×454×289 mm; bao mở ngân sách 290×466×498 mm; khối lượng ước 2.370,82 g; CG [0,19; 145,33; −27,94] mm.
- Caster tĩnh mô phỏng P17-D: 28,04%/28,20%. Đây là số SIM, chưa cân/tải thật; biên trên ngưỡng dưới 28% chỉ 0,04/0,20 điểm phần trăm.
- Keepout caster Ø56: 0 vi phạm trên mô hình; giao bao điện–đường bóng: 0 cặp; kiểm độc lập mô hình hộp: 10/10.
- Số partial-16, partial-10 và partial-8 đã hết hiệu lực, không trích làm số hiện hành.

## 2. Cái mới đã làm được

### 2.1. Gói sprint tích hợp

Trong `02-sprint-tich-hop/`:

- Chỉ mục 13 hạng mục, checklist nghiệm thu 11:17, tồn đọng vật lí/BTC, quy trình lắp ráp/kiểm định.
- W04 M3 đã chốt trên giấy:
  - TT → puly GT2 48T→20T, đai 190 mm, tâm trục 60,34 mm.
  - Băng cánh 36T:36T, đai 512 mm, tâm 220,0 mm; cấm đai 516 mm.
  - Jack con lăn ứng viên 20:20 đai 200 mm thay bánh răng module 0,6.
  - Vận tốc giấy khoảng 0,220–0,239 m/s tùy rpm tải; ngưỡng bench 30 lượt: mọi lượt ≥0,20 m/s, trung vị ≥0,22 m/s.
- W05 đường bóng đã chọn trên giấy:
  - Khay 2×4 FIFO là phương án chính, footprint 172×92 mm.
  - Ray S là dự phòng.
  - S1 GT2 25→20 đai 106 mm, dự phòng 20→16 đai 96 mm.
  - S3 hai ngón, khe 45 mm, lò xo hồi đóng khi mất điện.
  - Ngưỡng thu/xả đã khóa, nhưng chưa thử bóng thật.
- W09 BOM/part-map đủ 45 dòng, số lượng lắp, dự phòng ngoài xe và quyết định MUA NGAY / CHỜ ĐO / KHÔNG MUA từng món.

### 2.2. Gói mua kit

Trong `03-mua-kit/`:

- Danh sách 45 món gom theo shop, thứ tự đặt, giá đã kiểm/crawl, tồn chưa rõ và tổng tiền.
- Tiểu tổng các món có đơn giá ghi được: 2.346.000 đ, chưa ship và chưa gồm TT/bánh/puly/vật liệu/món nhỏ.
- Ước toàn giỏ cũ: 2,5–3,2 triệu đ, chưa ship; đây là ước, không phải báo giá.
- ThingBot 959.000 đ; caster 9.000 đ/cái; MG996R 180° 89.000 đ/cái; SG90 40.000 đ/cái; pin Lishen 18650 46.000 đ/cái. Tồn phải xác minh lại lúc đặt.
- Chưa checkout vì thiếu địa chỉ giao, số điện thoại, phương thức thanh toán và xác nhận tồn.

### 2.3. Gói coupon in thật

Trong `04-coupon/`:

- GitHub chứa README/manifest/phiếu đo/kiểm định và 9 STEP coupon nén `COUPON-STEP.tgz.b64`; dùng `restore-base64.py` ở thư mục gốc bàn giao để khôi phục. ZIP coupon đầy đủ 4.415.130 byte, SHA256 `6b3d7b037a363c75a137d1313abfa9118fe9cbb31abd243f33f4b275efb966ea`, nằm trên Drive sprint vì bản base64 toàn ZIP vượt giới hạn request GitHub.
- 14 file, in thật 22 thân trên 3 mặt 256×256 mm; nhựa ước 81–127 g, chuẩn bị ít nhất 150 g.
- Kiểm độc lập: STL watertight, bbox trong khổ 256 mm, layout không chồng/tràn.
- Đã phát hiện E02 voxel có 5 khối rời và boss lơ lửng. Đã dựng lại E02 CAD dính liền; **không in E02 voxel**.
- Thứ tự in: mặt 1 fit caster trước; sai pitch thì STOP, không in mặt 2–3. Sau đó mặt 2 khay/công tắc/cầu, mặt 3 máng dây.
- Đã có profile PLA/PETG, support, phiếu đo/cân/fit và raw CSV trong ZIP.

### 2.4. Firmware W08

Trong `05-w08-firmware/`:

- Logic PS2, mapping M1–M4/S1–S5, deadband 0,08, hysteresis 0,02, ramp, creep 0,15.
- Failsafe: neutral ≥300 ms + Start mới ARM; mất gói >150 ms thì STOP latch; không tự chạy lại.
- Nước FAIL/UNKNOWN/STALE khóa Đất.
- Test logic 34/34 PASS. Đây chưa phải firmware đã nạp board hoặc bench thật.

### 2.5. Sản phẩm đội đã nộp

Trong `06-san-pham-doi/` và file BTC:

- Con 3: gói câu hỏi BTC 7 nhóm + checklist inspection + phương án bảo thủ; vẫn CHUA_GUI.
- Con 5: gói cơ khí sprint TEST ONLY gồm BOM 88 dòng, thứ tự lắp/khớp/vít/vòng bi, điểm đo caster/trail/pitch, rủi ro P0 và manifest; vẫn FAIL+BLOCKED, chưa print-ready/freeze.
- Con 7: W08 logic 34/34.
- Con 8: khung gói coupon, còn BLOCKED manifest/revision/số lượng/gương/shim/profile/skill.
- Con 9: checklist nghiệm thu, kết luận CHƯA ĐẠT, giữ chặn G1/release.
- Gói tích hợp, coupon và mua kit nội bộ đã thay phần giấy còn thiếu để đường chính không chờ các con im lặng.

### 2.6. Drive đã có trước GitHub

- Snapshot P17-D: Drive `28.FANROC-26-27 → ThingBot HG-1 - Drive trước, GitHub sau → 2026-12-26_0550_P17-D_hien-hanh_PARTIAL-DRAFT`; ZIP 239 file, 11.239.583 byte, SHA256 `b207dcb1d8b8aec28d6d0e059e5e5240a169dbce0db955c1d1f44ab654150c0c`, đã tải ngược kiểm khớp.
- Sprint: Drive thư mục `2026-12-26_sprint5h_nghiem-thu-1117`, ID `1ahOt2EXwjGMYGyf1hkjCjXI76ADt2EkN`.
- Thư mục cha Drive ID `1Xw0yj-qjsEbzwdtiEa2ag2v8RzK4ZNlr`.

## 3. Cái chưa làm được / chưa có bằng chứng

### 3.1. Vật lí và nguyên mẫu

- Chưa in coupon thật; chưa đo fit caster, trail, pitch lỗ, mass, võng E01–E05, luồn dây E06.
- Chưa có máy in/thuê in, nhựa, caster/ThingBot/công tắc/bó dây thật trong tay để đo.
- Chưa mua/nhận kit; chưa đo trục TT, cổng ThingBot, pinout PS2, rail servo, dòng M1–M4, sụt áp/reset/nhiệt, mốc pin thấp.
- Chưa bench M3, thu/xả bóng, S1/S3, tời, cờ, leo Đất.
- Chưa cân 4 điểm khay 0/8 bóng; chưa có mass/CG/caster thật.
- Chưa quét mở thật, uốn máng thật, bóng qua khe H04 12 mm, giữ trục ROL2, đầu nối/tháo lắp.
- Chưa in cụm, lắp nguyên mẫu, fixture leo, thi thử 10/20 trận.
- Nước/traverse FAIL; chỉ khóa leo Đất, không được mở Đất khi chưa chứng minh traverse.

### 3.2. Luật và BTC

- Câu hỏi BTC 7 nhóm vẫn **CHUA_GUI**, trống người nhận/kênh/người gửi.
- Chưa rõ tiết diện xà, sâu/hình rãnh, hộp phân phối, rail servo/pin thấp, điện phụ, servo/TT/dự phòng, bao tính vật/cờ, inspection.
- Chưa có Luật V4 gốc/phiếu 24 mục đầy đủ trong gói bàn giao này để kết luận hợp lệ.
- Không tự suy hợp lệ từ mô hình, coupon, checklist nội bộ hoặc số SIM.

### 3.3. Đội 10 muse còn thiếu

- Con 1 TK.Pro.08: chưa nộp W05 riêng/mốc giao; phần W05 giấy đã có trong gói tích hợp.
- Con 2 TK.Pro.09: im từ 16:44 25/12, chưa W04 riêng; phần W04 giấy đã có trong gói tích hợp.
- Con 4 TK.Pro.11: im từ 11:50 24/12, chưa teach-back tổng quan 6 ý, chưa giao chuyên môn.
- Con 6 TK.Pro.13: chưa bắt đầu bench W03, chưa chọn A/B/C, chưa mốc; phần W03 giấy đã có trước đó nhưng bench thật BLOCKED.
- Con 10 TK.Pro.17: im từ 16:44 25/12, chưa W09 riêng; phần mua kit/BOM đã có trong gói tích hợp và gói mua kit.
- Chưa con nào xác nhận đầy đủ NHIEMVU=47 cài skill + ghi max công suất.

### 3.4. GitHub/repo cũ

- Trước bàn giao này, `main` ở commit `d0a771ed0441b25b35b30e3816cd2a0077802934`, chủ yếu là partial-16/Codex.
- Model 3D ở gốc repo vẫn là partial-16, không phải P17-D 362 chi tiết.
- STL toàn robot P17-D chưa sinh/kiểm toàn bộ; coupon không phải STL toàn robot.
- Vercel chưa liên kết/deploy bản mới vì quyền team/scope chưa xong.

## 4. Việc GG Studio cần làm tiếp, theo thứ tự

1. Đọc file này trước, rồi `01-LENH-GG-STUDIO.md`, `02-sprint-tich-hop/01-CHI-MUC-GOI-HOAN-THANH.md`, checklist và tồn đọng. Không đọc partial cũ làm baseline.
2. Rà độc lập P0/P1/P2: bao hình, đường bóng, đường điện, truyền động, khóa leo, caster, mass/CG, coupon, BOM. Mỗi lỗi phải có bằng chứng, số, file/dòng hoặc phép tính; không audit lặp chung chung.
3. Khép provenance caster P17-D: định nghĩa từng caster/cặp, mẫu số, trạng thái gập/mở, tray bóng/tay/cờ/pin/dây, công thức/cell/revision/input, uncertainty. Không trộn 27,7% partial-8, 28,27/28,40% partial-10 với 28,04/28,20% P17-D SIM.
4. Kiểm phần coupon trên GitHub sau khôi phục STEP: hash/manifest, 14 file/22 thân/3 mặt theo README/layout, E02 CAD thay E02 voxel, profile/phiếu đo. ZIP STL đầy đủ ở Drive sprint, SHA256 ghi ở mục 2.3; nếu không truy cập được Drive thì ghi rõ phần STL chưa kiểm trực tiếp. Chỉ ra lỗi in/fit/support nếu có.
5. Kiểm W04/W05/W09 bằng tính toán độc lập; khóa SKU còn thiếu nhưng ghi BLOCKED nếu cần đo thật, không bịa thông số.
6. Hoàn thiện W03/W08 phần giấy: board/chân/PWM/sensor còn thiếu, thứ tự bench an toàn, raw log, tiêu chí STOP; không tuyên bố bench PASS.
7. Chuẩn bị gói sản xuất số tiếp theo: danh sách chi tiết in/mua/tự chế, thứ tự lắp, điểm đo, rủi ro P0 và điều kiện qua G1. Không freeze/in toàn robot khi coupon/bench/cân/BTC chưa xong.
8. Trả kết quả theo đúng mẫu trong lệnh: cái mới kiểm được, lỗi P0/P1/P2, cái chưa làm được, file đã sửa/tạo, hash/manifest, một việc gỡ chặn cần Liêm.

## 5. Điều kiện qua cổng tiếp theo

Chỉ qua G1 khi bao/giao thoa/mass/CG/caster cùng một revision, QA độc lập đạt, cộng coupon/bench/cân thật. Sau đó mới in cụm/lắp nguyên mẫu, fixture leo Đất, thi thử 10 rồi 20 trận. GitHub bàn giao không thay các bằng chứng này.
