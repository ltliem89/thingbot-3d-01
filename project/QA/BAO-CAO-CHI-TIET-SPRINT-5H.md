# Báo cáo chi tiết sprint 5 giờ ThingBot HG-1 — 11:05–16:05, 25/12/2026

**Bản hiện hành ứng viên:** `staging-partial11/HG1_R4_RELEASE` (R4-partial-11-staging-sprint5h-25-12-2026), trên máy Mỹ, **chưa Drive**, một ZIP hiện hành, toàn xe mẫu số. Release partial-10 chính thức **không bị ghi đè** (chờ Mỹ/Liêm chốt mới thay).
**Nhãn:** PARTIAL/DRAFT — SIM_UNCALIBRATED. **Không** READY_TO_PRINT, **không** READY_TO_COMPETE, **không** khẳng định hợp lệ thi/điểm thật.

## 1. Đối chiếu từng ý lệnh Liêm 11:05

| Ý lệnh | Kết quả | Bằng chứng / giới hạn |
|---|---|---|
| Hôm nay hoàn thành bản in 3D | **ĐẠT mức ứng viên số, CHƯA ĐẠT bản in hoàn chỉnh** | 288 chi tiết/170 STL/170 STEP chi tiết/STEP 288 solid×2; lệnh in print-only 103 chi tiết/9 mặt 0 overlap (40 tier B chỉ layout envelope 143 chưa phát hành); 67/67 STL in hộp đặc nghiêm ngặt đã thay STL chế tạo thật; 10 coupon STL/2 mặt đã sửa mesh sạch degenerate/boundary/non-manifold=0 (đợt 4). Còn 34 hộp đặc composite tầng B + 21 tự chế/envelope, lỗ mating PROVISIONAL, chưa slicer/coupon in thật → chưa READY_TO_PRINT |
| Đúng tương tác với thực tế | **BLOCKED** | Sweep tĩnh gập 508/mở 486 + động 200 pose/6 demo 0 giao thoa thật >0,5 mm trên mô hình; chưa đo kit/sân/xà/rãnh, chưa nguyên mẫu/bench nên tương tác thật chưa chứng minh |
| Đúng luật chơi | **PASS-SO trần thiết bị, BLOCKED hợp lệ** | 1 ThingBot/1 PS2/2×18650/4 TT/5 servo (3 MG996R+2 SG90), không MG90S/UBEC/driver/tụ ngoài BOM; bao gập 290×454×290,8 mở 290×714×426,0. Chưa Luật V4/phiếu 24 mục/BTC xác nhận bao hình, tỉ số truyền ngoài, servo, rail |
| Công suất thu/thả bóng cao nhất, chiến thuật tốt | **Cải tiến giấy, BLOCKED bench** | M3 36:20→48:20 đai 190 tâm 60,34 slot 58,9–61,9; băng giấy 0,169→0,226 m/s, nhịp cánh 2,65→3,53/s, con lăn 0,335→0,447 m/s; giá mô-men TT yêu cầu +33,3%. Cổng bench: tải 8 bóng/pin thấp trung vị ≥0,22, tối thiểu ≥0,20, P10 ≥0,19, thu 8 trung vị ≤13/P90 ≤18, kẹt lặp = FAIL; dự phòng 47:20 đai 186. Chiến thuật 2 vòng + cờ + leo Đất; TRAVERSE/Nước khóa cứng |
| Ưu thế thu bóng/tốc độ/di chuyển/trọng lượng | **PASS-SO ước, BLOCKED thật** | Khối lượng ước 2.375,15 g (dư 24,85 g tới 2.400; +8 bóng giả định 2.396,75 g); CG −5,10/138,42/−24,60; caster ước 28,92/29,05% sau dịch mạch +6/receiver +15/công tắc hông trái, không khối lượng chết; rộng 290 mm. Chưa cân 4 điểm/lái thật/va chạm thật (ARENA 83,5/trận FAIL-SIM lịch sử) |
| Tính năng hoạt động tốt, dễ điều khiển | **PASS-SO logic, FAIL/BLOCKED cơ cấu** | Sơ đồ PS2 1 trang chốt nút cuối, macro ○ đúng 1 bóng khóa lái/R1/R2/S1/cờ, creep L3/phanh R3, một servo tại một thời điểm, mất PS2 neutral/recovery neutral+Start; test logic 15/15 + SIM 52/52 = 67/67 số. FAIL: vươn cột trong trận/nhả chốt cột/chốt móc/TRAVERSE chưa có chấp hành; bench điện/PS2 BLOCKED |
| Kế hoạch tổng thể, huy động hết lực lượng, mỗi con nhiều agent hợp tác liên tục | **ĐÃ THỰC HIỆN** | Kế hoạch sprint 11:05–16:05; 6 agent nội bộ đợt 1 + 4 agent đợt 2 + tích hợp đợt 3; NHIEMVU=31 giao 10 muse TK.Pro.08–17 (con 1,2,3,5,7,8,9,10 nộp; con 4 im lặng/chưa tổng quan; con 6 nhận nhưng chưa bench điện — agent nội bộ bù điện/điều khiển) |
| Hạn 5 tiếng xong tất cả + báo cáo chi tiết | **Báo cáo/gói ứng viên xong trong sprint; "tất cả" thật chưa xong** | Gói staging + ZIP + render 6 mặt + báo cáo này; phần thật (Luật/đo/coupon/bench/nguyên mẫu) không thể đóng bằng mô hình số, ghi rõ FAIL/BLOCKED thay vì tuyên bố hoàn thành |

