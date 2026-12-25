# Báo cáo chi tiết cuối sprint 5 giờ ThingBot HG-1 — 11:05–16:05, 25/12/2026

> **Một bản hiện hành ứng viên:** `R4-partial-15-insert-offset-candidate` (gói cuối sprint, thư mục `final-package/staging-final/HG1_R4_RELEASE`), trên máy Mỹ, **chưa Drive**, toàn xe mẫu số. Release partial-10 và các staging partial-12/13/14 **không bị ghi đè**.
>
> **Nhãn bắt buộc:** **PARTIAL/DRAFT — SIM_UNCALIBRATED**. Đây **không** phải sản phẩm hoàn thành, **không** READY_TO_PRINT, **không** READY_TO_COMPETE, **không** khẳng định hợp lệ thi, điểm thật hay tương tác thật. Mọi số khối lượng/CG/caster/tốc độ dưới đây là số mẫu số/ước tính coupon-gated chưa cân/bench, trừ khi ghi rõ là số tự kiểm từ file.

## 0. Kết luận một dòng

Sprint đã đưa mẫu số từ partial-10 (288 chi tiết, M3 FAIL 0,169 m/s, chưa layout/coupon) lên partial-15 (307 chi tiết, M3 giấy 0,226 m/s, layout print-only 160 vị trí/10 mặt 256 mm, 302 STL mesh sạch, insert có bản vẽ, điều khiển logic 18/18 + SIM 52/52), nhưng **bản in hoàn chỉnh vẫn FAIL** và **luật/tương tác thật/công suất thật vẫn BLOCKED** vì chưa Luật V4, chưa đo kit/sân/xà, chưa coupon in thật, chưa cân, chưa bench, chưa nguyên mẫu.

## 1. Đối chiếu từng yêu cầu của Liêm (lệnh 11:05, 25/12/2026)

