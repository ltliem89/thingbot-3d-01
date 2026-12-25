# README — R4-partial-15-insert-offset-candidate

> **MỘT BẢN HIỆN HÀNH ỨNG VIÊN: R4-partial-15-insert-offset-candidate** — 307 chi tiết, 164 STL in + 27 STL MAKE tham chiếu + 4 STL thanh dài SELF_MAKE_LONG + 26 coupon STL + 81 STL insert tham chiếu + 33 DXF, STEP toàn xe 307 solid ×2, mass ước 2364.73 g **coupon-gated chưa cân** (chưa offset 2414,73 g FAIL 2400), CG -4.24/138.83/-24.40 mm, caster ước 29.04%/29.17%, layout print-only 160 vị trí/10 mặt 256 mm filament ước 970.5 g/29.18 giờ chưa slicer, M3 48:20 giấy 0,226 m/s, M4 climb-v3.1 24:72 dual-spool, TRAVERSE/Nước khóa cứng leo Đất, spec 427 dòng {'PARTIAL/DRAFT': 1, 'PASS-SO': 158, 'BLOCKED': 267, 'FAIL': 1}. Insert đã có bản vẽ nhưng lỗ mating provisional; 5 FAIL gốc offset chỉ đóng khi coupon đạt; C03 BLOCKED-cấu thành. Nhãn PARTIAL/DRAFT — SIM_UNCALIBRATED; chưa READY_TO_PRINT/COMPETE/hợp lệ thi; coupon/cân/fixture/bench/Luật V4/đo kit-sân BLOCKED. Release partial-10/12/13/14 không bị ghi đè; bản này chưa Drive.

> **Gói cuối sprint 5 giờ 25/12/2026:** báo cáo chi tiết ở `QA/BAO-CAO-CHI-TIET-CUOI-SPRINT-5H-25-12-2026.md`, hướng dẫn lắp ráp ở `PRINT/HUONG-DAN-LAP-RAP-PARTIAL15.md`. Số partial-15 ở banner trên không đổi.

---




## LỊCH SỬ — partial-11 (ĐÃ BỊ THAY THẾ bởi partial-15 ở banner đầu file; số liệu dưới đây là số cũ, KHÔNG dùng cho bản hiện hành)

### HG1 R4 PARTIAL-11 STAGING — ThingBot HG-1 FANROC (lịch sử)

> **LỊCH SỬ — ĐÃ BỊ THAY THẾ: R4-partial-11-staging-sprint5h-25-12-2026** (không phải bản hiện hành; bản hiện hành duy nhất là partial-15 ở đầu file) — 288 chi tiết, 170 STL, bao gập X×Y×Z = 290,0×454,0×290,8 mm, bao mở 290,0×714,0×426,0 mm (X ngang, Y cao, Z sâu), khối lượng ước 2.375,15 g, CG ước −5,10/138,42/−24,60 mm, caster ước 28,92% khay 0 / 29,05% khay 8, M3 GT2 48:20 đai 190 tâm 60,34 tốc độ băng giấy 0,226 m/s (bench BLOCKED), bảng 381 dòng PASS-SO 190/BLOCKED 190/PARTIAL-DRAFT 1. Bố trí in 10 mặt/143 vị trí + 10 coupon STL/2 mặt coupon 256 mm đã lập; 67/67 STL in hộp đặc nghiêm ngặt đã thay bằng STL chế tạo thật (channel/lỗ/slot/profile, lỗ mating PROVISIONAL), còn 34 hộp đặc composite tầng B + 21 tự chế/envelope chưa phát hành in nên **chưa READY_TO_PRINT**. Điều khiển PS2 v2: sơ đồ 1 trang + logic/test 15/15, baseline SIM 52/52 (tổng 67/67 số); TRAVERSE/Nước khóa cứng, kế hoạch leo Đất. Nhãn PARTIAL/DRAFT — SIM_UNCALIBRATED; không READY_TO_PRINT/COMPETE, không khẳng định hợp lệ thi. Release partial-10 không bị ghi đè; staging này chưa Drive.