## 2. Số trước/sau (partial-10 → partial-11 staging)

Chi tiết máy đọc: `QA/PARTIAL11_BEFORE_AFTER.csv` trong gói.

- M3: 36:20 (0,169 m/s FAIL) → 48:20 đai 190 tâm 60,34 (0,226 m/s giấy, BLOCKED bench); dự phòng 47:20 đai 186 tâm 58,87 (0,221 m/s giấy).
- Caster ước khay 0/8: 28,27/28,40% → 28,92/29,05%.
- Khối lượng ước: 2.373,65 → 2.375,15 g; CG z −25,62 → −24,60 mm.
- Bao gập: 290×454×290,5 → 290×454×290,8; bao mở 290×714×425,6 → 290×714×426,0.
- Spec 381 dòng: PASS-SO 190/FAIL 2/BLOCKED 188 → PASS-SO 190/FAIL 0/BLOCKED 190 (2 FAIL M3 chuyển BLOCKED bench, không phải PASS thật).
- In 256: chưa layout → lệnh in print-only 103 chi tiết/9 mặt, 0 overlap, ước 722.1 g filament (+12%, chưa in hỏng) / 20.17 giờ một máy; layout envelope 143 (kể cả 40 tier B, ước cũ 856,7 g/24,19 giờ) không phải lệnh in; 10 coupon STL/2 mặt mesh sạch; 5 thanh >256 ở PRINT/SELF_MAKE_LONG tự chế/tách nối (C01L/R, C02L/R 380 mm, F01 300 mm); PRINT/STL còn 165 STL in.
- Phân loại 288: PRINT 103 / MAKE 102 (62 tự chế + 40 composite chưa tách) / BUY-KIT 53 / ENVELOPE 30.
- Điều khiển: SIM 52/52 → logic PS2 v2 15/15 + SIM 52/52 = 67/67 số.
- Render: 12 ảnh 6 mặt gập/mở + 2 contact sheet partial-11.

## 3. Phê duyệt / tồn đọng

- Mỹ phê duyệt **số** theo ủy quyền Liêm 09:08: M3 48:20/đai 190/tâm 60,34/slot 58,9–61,9, caster shift, dự phòng 47:20, TRAVERSE khóa cứng/leo Đất, coupon-first. Sổ phê duyệt R3 trong gói (`PHE-DUYET-TOI-UU-VA-TON-DONG.md`) ghi thông số/nguồn số.
- Phê duyệt số **không** đồng nghĩa hợp lệ thi/sẵn sàng in/thi.
- Tồn đọng chính: Luật V4/phiếu 24/BTC; đo kit/sân/xà/rãnh/lỗ cờ; rail/dòng/sụt áp/reset ThingBot; bench M3 48:20 tải/dòng/nhiệt/kẹt; cân caster 4 điểm; coupon in thật + slicer profile; tách 40 composite; S3 đúng một bóng/tời 2:1/khóa leo/cờ bench; vươn cột/chốt móc cơ cấu; nguyên mẫu + trận tập.