| # | Yêu cầu Liêm | Trạng thái | Bằng chứng tự kiểm từ file | Việc gỡ chặn |
|---|---|---|---|---|
| 1 | Hoàn thành bản in 3D trong hôm nay | **FAIL hoàn chỉnh** (PASS-SO đóng gói/mesh/layout) | 302 STL (164 in + 27 MAKE ref + 4 thanh dài + 26 coupon + 81 insert ref) + 33 DXF, mesh boundary/non-manifold/degenerate 0/0/0, 0 hộp 12 tam giác trong PRINT/STL; layout 160/10, 0 overlap/ngoài bàn/trùng ID, khe tối thiểu 4,0 mm; STEP 307 solid ×2. Nhưng lỗ mating insert/offset còn provisional, CP-LATCH-01 giả định tiết diện xà, CP-CAS chưa có theo đế caster thật, chưa slicer/profile/coupon in thật, 5 FAIL gốc offset chỉ đóng khi coupon đạt | Đo kit/xà thật, in coupon theo gate, slicer profile thật; giao diện nào đạt mới chốt lỗ và phát hành in/gia công giao diện đó |
| 2 | Đúng tương tác với thực tế | **BLOCKED** | Sweep/giao thoa và render 6 mặt chỉ trên mô hình; chưa đo kit/sân/xà/rãnh/lỗ cờ, chưa nguyên mẫu, chưa bench cụm | Đo kit/sân/xà + fixture/bench từng cụm + nguyên mẫu |
| 3 | Đúng luật chơi | **BLOCKED hợp lệ** (PASS-SO trần thiết bị trong model) | Model giữ 1 ThingBot, 1 PS2, đúng 2×18650, 4 TT, 5 servo (3 MG996R + 2 SG90), công tắc nguồn; không MG90S/UBEC/driver/tụ ngoài BOM. Spec 427 dòng: PASS-SO 158 / FAIL 1 / BLOCKED 267 / PARTIAL-DRAFT 1. Chưa Luật V4 gốc, phiếu 24 mục, BTC xác nhận bao gập/mở/xuất phát, tỉ số truyền ngoài, servo/rail, khối lượng có tính bóng hay không | Luật V4 gốc + phiếu 24 mục + BTC trả lời; chưa gửi BTC/RFQ (CHUA_GUI) |
| 4 | Công suất thu bóng và thả bóng cao nhất, chiến thuật thực hiện tốt | **BLOCKED bench** (cải tiến trên giấy) | M3 GT2 36:20 → 48:20, đai 190 mm, tâm 60,34 mm, slot 58,9–61,9 mm; băng giấy 0,169 → 0,226 m/s tại 5 V, nhịp cánh 2,65 → 3,53/s, con lăn 0,335 → 0,447 m/s; giá: mô-men TT yêu cầu +33,3% cho cùng lực kéo đai. S3 pocket sáng 45 mm cho bóng Ø40 trên giấy. Cổng bench chưa chạy: tải 8 bóng/pin thấp trung vị ≥0,22, tối thiểu ≥0,20 m/s, thu 8 trung vị ≤13 s/P90 ≤18 s, kẹt lặp/can thiệp = FAIL; dự phòng 47:20 đai 186 mm (0,221 m/s giấy). Chiến thuật chính 2 vòng + cờ + leo Đất; TRAVERSE/Nước **FAIL khóa cứng** | Bench M3 48:20 + S3 đúng một bóng trên kit thật; không tăng tốc thêm trước bench |
| 5 | Ưu thế thu bóng, tốc độ, di chuyển | **BLOCKED thật** | Chưa lái thật/sân thật/trận tập; ARENA lịch sử 83,5 va chạm/trận là FAIL-SIM, không phải điểm thật và không dùng để khẳng định ưu thế | Nguyên mẫu + sân thật + log trận tập |
| 6 | Trọng lượng robot tốt | **PASS-SO ước coupon-gated / BLOCKED thật** | Tự cộng model = part-map = 2.364,73 g coupon-gated chưa cân (dư 35,27 g tới 2.400; +8 bóng giả định 2,7 g = 2.386,33 g, dư 13,67 g); chưa offset 2.414,73 g **FAIL** 2.400; CG −4,24/138,83/−24,40 mm; caster ước 29,04% khay 0 / 29,17% khay 8 (khay 8 chỉ với giả định bóng CG z=−2 mm); 150 chi tiết provisional = 759,0 g (32,1% khối lượng) | Coupon offset từng mục + cân từng mục chỉ giữ mục đạt + cân 4 điểm khay 0/8 |
| 7 | Tính năng hoạt động tốt, người điều khiển dễ dàng | **PASS-SO logic / BLOCKED bench** | Sơ đồ PS2 1 trang chốt nút cuối; macro ○ đúng một bóng khóa lái/R1/R2/S1/cờ; creep L3/phanh R3; một servo chạy tại một thời điểm, M3 tạm dừng khi servo chạy; mất PS2 về neutral, recovery neutral ≥300 ms + Start, không tự chạy lại; chuỗi leo DEPLOY_MAST → LOCK_EXTENDED → HOOK_CAPTURE → PRELOAD → LIFT_RELEASE (−35°) → LIFT → TOP_HOLD → LOWER → UNLOAD_UNHOOK → RETRACT, TRAVERSE khóa cứng. Chạy lại trên bản sao: control 18/18, SIM 52/52 (SIM_UNCALIBRATED). Chưa bench PS2/rail/dòng/sụt áp/reset, chưa cảm biến vị trí thật | Bench điện/PS2 trên kit thật + fixture leo |
| 8 | Kế hoạch tổng thể, huy động hết lực lượng, mỗi con nhiều agent hợp tác liên tục | **ĐÃ THỰC HIỆN trong sprint** | Kế hoạch sprint 11:05–16:05; agent nội bộ chạy nhiều đợt song song (cơ khí, in, điện/điều khiển, luật/BOM, QA độc lập, tích hợp, climb-v2/v3/v3.1, mass/caster, composite/climb STL, insert drawings, offset STL, QA từng bản); NHIEMVU=31 rồi NHIEMVU=32 giao đội 10 muse TK.Pro.08–17 kiểm chéo theo cặp. Con 1,2,3,5,8,9,10 đã nộp NHIEMVU=32; con 4 im lặng chưa trình bày tổng quan nên chưa giao chuyên môn; con 6 chưa chọn A/B bench điện; con 7 chờ Liêm quyết chia sẻ số kỹ thuật NHIEMVU=32 | Liêm quyết chia sẻ con 7; ra lệnh trực tiếp con 4/con 6 nếu vẫn kẹt |
| 9 | Hạn 5 tiếng xong tất cả + báo cáo chi tiết | **Báo cáo/gói ứng viên xong trong sprint; "tất cả" thật chưa xong** | Gói cuối này + ZIP/manifest/hash + render contact gập/mở + báo cáo này + before/after partial-10→15 + hướng dẫn lắp ráp/phiếu tick. Phần thật (Luật/đo/coupon/cân/bench/fixture/nguyên mẫu/trận tập) không thể đóng bằng mô hình số; ghi FAIL/BLOCKED thay vì tuyên bố hoàn thành | Xem mục 5 |

