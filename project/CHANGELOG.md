# CHANGELOG
## Goi cuoi sprint 5 gio — 25/12/2026 (partial-15, khong doi hinh hoc/so lieu)
- Them QA/BAO-CAO-CHI-TIET-CUOI-SPRINT-5H-25-12-2026.md, QA/PARTIAL10_TO_PARTIAL15_BEFORE_AFTER.csv, QA/NHIEMVU32-PEER-SUMMARY.md, QA/QA-DOC-LAP-PARTIAL15.md + ma tran yeu cau Liem, PRINT/HUONG-DAN-LAP-RAP-PARTIAL15.md + phieu tick coupon/lap rap, QA/KIEM-CHUNG-DOC-LAP-GOI-CUOI.md.
- Nguon partial-15 dong bang lai hash 55c902b91d27d5eade5590895248acdfbdd007c5f798c20c4cc9dfd1c099e549; hai FAIL tai lieu QA partial-15 (banner partial-11, CHANGELOG) da sua truoc goi cuoi.
- Nhan PARTIAL/DRAFT — SIM_UNCALIBRATED; khong READY_TO_PRINT/COMPETE/hop le thi.

## R4-partial-15-insert-offset-candidate — 25/12/2026 đợt 10 merge insert + offset STL
- Insert 62/62 parent, 101 dòng/136 cái, 33 DXF, 81 STL ref; PADCL1..8 ánh xạ 8 ID (QA wave9).
- Offset STL 11 chi tiết thay envelope: F01 tách in, SHELL1 da1.0, A08 pocket1.2, C03 PETG+insert BLOCKED-cấu thành, RATCH1 alu (thép 26,7g FAIL), C05/C06 MAKE, SUPTB3/4 gusset có lỗ; 9 coupon offset.
- QA wave9: mass_est C05/WP2 đã gồm extra, tách body/extra/total cấm cộng trùng; 5 FAIL gốc chỉ đóng khi coupon đạt.
- Layout → 160/10 filament 970.5 g/29.18 giờ ước; spec → 427 dòng {'PARTIAL/DRAFT': 1, 'PASS-SO': 158, 'BLOCKED': 267, 'FAIL': 1}; PARTIAL/DRAFT — SIM_UNCALIBRATED.
- Sửa QA partial-15 (tài liệu): banner partial-11 trong README/STATUS đánh dấu LỊCH SỬ/ĐÃ BỊ THAY THẾ, mục partial-15 đưa lên đầu CHANGELOG, đóng băng lại MANIFEST/ZIP/hash; không đổi hình học/số liệu partial-15.

## R4-partial-11-staging-sprint5h-25-12-2026 — 25/12/2026 sprint 5 giờ
- M3 GT2 36:20 -> 48:20 (M3P36 -> M3P48), đai 190, tâm 60,34, slot 58,9–61,9; băng giấy 0,169 -> 0,226 m/s, bench BLOCKED; dự phòng 47:20 đai 186.
- Caster shift mạch +6 mm/receiver +15 mm/công tắc hông trái trước; caster ước 28,27/28,40% -> 28,92/29,05%; mass 2373,65 -> 2375,15 g; bao gập z 290,5 -> 290,8.
- part_map thêm source/manufacturing_route/stl_path/step_path/bed_id/hướng/support; BOM thêm route + nhãn CHUA_GUI/BLOCKED_BUY_FINAL/BLOCKED_PRINT_FINAL, ô người/kênh/nhà cung cấp trống.
- Bed layout 256 envelope 10 mặt/143 vị trí, coupon plan, long parts, delta BOM, classification 288; FAIL 122/170 STL hộp đặc.
- Render 6 mặt partial-11; SIM/CONTROL đồng bộ 48:20; sổ phê duyệt R3. Nhãn PARTIAL/DRAFT — SIM_UNCALIBRATED.

## R4-digital-1 — 25/12/2026
- Mô hình tham số toàn xe 147 chi tiết, 9 actuator, PROVISIONAL gắn cờ.
- Viewer Three.js tương tác + 6 demo + PS2 gamepad/bàn phím.
- Sim kinematics SIM_UNCALIBRATED: lái không strafe, bóng liên tục không chồng, điểm, máy trạng thái.
- GLB mét (0,29 m), 51 STL mm kín, BOM/part_map/clearance.
- 25 test tự động Node PASS; QA PASS/FAIL/BLOCKED theo CAD/KINEMATICS/SIM/REAL.
- STEP faceted B-rep xuất bằng writer riêng (không kernel CAD sẵn, không cài thêm), kiểm mở lại đạt.

## R4-partial-2 — 24/12/2026 tối
- STEP faceted 2 tư thế + 51 part, kiểm mở lại; render trực giao; BOM36; QA20; scoring cao nhất/robot; nhãn PARTIAL/DRAFT.

## R4-partial-3 — 24/12/2026 tối
- Sửa con lăn tiếp sàn, CG z đạt, quét giao thoa tĩnh 0 cặp thật, 30 test PASS; vẫn PARTIAL/DRAFT.