## 4. Kiểm chứng độc lập

- Cổng strict gói đợt 4: xem `integration-check.md` (spec BLOCKED + nhãn rà ngữ cảnh; 5 thanh dài đã khỏi PRINT/STL).
- Manifest hash/bytes khớp toàn bộ file liệt kê; ZIP testzip sạch, khớp cây staging.
- Node SIM 52/52 + control logic 15/15 chạy lại trên staging đợt 3.
- QA độc lập partial-11: số cơ khí/caster/khối lượng đạt giấy; gói in FAIL nguyên trạng trước đợt 2, đợt 2 xử lý 67 STL in hộp đặc + coupon; phần còn lại như mục 1/3.

## 5. Một việc gỡ chặn ưu tiên nhất

**Đo kit thật + bench cụm M3 48:20 (TT/puly/đai thật, ≥30 lượt thu, đo tốc độ tải 8 bóng/pin thấp, dòng, sụt áp, nhiệt, kẹt) song song cân caster 4 điểm và in coupon giao diện theo thứ tự CP-BOSS/CP-SEAT → CP-TT/CP-GUI/CP-PUL → CP-M3A/CP-S3/CP-THIN → CP-CHA/CP-JAW.** Kẹt/dòng cao thì chuyển 47:20; coupon giao diện nào đạt mới mở in chi tiết thật/tách composite tương ứng. Song song Liêm/Mỹ gửi BTC gói Luật V4/bao hình/truyền động/điện (hiện CHUA_GUI).


## 6. Đợt 4 sửa lỗi QA cuối (25/12/2026, trước 16:05)

- **Coupon PASS-SO mesh:** 10/10 sửa bằng weld + loại degenerate + union khối chạm nhau (manifold3d); CP-THIN dựng lại primitive. Audit lại từ file: degenerate/boundary/non-manifold = **0/0/0** cả 10; component còn lại là mẫu thử tách nhau (CP-JAW 4, CP-PUL/CP-M3A 3, CP-S3/CP-THIN 2), không phải lỗi. CP-CAS vẫn BLOCKED đo đế caster. Chi tiết: `fix-v4/coupon_repair_audit.csv`.
- **Lệnh in tách:** print-only **103 chi tiết/9 mặt**, 0 overlap/0 ngoài bàn, ước 722.1 g/20.17 giờ; 40 tier B composite chỉ ở layout envelope 143 chưa phát hành, tách vật liệu xong mới vào lệnh in.
- **Thanh dài:** 5 STL >256 (C01L/R, C02L/R, F01) đưa khỏi `PRINT/STL` sang `PRINT/SELF_MAKE_LONG/`; bộ in còn **165 STL**.
- **Điều khiển đồng bộ:** bỏ Pause thi đấu trong mapping/state machine/firmware/test plan; M3 hiện hành 48:20/0,226 m/s giấy; số 36:20/0,169/Pause còn lại đều ghi lịch sử partial-10. Test SIM 52/52 + control logic 15/15 chạy lại đợt 4.
- **Chốt định nghĩa cân:** 2.400 g có tính bóng hay không BLOCKED BTC-15; ghi riêng không bóng 2.375,15 g (dư 24,85) và tray8 giả định 8×2,7 g tâm khay z−2 = 2.396,75 g (dư 3,25 nếu tính bóng); caster tray8 29,05% chỉ với giả định đó.
- **Đóng băng một bản:** staging 460 file, ZIP 460 entry, testzip=None, SHA-256 `b2d6654f2cfb7cf8d28170ffd8e38b0db776049be46697da40998f2f0cb21653`. Sau mốc này không sửa staging mà không xuất lại manifest/ZIP/hash.
- Vẫn **FAIL/BLOCKED**: bản in hoàn chỉnh (40 composite chưa tách, lỗ mating PROVISIONAL, chưa slicer/coupon in thật), tương tác thật/luật/công suất thật (Luật V4, đo kit/sân, bench M3/caster/điện, nguyên mẫu), cơ cấu vươn cột/chốt móc/TRAVERSE.