## 2. Before/after partial-10 → partial-15

Chi tiết máy đọc: `QA/PARTIAL10_TO_PARTIAL15_BEFORE_AFTER.csv` trong gói.

- **Chi tiết:** 288 → 307 (thêm cụm leo climb-v3.1, bỏ BOWDEN_R; insert/offset không thêm chi tiết toàn xe).
- **M3:** GT2 36:20, băng 0,169 m/s **FAIL** → GT2 48:20 đai 190 tâm 60,34 slot 58,9–61,9, băng giấy 0,226 m/s, bench BLOCKED; dự phòng 47:20 đai 186 tâm 58,87 (0,221 m/s giấy), dự phòng hình học 38:16 đai 182 (0,223 m/s giấy, lực đai +25%).
- **Khối lượng ước:** 2.373,65 g → 2.364,73 g **coupon-gated chưa cân**; điểm giữa sprint từng lên 2.414,73 g FAIL khi thêm cụm leo, offset −50,0 g từng chi tiết mới về 2.364,73 g trên giấy. Chưa offset vẫn FAIL.
- **CG ước:** −4,94/138,34/−25,62 → −4,24/138,83/−24,40 mm.
- **Caster ước khay 0/8:** 28,27/28,40% → 29,04/29,17% (dịch mạch/receiver/công tắc + offset phía sau, không khối lượng chết; cân 4 điểm BLOCKED).
- **Bao hình:** gập 290,0×454,0×290,46 → 290,0×454,0×290,82 mm; mở 290,0×714,0×425,63 → 290,0×714,0×425,99 mm (X ngang/Y cao/Z sâu; cách đo BTC BLOCKED).
- **Spec:** 381 dòng (PASS-SO 190/FAIL 2/BLOCKED 188/PARTIAL-DRAFT 1) → 427 dòng (PASS-SO 158/FAIL 1/BLOCKED 267/PARTIAL-DRAFT 1). PASS-SO giảm vì spec mở thêm hạng mục leo/insert/offset chưa có bằng chứng thật; FAIL duy nhất còn lại là TRAVERSE/Nước. Đây là ghi trung thực hơn, không phải thụt lùi.
- **In 256 mm:** chưa layout/coupon → layout print-only 160 vị trí/10 mặt, 0 overlap/ngoài bàn, khe tối thiểu 4,0 mm, filament ước 970,5 g/29,18 giờ một máy chưa slicer (chưa tính in hỏng, cần khoảng 15% dự phòng vật liệu); 26 coupon STL (10 giao diện + 7 leo + 9 offset), CP-CAS còn BLOCKED đo đế caster.
- **STL:** 170 STL (122 hộp đặc 12 tam giác) → 302 STL phân loại rõ (164 in + 27 MAKE ref + 4 thanh dài tự chế + 26 coupon + 81 insert ref) + 33 DXF; 0 hộp 12 tam giác trong PRINT/STL; mesh 0/0/0.
- **Composite/climb:** 40 composite chưa tách + climb chưa STL → tách 62 dòng (49 thân in + insert, 8 MAKE tham chiếu, 5 cáp mua-cắt), insert 101 dòng/136 cái có bản vẽ/DXF/STL tham chiếu, lỗ mating provisional.
- **Leo:** tời/pawl partial-10 chưa vươn cột/nhả chốt/chốt móc trong trận → climb-v3.1 dual-spool M4 24:72 (dự phòng 20:80), chốt PIN ngắn Ø6 rút 6,0 mm, S5 LIFT_RELEASE −35° kéo ròng 10,72 mm sau hao Bowden giả định 1,5 mm, latch C07 thụ động + chỉ thị; fixture BLOCKED, TRAVERSE/Nước FAIL khóa cứng, leo Đất là kế hoạch chính.
- **Điều khiển:** SIM 52/52 → control logic 18/18 + SIM 52/52 chạy lại trên bản sao gói cuối.
- **Render:** 12 ảnh 6 mặt + 2 contact partial-10 → 12 ảnh 6 mặt + 2 contact partial-15, đã xem trực tiếp 2 contact sheet trong gói cuối.