## R4-partial-5 — 24/12/2026 tối
- Chốt Liêm 18:37: 2 bánh vàng Ø65 TT1:120 trực tiếp x±128 z-70 + 2 caster cầu Ø25 cao34 x±115 z+105; bỏ Mecanum/GT2 lái. M3 tăng tốc 36:20 băng 0,169m/s. Quét tĩnh+động 0 cặp thật, 31 test PASS; vẫn PARTIAL/DRAFT.

## R4-partial-6 — 24/12/2026 tối
- Căn cứ link linh kiện thật Liêm cấp: ThingBlock0.6+ M1/M2/M3/M4 S1-S5; TT70x22x18 trục dẹtØ5,4 thiết kế≤6V; MG996R120° S1 tăng25:20 servo111,7°, S4 giảm20:30 servo97,5°, S5 60°; PS2 receiver45x32x15; caster chưa tải/đế. Quét tĩnh+động 0 cặp thật, 33 test PASS; PARTIAL/DRAFT.

## R4-partial-7-audit — 24/12/2026 tối
- Kiểm định độc lập: sửa dòng bóng không thông, khung khoét1,5/2/3mm, pin hai bên, roller drive nối trục, sim funnel không teleport. 178 chi tiết/112 STL, mass2,498kg chưa đạt mục tiêu, CG-6,7/129,8/-29,2, quét0 giao thoa thật, 39 test PASS; PARTIAL/DRAFT.

## R4-partial-8-nhiemvu6 — dem 24/12/2026
- NHIEMVU=6 tich hop con1/2/3/5/8/9/10, con4/6/7 BLOCKED. Caster z87, mass2383.8g, CG-2.9/132.9/-26.5 caster27.7%, co cau S2/S3/S5/guide/neo/boss, 203 chi tiet/130 STL, quet0 giao thoa that, test47/47; PARTIAL/DRAFT.

## R4-partial-9-3d-hoan-thien — sang 25/12/2026
- Hoan thien 3D so theo chot Liem, in tinh sau (256x256x256 chi ghi thong so). Bao gap290x454x290.5 mo290x714x425.6, mass2361.9g CG-4.7/134.7/-24.5 caster29.01/29.14%, 237 chi tiet/143 STL, quet0 giao thoa that, Node51/51, bang thong so320 dong; PARTIAL/DRAFT.

## R4-partial-10-co-khi-sua-fail — sang 25/12/2026
- Sua FAIL co khi partial-9, chi thiet ke 3D phan in chua lam, chua tu duyet. Toi 2:1 that puly dong+neo khung, S3 pocket sang45, truc/bracket/khop explicit. Bao gap290x454x290.5 mo290x714x425.6, mass2373.65g CG-4.9/138.3/-25.6 caster28.27/28.40%, 288 chi tiet/170 STL, quet0 giao thoa that, Node52/52, bang thong so381 dong; PARTIAL/DRAFT.

## R4-partial-12-climb-v2-candidate — 25/12/2026 đợt 5 merge climb-v2
- 288→300 chi tiết; M4 16:96→24:72 dual-spool (dự phòng 20:80), DR1 D30, WP1 24T/WP2 72T, C07 latch thụ động + C07R, S5 cam+Bowden nhả PIN, TRAVERSE/Nước khóa leo Đất.
- Mass ước 2375.15→2372.25 g có điều kiện giảm F01/SHELL1/A08; caster 28.92/29.05→28.55/28.68%; spec 381→398 dòng.
- PARTIAL/DRAFT — SIM_UNCALIBRATED; fixture CL-01..CL-08/bench/BTC BLOCKED.

## R4-partial-13-climb-v3-candidate — 25/12/2026 đợt 6 merge climb-v3
- 300→307 chi tiết (thêm 8, bỏ BOWDEN_R); chốt PIN ngắn Ø6 rút 6,0 mm, tang S5 pitch r20, pitch cáp r15/r7.5 fleet 0°, ống cột 360/340 overlap 60.
- Mass ước 2372.25 mục tiêu → 2414.73 g FAIL chưa offset; offset tầng1 −38,9 g → 2375.83 g conditional coupon; caster → 28.14/28.28%; spec → 419 dòng {'PARTIAL/DRAFT': 1, 'PASS-SO': 168, 'BLOCKED': 247, 'FAIL': 3}.
- PARTIAL/DRAFT — SIM_UNCALIBRATED; fixture/coupon offset/bench/BTC BLOCKED.

## R4-partial-14-mass-caster-composite-climb-candidate — 25/12/2026 đợt 8 merge mass-caster + composite/climb
- Mass ước 2414,73 FAIL → 2364.73 g coupon-gated chưa cân (−50,0 g offset từng chi tiết); caster 28,14/28,28 → 29.04/29.17%; CG → -4.24/138.83/-24.40 mm.
- Split 62 dòng: 49 thân in composite/climb + 8 MAKE tham chiếu + 5 cáp; 7 coupon leo; layout 152/9 mass làm mới (QA wave7 stale SHELL1/A08/TB1/SUPM3), filament 913.6 g/27.39 giờ ước chưa slicer.
- Spec → 423 dòng {'PARTIAL/DRAFT': 1, 'PASS-SO': 157, 'BLOCKED': 264, 'FAIL': 1}; PARTIAL/DRAFT — SIM_UNCALIBRATED; insert chưa bản vẽ, mating provisional, CP-LATCH giả định, coupon/cân/fixture/BTC BLOCKED.