## Đợt 5 — merge climb-v2 thành R4-partial-12-climb-v2-candidate (25/12/2026)
- Một bản hiện hành ứng viên: `merge-climb/staging-partial12-climb-v2/HG1_R4_RELEASE` + ZIP; chưa Drive; release partial-10 không ghi đè. Nhãn PARTIAL/DRAFT — SIM_UNCALIBRATED.
- Mỹ phê duyệt số: M4 24:72 dual-spool quấn ngược (dự phòng 20:80), S5 cam+Bowden nhả PINL/PINR, latch C07/C07R thụ động+chỉ thị, TRAVERSE/Nước khóa cứng leo Đất.
- Số: 300 chi tiết, mass ước 2372.25 g có điều kiện mục tiêu giảm F01/SHELL1/A08 (không đạt 2.392,15 g; +8 bóng giả định 2393.85 g), CG -4.62/138.29/-25.18 mm, caster ước 28.55%/28.68%, spec 398 dòng {'PARTIAL/DRAFT': 1, 'PASS-SO': 173, 'BLOCKED': 224}, STEP 300 solid ×2, render 6 mặt partial12.
- PASS-SO: kiến trúc leo trên giấy trong 4TT/5servo, đồng bộ cáp, trình tự điều khiển, đóng gói nhất quán. FAIL: TRAVERSE/Nước, gói in/lắp climb-v2 chưa STL/STEP riêng cho 12 chi tiết mới. BLOCKED: fixture CL-01..CL-08, đo xà/kit/sân, bench M3/M4/S5/Bowden/latch/caster/điện, Luật V4/BTC, nguyên mẫu.
- Một việc gỡ chặn: fixture tích hợp cột–tời–móc Đất + cân 4 điểm + bench M3 48:20; song song hỏi BTC bao xuất phát/mở + kích thước xà.


## QA độc lập climb-v2 — FAIL cứng, chưa hoàn chỉnh
Đọc `QA/QA-DOC-LAP-CLIMB-V2.md`. FAIL: (1) hành trình PIN cần rút ≥23 mm, S5 chỉ kéo 6,54 mm @−25°/13,09 mm @−50°; (2) pitch radius cáp chưa chốt, lệch đồng bộ −23,6 mm/duỗi nếu r là đáy rãnh, fleet angle 4,57°; (3) sweep 0 REVIEW giả tạo; (4) mass 2.372,25 g chỉ khi đạt 48,9 g mục tiêu giảm, không đạt 2.421,15 g vượt 2.400; (5) cửa sổ cờ→móc 18 s chưa chốt thời điểm duỗi; (6) control đã đồng bộ ghi FAIL này, C07 provisional đã sửa True. Giữ PARTIAL/DRAFT — SIM_UNCALIBRATED, không gọi climb hoàn chỉnh/READY. Chưa có climb-v3 sửa trong gói này.


