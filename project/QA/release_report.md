# QA RELEASE REPORT — HG1 R4 PARTIAL-11 STAGING (25/12/2026)

> **STAGING MỘT BẢN HIỆN HÀNH: R4-partial-11-staging-sprint5h-25-12-2026** — 288 chi tiết, 170 STL, bao gập X×Y×Z = 290,0×454,0×290,8 mm, bao mở 290,0×714,0×426,0 mm (X ngang, Y cao, Z sâu), khối lượng ước 2.375,15 g, CG ước −5,10/138,42/−24,60 mm, caster ước 28,92% khay 0 / 29,05% khay 8, M3 GT2 48:20 đai 190 tâm 60,34 tốc độ băng giấy 0,226 m/s (bench BLOCKED), bảng 381 dòng PASS-SO 190/BLOCKED 190/PARTIAL-DRAFT 1. Bố trí in envelope 10 mặt/143 vị trí + coupon plan 256 mm đã lập; 122/170 STL hộp đặc chưa lỗ/khe/gân nên **FAIL gói in nguyên trạng**. Nhãn PARTIAL/DRAFT — SIM_UNCALIBRATED; không READY_TO_PRINT/COMPETE, không khẳng định hợp lệ thi. Release partial-10 không bị ghi đè; staging này chưa Drive.

Phần dưới banner là lịch sử partial-10 trở về trước, không dùng số cũ làm hiện hành. Kết luận staging: xem STATUS.md, QA/INDEPENDENT_VERIFICATION.md, QA/PARTIAL11_BEFORE_AFTER.csv.


Kết luận: **R4 PARTIAL/DRAFT: G0–G5 phần số chạy, S1 số sweep/CG/roller đã sửa, còn blocker vật lý + quét động nên chưa DIGITAL_RELEASE; G6 vật lý BLOCKED.**
Không READY_TO_PRINT, không READY_TO_COMPETE. SIM_UNCALIBRATED.

## Bảng PASS/FAIL/BLOCKED theo loại
| Loại | PASS | FAIL | BLOCKED | Bằng chứng |
|---|---|---|---|---|
| CAD | bao gập 290×454×291, 108 chi tiết, 54 STL kín, GLB 0,29 m, BOM/part_map, quét tĩnh+động 0 giao thoa thật | CG/mass là ước tính | dung sai in, bench TT/caster | QA/clearance.csv, CAD/part_map.csv |
| KINEMATICS | 6 demo, tỉ số truyền, bao mở, cờ/mast/lift/traverse | — | ly hợp dọc xà thật | VIEW/viewer, SIM/tests |
| SIM | 30/30 test Node: không strafe, bóng liên tục/không chồng, điểm, mất link, hết giờ | — | physics contact hiệu chỉnh, dòng/mômen | SIM/tests/test_results.csv |
| REAL | — | — | 39/45 test gốc, 222 trường đo null, rail ThingBot, sân/xà/rãnh, hub, luật BTC mới | QA/measurements.json |

Test gốc 45 bài: PASS số 5 (I01,I02,P04,E03,E04), BLOCKED 40 (kể cả I04 STEP).
Rule check nội bộ 21 PASS/11 BLOCKED; lock check 17 PASS/5 BLOCKED (chưa BTC xác nhận).

## 6 demo
1. Lái tiến/lùi/quay/quay tại chỗ, đai/bánh đồng bộ, không strafe — PASS kinematics.
2. Hút/nâng chuỗi đầy 8 bóng liên tục không teleport — PASS kinematics.
3. Nhả cam/R1/R2/R3 cửa điều tiết + điểm đúng màu — PASS kinematics/sim.
4. Cờ kẹp/cắm/thu tay — PASS kinematics (lỗ cờ thật BLOCKED).
5. Cột mở/móc khóa/nâng 80/giữ thụ động — PASS kinematics (tải thật BLOCKED).
6. Dọc xà Đất→Nước 500 mm — PASS kinematics PROVISIONAL; nếu ly hợp không đạt G3 thì assisted gắn nhãn.

## Tối đa 10 lỗi/blocker ưu tiên còn lại
1. S0 Luật BTC mới nhất + phiếu 24 mục chưa xác nhận.
2. S0 Rail/dòng ThingBot chưa đo; cấm UBEC theo snapshot.
3. S0 Đường lực leo/chuyển giai đoạn/ly hợp chưa FEA/fixture.
4. S0 Xà Ø/tiết diện, rãnh, lỗ cờ chưa đo.
5. S1 Hub/socket bánh, trục TT, tai servo chưa đo (222 null).
6. S1 Quét động (pose trung gian) chưa đầy đủ; quét tĩnh gập+mở đã phân loại 249/245 cặp AABB, 0 giao thoa thật >0,5 mm.
7. S1 Khối lượng/CG ước tính 2,30 kg, CG x-7,8/y148,1/z-32,3, tải caster ~22%/lái ~78%, chưa cân thật.
8. S1 Physics SIM_UNCALIBRATED, chưa solver contact hiệu chỉnh.
9. S2 Render trực giao tự dựng đã xem; chưa ảnh chụp trình duyệt thật.
10. S2 Firmware mới giả mã, pinmap BLOCKED.