## 3. Phê duyệt tối ưu của Mỹ (ủy quyền Liêm 09:08, 25/12/2026) và thông số khóa

Phê duyệt chỉ khóa **lựa chọn/số thiết kế số** để tích hợp và bench; không phê duyệt hợp lệ thi/READY_TO_PRINT/READY_TO_COMPETE. Sổ đầy đủ: `PHE-DUYET-TOI-UU-VA-TON-DONG.md` (R7). Điểm khóa chính:

- Chassis: 2 bánh vàng Ø65 TT 1:120 trực tiếp x±128 z−70; 2 caster cầu Ø25 cao 34 x±115 z+87; wheelbase 157 mm; bỏ Mecanum/R3/omni.
- Actuator: 4 TT vàng; 5 servo S1/S4/S5 MG996R, S2/S3 SG90; không MG90S/UBEC/driver/tụ ngoài BOM khi BTC chưa xác nhận.
- M3: GT2 48:20, đai 190, tâm 60,34, slot 58,9–61,9, băng giấy 0,226 m/s; dự phòng 47:20 đai 186. TD-04 chỉ đóng khi bench tải/pin thấp đạt.
- Caster/mass: dịch mạch +6 mm, receiver +15 mm, công tắc hông trái trước; sau đó TB2 +3/RX +2/SW +12 mm z, pin không dịch; offset −50,0 g từng chi tiết coupon-gated (F01 twin cheeks tách in 150 mm, SHELL1 da 1,0, A08 pocket 1,2, C05 má+crown, C06 POM rỗng, WP2 pocket, RATCH1 alu, C03 thân PETG + insert alu BLOCKED-cấu thành, TB1 cantilever).
- Leo: M4 24:72 dual-spool quấn ngược (tang nâng pitch r15,0 cáp Ø2,0; tang vươn pitch r7,5 cáp Ø1,5; fleet 0°), dự phòng 20:80; PIN ngắn Ø6 rút 6,0 mm; S5 detent −40/−35/0/+25/+50°, tang pitch r20; latch C07 thụ động; duỗi cột sớm trước cờ, cứu hộ móc 139 s; TRAVERSE/Nước khóa cứng.
- In: khổ 256×256×256 mm; coupon-first theo gate; layout 160/10 không phải lệnh in toàn xe; thanh dài 380 mm tự chế cắt, F01 tách in nối tại spacer.
- Điều khiển: nút PS2 chốt trong `CONTROL/SO-DO-DIEU-KHIEN-1-TRANG.md`; một servo tại một thời điểm; macro ○ một bóng; mất PS2 neutral/recovery có chủ đích; không Pause thi đấu.

## 4. Tồn đọng và điều kiện mở lại