## Đợt 6 — merge climb-v3 thành R4-partial-13-climb-v3-candidate (25/12/2026)
- Một bản hiện hành ứng viên: `merge-climb-v3/staging-partial13-climb-v3/HG1_R4_RELEASE` + ZIP; chưa Drive; release partial-10/12 không ghi đè. Nhãn PARTIAL/DRAFT — SIM_UNCALIBRATED.
- Đối chiếu lệnh Liêm 11:05: bản in 3D ứng viên + coupon/layout 256 + điều khiển PS2 + chiến thuật Đất đã gộp một bản; tương tác thật/đúng luật/công suất thật chưa đạt vì bench/Luật V4/đo kit-sân/fixture còn BLOCKED, mass chưa offset FAIL.
- Mỹ phê duyệt số climb-v3 (sổ R5): chốt PIN ngắn Ø6 rút 6,0 mm, tang S5 pitch r20, LIFT_RELEASE −35° kéo thô 12,22 ròng 10,72 mm sau hao Bowden 1,5 (QA biên cũ −25° chỉ dư 0,23 mm), pitch cáp r15/r7,5 fleet 0°, ống cột 360/340 overlap 60, duỗi sớm trước cờ/cứu hộ 139 s, TRAVERSE/Nước khóa leo Đất.
- Số: 307 chi tiết, mass 2414.73 g FAIL 2400 chưa offset, offset tầng1 −38,9 g → 2375.83 g (+8 bóng 2397.43 g) conditional coupon, CG -4.61/140.35/-25.82 mm, caster ước 28.14%/28.28%, spec 419 dòng {'PARTIAL/DRAFT': 1, 'PASS-SO': 168, 'BLOCKED': 247, 'FAIL': 3}, STEP 307 solid ×2, render 6 mặt partial13.
- PASS-SO: sửa 4 FAIL QA climb-v2 trên giấy/model, đóng gói nhất quán. FAIL: mass chưa offset, TRAVERSE/Nước, gói in/lắp climb-v3 chưa STL/STEP riêng chi tiết mới. BLOCKED: fixture/coupon offset, đo xà/kit/sân, bench M3/M4/S5/Bowden/latch/caster/điện, Luật V4/BTC, nguyên mẫu.
- Một việc gỡ chặn: fixture cột–tời–móc + coupon offset tầng 1 + cân 4 điểm + bench M3 48:20; song song hỏi BTC bao xuất phát/mở/di chuyển + kích thước xà.

- Climb-v3.1 thay v3: LIFT_RELEASE −35° tang r20, kéo thô 12,22/ròng 10,72 mm, biên chốt 3,72 mm, hao Bowden chịu được 5,22 mm, lực S5 tổng 46,1 N @4,8 V (phân bổ BLOCKED bench); note stale ≥8 mm đã xóa; lost-motion slot ≥5 mm + lò xo yoke TARGET; profile cam chuyển −40..−35° BLOCKED fixture. Control logic v3.1 chuỗi leo đầy đủ test 18/18; SIM 52/52 của v3.1 là baseline partial-10, SIM partial-13 thật 50/52 (2 FAIL mass/caster chưa offset). FAIL còn: mass chưa offset, TRAVERSE/Nước, chưa STL/STEP/coupon climb-v3.1. BLOCKED fixture/cam/Bowden/latch/cảm biến fb.


## Đợt 8 — merge mass-caster-v2 + composite/climb thành R4-partial-14-mass-caster-composite-climb-candidate (25/12/2026)
- Một bản hiện hành ứng viên: `merge-partial14/staging-partial14/HG1_R4_RELEASE` + ZIP; chưa Drive; release partial-10/12/13 không ghi đè. Nhãn PARTIAL/DRAFT — SIM_UNCALIBRATED.
- Đối chiếu lệnh Liêm 11:05: bản in 3D ứng viên + coupon/layout 256 + điều khiển PS2 + chiến thuật Đất gộp một bản; tương tác thật/đúng luật/công suất thật chưa đạt vì coupon/cân/fixture/bench/Luật V4/đo kit-sân còn BLOCKED, TRAVERSE/Nước FAIL.
- Mỹ phê duyệt số đợt 8 (sổ R6): offset −50,0 g từng chi tiết + dịch điện TB2 +3/RX +2/SW +12 mm (pin không dịch), split 62 dòng 49 thân in + 8 MAKE + 5 cáp, 7 coupon leo, layout 152/9.
- Số: 307 chi tiết, mass 2364.73 g **coupon-gated chưa cân** (+8 bóng 2386.33 g; chưa offset 2414,73 g FAIL), CG -4.24/138.83/-24.40 mm, caster ước 29.04%/29.17%, 174 STL in + 8 MAKE tham chiếu + 17 coupon, layout 152/9 filament ước 913.6 g/27.39 giờ chưa slicer, spec 423 dòng {'PARTIAL/DRAFT': 1, 'PASS-SO': 157, 'BLOCKED': 264, 'FAIL': 1}, STEP 307 solid ×2, render 6 mặt partial14.
- QA wave7 đã ghi rõ: layout mass stale SHELL1/A08/TB1/SUPM3L/R đã sửa và filament/giờ tính lại; offset/caster conditional chưa cân; insert chưa bản vẽ gia công; lỗ mating provisional; CP-LATCH-01 ma trận giả định không phải tiết diện xà thật; sweep chưa dynamic/toàn xe.
- PASS-SO: số offset/caster/sweep vi phân và mesh/layout/coupon khớp độc lập QA wave7, đóng gói nhất quán. FAIL: TRAVERSE/Nước; gói in hoàn chỉnh chưa đạt (insert/mating/slicer/coupon thật). BLOCKED: coupon offset + cân từng mục, cân 4 điểm, đo kit/xà, bản vẽ insert, fixture leo, bench M3/M4/S5/điện, Luật V4/BTC, nguyên mẫu.
- Một việc gỡ chặn: in coupon offset + coupon giao diện/leo theo gate, cân từng mục chỉ giữ mục đạt, song song cân 4 điểm + đo kit/xà; đạt mới chốt mass/caster/lỗ mating và phát hành in.