## Cổng
G0 PASS phần số/BLOCKED đo · G1 PASS số · G2 PASS số · G3 PASS kinematics/BLOCKED tải ·
G4 PARTIAL bao hình/STEP faceted, quét tĩnh PASS/quét động BLOCKED · G5 PASS sim/viewer · G6 BLOCKED toàn bộ.

## Tích hợp đội muse 24/12 tối
- M3 băng 0,20 m/s cần motor ~212 rpm; TT 1:48 ~200 rpm không tải = FAIL điều kiện, đo TT thật.
- Cột giữ HARD_LOCK 2 đoạn 380+380, overlap ≥120; cột 3 đoạn chỉ phương án so sánh.
- BOM R4 36 dòng: PRINT/BOM_R4_36.csv (BOM.csv 149 dòng chi tiết giữ nguyên).
- QA 20 test: QA/qa20_matrix.csv. Bao hình cao gập 500 vs xuất phát 850: BLOCKED chờ BTC.
- Scoring: mỗi robot mức leo cao nhất, cộng qua robot (test P-05).
- STEP: CAD/FULL_R4_STOWED.step + FULL_R4_ACTIVE.step, 147 solid, faceted (trụ 24-gon), kiểm mở lại vỏ kín/tham chiếu đạt; CAD/PARTS 51 STEP chi tiết tự chế.
- Render kiểm hình: VIEW/demo_evidence/render_*.png (raster trực giao tự dựng, không phải ảnh chụp trình duyệt).
- Lỗi số còn lúc đó: CG z FAIL, con lăn xuyên sàn, sweep chưa đủ → nhãn PARTIAL/DRAFT (đã sửa ở R4-partial-3 dưới).

## R4-partial-4 — quét giao thoa động 6 demo (24/12/2026 tối)
- Quét động SAT faceted 200 pose trung gian: demo1 bánh/con lăn 0–360°, demo2 cánh băng vòng kín s0–512, demo3 máng stow→cam/R1/R2/R3 + cửa 0–1, demo4 tay cờ -90→-25°, demo5 cột 0–100%, demo6 dọc xà (rigid). Kết quả QA/dynamic_sweep.csv: 0 giao thoa thật >0,5 mm; khớp khai báo/chạm thiết kế/tách hẳn phân loại từng cặp, sàn min y -0,057 mm (chạm thiết kế).
- Va thật tìm thấy và đã sửa: cánh băng viewer cũ đi thẳng xuyên khay/cánh đối diện → vòng băng kín đúng puly (tâm cánh bán kính 20,823, pitch64); con lăn trụ thẳng xuyên sàn -1,25 mm khi quay → profile barrel taper trong bao Ø60 (builder/STEP/viewer/sweep thống nhất); cánh hồi va pin/floor/receiver → pin dời z-55, receiver dời (-55,115,-88), khe cánh khai báo cắt ở sàn/đáy khay/vách sau khay/vỏ trên (phải cắt khi chế tạo).
- Quét tĩnh xuất lại: gập 245 cặp, mở 241 cặp, 0 giao thoa thật >0,5 mm. Test Node 31/31 PASS (thêm CAD-08).
- Vẫn PARTIAL/DRAFT: physics solver/timestep chưa hiệu chỉnh (QA-SIM-03/04 BLOCKED), khe dây chưa quét, blocker vật lý rail/xà/rãnh/lỗ cờ/luật BTC/đo kit/M3 212 rpm; không READY_TO_PRINT/COMPETE.

## R4-partial-3 — sửa S1 số (24/12/2026 tối)
- Con lăn Mecanum: trục 45° đúng tangent (tay gương chéo), tâm r25, bao ngoài Ø60 tiếp sàn y=0 (trước xuyên -6,5 mm); viewer con lăn quay quanh trục bánh.
- CG: pin thấp dời z-68→-30, CG ước x-6,1/y139,8/z-29,7 đạt x±8, y≤150, z-17,5±15 (test CAD-06; chưa cân thật).
- Va thật đã dời: khung cassette vào trong mặt bánh x≤114, M4/RX1/SW1/S5/M3/tay cờ/cột cờ/gear tránh chồng; quy ước quay thống nhất Rx*Ry*Rz.
- Quét giao thoa SAT (hình faceted như STEP): gập 249 cặp AABB = 190 khớp khai báo + 4 chạm thiết kế + 55 tách; mở 245 = 181 + 7 + 57; giao thoa thật >0,5 mm = 0 cả hai tư thế (QA/sweep_pairs.csv). Khớp khai báo gồm bao hub/cassette cắt lỗ/vỏ cắt lỗ — phải kiểm khi chế tạo thật.
- Test Node 30/30 PASS (thêm CAD-05/06/07). STEP/GLB/STL/viewer/render/manifest/ZIP xuất lại một bản.
- Vẫn PARTIAL/DRAFT: quét động pose trung gian, rail/xà/rãnh/lỗ cờ/luật BTC/đo kit chưa có; không READY_TO_PRINT/COMPETE.