Bản số R4 dựng đêm 24→25/12/2026 theo lộ trình HG1_R4_MULE_ROADMAP_DOD.md (Liêm chốt R4 hướng chính).
**Trạng thái: R4 PARTIAL/DRAFT (bản số, chưa DIGITAL_RELEASE) — SIM_UNCALIBRATED. Không READY_TO_PRINT, không READY_TO_COMPETE.**
Phần chưa đo thật gắn PROVISIONAL/BLOCKED, xem QA/release_report.md.

## Chạy viewer 3D tương tác
Cần phục vụ qua HTTP local (module JS + fetch model.json):
```
cd HG1_R4_RELEASE/VIEW/viewer
python3 -m http.server 8765
# mở http://localhost:8765/
```
Viewer: xoay/phóng/lia chuột, preset Top/Front/Side/Iso, ẩn/hiện vỏ+sân, bao hình, exploded,
bấm chi tiết xem thông số, HUD actuator/vị trí/vận tốc/điểm, bàn phím W/S/A/D/R/1-4/Space/F/C,
Gamepad PS2 (cần trái, R1, ○), 6 nút demo bắt buộc, play/pause/reset.
Three.js r160 đóng gói sẵn trong viewer/vendor/ (MIT), không cần mạng.

## Chạy kiểm thử tự động
```
node HG1_R4_RELEASE/SIM/tests/run_tests.mjs
```

## Cấu trúc (mô tả lịch sử bên dưới; số hiện hành ở banner đầu file)
- CAD/ model.json + part_map.csv (STEP faceted B-rep FULL_R4_STOWED/ACTIVE + PARTS/51, kiểm mở lại 147 solid vỏ kín; quét giao thoa tĩnh gập+mở 0 cặp thật >0,5 mm, quét động còn BLOCKED)
- PRINT/ STL từng chi tiết tự chế (mm, kín), BOM.csv, DRAWINGS/, ASSEMBLY.md
- VIEW/ FULL_R4.glb (mét, rộng 0,29 m), viewer/, demo_evidence/
- SIM/ parameters.json, tests/, scene/, logs/
- CONTROL/ ps2_mapping, state_machine, wiring, firmware giả mã, pinmap BLOCKED
- QA/ rule/lock/clearance, measurements, test_matrix_results, release_report

Tọa độ mm: X ngang, Y cao, Z sâu. Gập X×Y×Z=290×454×290,5 mm, mở 290×714×425,6 mm, CG ước x−4,9/y138,3/z−25,6 mm.
Không push/deploy repo gốc. G6 chế tạo thật là giai đoạn sau khi đo kit/sân.

## R4-partial-10-co-khi-sua-fail — sang 25/12/2026 sprint han09:40
- Chi thiet ke 3D, phan in chua lam; kho256x256x256 chi ghi thong so. Chua tu duyet, cho My/Liem ra soat.
- Sua FAIL1 toi: CAB1/CAB2 song song -> tang -> puly DONG GPUL1 D30 tren cot (MPULBRL/R+MPULPIN) -> neo chet khung ANCH1/FANCHBR, 2 nhanh chiu tai x-2/x+2 = 2:1 THAT.
- Sua FAIL2 S3: tam ngon s36/s81 khe sang39 -> s36/s87 tam51 khe sang45 cho bong D40.
- Sua FAIL3: truc/bracket/khop explicit S1/S3/S4/S5/M3/M4/jack hut/bat canh bang PADCL1-8/tai chot moc-pawl/link phanh.
- Bao gap290x454x290.5, mo290x714x425.6, mass2373.65g uoc bien26.35g, CG-4.9/138.3/-25.6, caster28.27% tray0/28.40% tray8.
- 288 chi tiet/170 STL/STEP288, quet tinh gap504/mo482 + dong200 pose/6 demo 0 giao thoa that, Node52/52, BANG-THONG-SO-KY-THUAT 381 dong.
- Van PARTIAL/DRAFT SIM_UNCALIBRATED, bench/BTC/san BLOCKED, khong READY_TO_PRINT/COMPETE.