## Đợt 10 — merge insert-drawings + offset-stl thành R4-partial-15-insert-offset-candidate (25/12/2026)
- Một bản hiện hành ứng viên: `merge-partial15/staging-partial15/HG1_R4_RELEASE` + ZIP; chưa Drive; release partial-10/12/13/14 không ghi đè. Nhãn PARTIAL/DRAFT — SIM_UNCALIBRATED.
- Đối chiếu lệnh Liêm 11:05: bản in 3D ứng viên + insert/coupon/layout 256 + điều khiển PS2 + chiến thuật Đất gộp một bản; tương tác thật/đúng luật/công suất thật chưa đạt vì coupon/cân/fixture/bench/Luật V4/đo kit-sân còn BLOCKED, TRAVERSE/Nước FAIL.
- Mỹ phê duyệt số đợt 10 (sổ R7): insert 62/62 parent 101 dòng/136 cái 33 DXF 81 STL ref; offset STL 11 chi tiết + 9 coupon; QA wave9 sửa định nghĩa mass_est C05/WP2 đã gồm extra (cấm cộng trùng), C03 hạ BLOCKED-cấu thành, RATCH1 thép 26,7 g, ánh xạ PADCL1..8. **5 FAIL gốc chỉ đóng khi coupon đạt.**
- Số giữ nguyên partial-14: 307 chi tiết, mass 2364.73 g coupon-gated chưa cân (+8 bóng 2386.33 g; chưa offset 2414,73 g FAIL), CG -4.24/138.83/-24.40 mm, caster 29.04%/29.17%, 164 STL in + 27 MAKE ref + 26 coupon + 81 insert ref + 33 DXF, layout 160/10 filament ước 970.5 g/29.18 giờ, spec 427 dòng {'PARTIAL/DRAFT': 1, 'PASS-SO': 158, 'BLOCKED': 267, 'FAIL': 1}, STEP 307 solid ×2, render 6 mặt partial15.
- QA partial-14: 19 STL hộp đặc trong PRINT/STL — đợt 10 thay TB1/SUPTB3/4 + offset envelope và chuyển 14 SELF_MAKE còn lại sang MAKE_REFERENCE có lỗ/profile, PRINT/STL còn 0 hộp 12 tam giác.
- PASS-SO: insert/offset mesh/layout/đóng gói khớp QA wave9. FAIL: TRAVERSE/Nước; gói in/gia công hoàn chỉnh chưa đạt (mating provisional, slicer/coupon thật). BLOCKED: coupon offset/insert + cân từng mục, đo kit/xà, fixture leo, cân 4 điểm, bench M3/M4/S5/điện, Luật V4/BTC, nguyên mẫu.
- Một việc gỡ chặn: đo kit/xà + in CP-SHELL/CP-A08/CP-F01 và coupon giao diện theo gate, cân từng mục chỉ giữ mục đạt, song song cân 4 điểm; đạt mới chốt mass/caster/lỗ mating và phát hành in/gia công.