## R4-partial-5 — chassis chốt Liêm 18:37 (24/12/2026 tối)
- Bỏ 4 Mecanum + GT2 lái hai bên. 2 bánh vàng Ø65 tâm x±128,y32,5,z-70 do 2 TT vàng 1:120 dẫn trực tiếp (khớp nối/trục thép/bi 625); 2 caster cầu Ø25 cao34 Nshop trước x±115,z+105, bi tâm y12,5 tiếp sàn, đế y34, bracket y34–44, khung hông cắt hốc z>85. Trục dọc 175, miệng hút hở (caster x102,5–127,5 ngoài cánh băng x±75/comb x±82).
- TT 1:120 83rpm/5V, thân70x22x18 trục dẹtØ5,4, thiết kế≤6V không giả định 8,4V; sim tiến0,30/lùi0,18m/s. ThingBlock0.6+ M1/M2/M3/M4 S1-S5; MG996R120° S1 servo111,7°, S4 97,5°, S5 60°; PS2 receiver45x32x15; caster chưa tải/đế.
- M3 TT 1:120 tăng tốc GT2 36:20=1,8 (puly ngoài x-116): băng 149rpm trục, 0,169 m/s ở 5V, mômen ~0,50kg.cm, lực cánh ~4,5N; thử kẹt/dòng bắt buộc.
- CG ước x-7,8/y148,1/z-32,3, 2,30kg; tải caster trước ~22%, lái ~78% (đề xuất CG z-20 → 29/71 chưa đạt). Quét tĩnh+động 200 pose 0 giao thoa thật >0,5mm; test 31/31; STEP 108 solid kín; render đã xem.
- Vẫn PARTIAL/DRAFT: physics solver/timestep, khe dây, rail ThingBot, định mức tải caster, bề rộng bánh/đế caster chưa đo, xà/rãnh/lỗ cờ, luật BTC; không READY_TO_PRINT/COMPETE.

## R4-partial-7-audit — kiểm định 19:50
- Kết luận trước: dòng bóng partial-6 không thông; đã sửa sàn/tấm lưng/đỉnh/H03/phễu/cổng và sim teleport.
- Khung cửa sổ thật 1,5/2/3mm, giữ đường lực TT/caster/servo/tời/cột; 178 chi tiết,112 STL,STEP178 solid.
- Mass2,498kg vượt mục tiêu2,4kg; CG-6,7/129,8/-29,2; caster23,3%/drive76,7%.
- Quét tĩnh290/279 cặp + động200 pose/6 demo 0 giao thoa thật; test39/39; bảng QA/AUDIT_PARTIAL7.*.
- Vẫn PARTIAL/DRAFT: solver, rail, caster rating, BTC/sân, bench thật; không READY_TO_PRINT/COMPETE.

## R4-partial-9-3d-hoan-thien — sang 25/12/2026
- Liem chot hoan thien 3D so, in tinh sau; kho in 256x256x256 chi ghi thong so, bo 40cm.
- Bao gap290x454x290.5 (ngang290<=300), mo290x714x425.6; mass2361.9g uoc bien38.1g, CG-4.7/134.7/-24.5, caster29.01% tray0/29.14% tray8.
- Co cau S2/S3/S5/guide/neo/envelope chi tiet trong model; 237 chi tiet/143 STL/STEP237; quet tinh+ dong0 giao thoa that; Node51/51.
- BANG-THONG-SO-KY-THUAT.md/.csv 320 dong PASS-SO190 FAIL2 BLOCKED127. M3 0.169 FAIL 0.20; ARENA va cham FAIL-SIM.
- Van PARTIAL/DRAFT SIM_UNCALIBRATED: bench/BTC/san/rail/solver BLOCKED, khong READY_TO_PRINT/COMPETE.

## R4-partial-10-co-khi-sua-fail — sang 25/12/2026
- Sua 3 FAIL co khi partial-9: toi 2:1 that tang->puly dong GPUL1 tren cot->neo chet khung ANCH1/FANCHBR; S3 pocket tam51 khe sang45; truc/bracket/khop explicit S1/S3/S4/S5/M3/M4/jack/canh bang/moc/pawl/link phanh.
- 288 chi tiet/170 STL/STEP288, mass2373.65g CG-4.9/138.3/-25.6 caster28.27/28.40%, bao gap290x454x290.5 mo290x714x425.6, quet tinh+ dong0 giao thoa that, Node52/52, bang thong so381 dong.
- Chi thiet ke 3D, phan in chua lam, chua tu duyet. Van PARTIAL/DRAFT SIM_UNCALIBRATED: bench/BTC/san/rail/solver BLOCKED.