| Mã/nhóm | Tồn đọng | Điều kiện mở lại/đóng | Không được suy ra |
|---|---|---|---|
| TD-01 | Luật V4, phiếu 24 mục, bao gập/mở/xuất phát, UBEC/tụ, MG90S, thay pin, tỉ số truyền ngoài, khối lượng tính bóng | Văn bản gốc/BTC trả lời | Không khẳng định hợp lệ thi |
| TD-02 | Sân, núi, rãnh, lỗ cờ, xà Đất/Nước | Bảng đo sân/xà/rãnh/lỗ cờ | Preset máng/móc hiện tại chỉ là snapshot |
| TD-03 | Rail servo 5 V, cổng M1–M4, dòng đồng thời, sụt áp/reset | Bench điện trên kit thật | Không chốt UBEC/driver ngoài BOM |
| TD-04 | M3 đạt tốc độ tải | Bench 48:20 tải 8 bóng/pin thấp đạt trung vị ≥0,22/tối thiểu ≥0,20, không kẹt lặp; FAIL thì 47:20 | 0,226 m/s giấy không phải tốc độ thật |
| TD-05 | Bench S2/S3/S5, cột, tời, pawl, latch, Bowden, fixture leo | Fixture cột–tời–móc Đất đạt chu trình đầy đủ + mất điện giữ tải | Không khẳng định giữ tải/kẹp/xả đúng một |
| TD-06 | Intake/khay/máng bóng thật | Bench hút/giữ/xả bóng thật theo tiêu chí | Hình học thông không bằng vận hành đạt |
| TD-07 | Kích thước kit thật (board, receiver, TT, bánh, caster, servo, công tắc, puly) | Ảnh + đo trực tiếp kit | Không chốt lỗ mating theo envelope tạm |
| TD-08 | Khối lượng/CG/caster thật | Coupon + cân từng mục + cân 4 điểm khay 0/8, trái/phải | 2.364,73 g và 29,04/29,17% là ước coupon-gated |
| TD-09 | Coupon in thật, slicer/profile/vật liệu, in/lắp thử | In coupon theo gate đạt + slicer profile thật | Layout/STL sạch không phải READY_TO_PRINT |
| TD-10 | Envelope dây/vít/caster khi chế tạo | Rà lắp thật, khe/sleeve chứng minh | Sweep mô hình không hết chạm chế tạo |
| TD-11 | Physics/ARENA va chạm | Solver/contact thông số thật, chạy lại đủ mẫu | Điểm sim không phải điểm thật |
| TD-12 | Nguyên mẫu và 20 trận tập | Nguyên mẫu hoàn chỉnh + log/video đủ trường | Không READY_TO_COMPETE |
| TD-13 | Con 4 chưa tổng quan, con 6 chưa bench điện, con 7 chờ chia sẻ | Con 4 trình bày 6/6; con 6 chọn A/B; Liêm quyết chia sẻ con 7 | Không giao chuyên môn con 4 trước tổng quan |
| TRAVERSE | Truyền động dọc xà Nước | Cơ cấu thật trong trần actuator/mass + fixture đạt | Kế hoạch hiện tại chỉ leo Đất |

## 5. Việc tiếp theo — Liêm / BTC / bench

**Một việc gỡ chặn ưu tiên nhất:** đo kit/xà thật + in CP-SHELL/CP-A08/CP-F01 và coupon giao diện theo gate, cân từng mục chỉ giữ mục đạt, song song cân 4 điểm. Đạt mới chốt mass/caster/lỗ mating và phát hành in/gia công từng giao diện.

1. **Liêm quyết:** (a) chấp nhận partial-15 là bản ứng viên hiện hành thay partial-10 cho giai đoạn coupon/bench hay yêu cầu sửa điểm nào; (b) chia sẻ số kỹ thuật NHIEMVU=32 cho con 7 (gửi một lần / lưu quy tắc đội / không gửi); (c) ra lệnh trực tiếp tài khoản con 4/con 6 nếu vẫn kẹt; (d) lưu gói cuối lên Drive hay giữ máy Mỹ; (e) điền người gửi/kênh/nhà cung cấp và quyết gửi BTC/RFQ (hiện CHUA_GUI, ô trống).
2. **BTC (chưa gửi):** Luật V4 + phiếu 24 mục; bao gập/mở/xuất phát và vật tính vào bao; UBEC/driver/tụ; servo MG90S/SG90/MG996R; TT/tỉ số truyền ngoài; pin thay thế; sân/núi/rãnh/lỗ cờ/xà; khối lượng có tính bóng/cờ; vật liệu in/insert.
3. **Bench/coupon theo thứ tự:** đo kit/xà → CP-SHELL/CP-A08/CP-F01 → coupon giao diện B/C/D/E trong hướng dẫn lắp ráp → bench M3 48:20 + S3 → bench điện/PS2 → fixture leo Đất → cân 4 điểm → lắp nguyên mẫu → trận tập có log/video. Cụm nào FAIL thì dừng cụm đó, không in hàng loạt, không treo robot thật.

## 6. Kiểm chứng độc lập gói cuối

Xem `QA/KIEM-CHUNG-DOC-LAP-GOI-CUOI.md` và `QA/verification-final.json` trong gói: tự kiểm ZIP/manifest/hash, spec, STL mesh/bbox, layout, STEP solid count, mass/CG/caster từ model, chạy lại SIM/control trên bản sao, xem trực tiếp 2 contact sheet. QA partial-15 độc lập ở `QA/QA-DOC-LAP-PARTIAL15.md`; hai FAIL tài liệu QA nêu (banner partial-11, CHANGELOG) đã sửa trước gói cuối và ghi trong CHANGELOG.