## R4-partial-11 staging — sprint 5 giờ 25/12/2026
- M3 36:20 -> 48:20, đai 190, tâm 60,34, slot 58,9–61,9; tốc độ giấy 0,226 m/s, bench tải/dòng/kẹt BLOCKED; dự phòng 47:20 đai 186.
- Caster shift: mạch +6 mm, receiver +15 mm, công tắc hông trái trước; caster ước 28,92/29,05%, cân thật BLOCKED.
- PRINT/BED_LAYOUT_256.md/.csv, COUPON_PLAN.md, LONG_PARTS_SELF_MAKE.csv, BOM_DELTA_PARTIAL11.csv, CLASSIFICATION_288.csv.
- part_map thêm source/manufacturing_route/stl_path/step_path/bed_id/hướng/support. Route: BUY_KIT=53, FASTENER=6, PRINT_256=103, PRINT_256_CONDITIONAL_COMPOSITE=40, REFERENCE_ONLY=24, SELF_MAKE=57, SELF_MAKE_LONG=5.

## Đợt 3 tích hợp cuối — manufacturing + control-v2
- PRINT/STL: 67 STL chế tạo đợt 2 thay bản hộp đặc tương ứng (một bản hiện hành, IMPROVED_PARTS_MANIFEST.csv); PRINT/COUPONS/ 10 coupon STL + COUPON_MANIFEST/PLATE_LAYOUT; CP-CAS BLOCKED chờ đo đế caster.
- PRINT/CLASSIFICATION_288.csv: PRINT 103 / MAKE 102 (62 tự chế + 40 composite chưa tách) / BUY-KIT 53 / ENVELOPE 30; COMPOSITE_SPLIT_PLAN 41 dòng; bed layout 143/143, 10 mặt, 0 overlap, ước 856,7 g / 24,19 giờ một máy (chưa in hỏng/slicer).
- CONTROL/SO-DO-DIEU-KHIEN-1-TRANG.md + control_logic.mjs + tests 15/15; SIM baseline 52/52. FAIL cơ cấu: vươn cột/nhả chốt cột/chốt móc/TRAVERSE chưa có chấp hành.


## Đợt 4 sửa lỗi QA cuối (25/12/2026)
- Coupon 10/10 sửa mesh: degenerate/boundary/non-manifold = 0 (union khối chạm nhau; CP-THIN dựng lại primitive). Component còn lại là mẫu thử tách nhau.
- Lệnh in tách print-only 103 chi tiết/9 mặt (`PRINT/BED_LAYOUT_256.csv`); 40 tier B chỉ ở layout envelope 143 chưa phát hành.
- 5 thanh dài >256 đưa khỏi `PRINT/STL` sang `PRINT/SELF_MAKE_LONG/` (165 STL in + 5 tham chiếu tự chế).
- Tài liệu điều khiển đồng bộ: không Pause thi đấu, M3 48:20/0,226 m/s giấy.
- Chốt định nghĩa cân bóng/caster tray8: xem STATUS + bảng thông số (BTC-15 BLOCKED).


## QA độc lập climb-v2 — FAIL cứng, chưa hoàn chỉnh
Đọc `QA/QA-DOC-LAP-CLIMB-V2.md`. FAIL: (1) hành trình PIN cần rút ≥23 mm, S5 chỉ kéo 6,54 mm @−25°/13,09 mm @−50°; (2) pitch radius cáp chưa chốt, lệch đồng bộ −23,6 mm/duỗi nếu r là đáy rãnh, fleet angle 4,57°; (3) sweep 0 REVIEW giả tạo; (4) mass 2.372,25 g chỉ khi đạt 48,9 g mục tiêu giảm, không đạt 2.421,15 g vượt 2.400; (5) cửa sổ cờ→móc 18 s chưa chốt thời điểm duỗi; (6) control đã đồng bộ ghi FAIL này, C07 provisional đã sửa True. Giữ PARTIAL/DRAFT — SIM_UNCALIBRATED, không gọi climb hoàn chỉnh/READY. Chưa có climb-v3 sửa trong gói này.
