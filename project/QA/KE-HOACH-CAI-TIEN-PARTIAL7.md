# Kế hoạch thiết kế/cải tiến toàn bộ mục chưa đạt — HG1 R4-partial-7
Ngày lập: 24/12/2026. Nguồn: `QA/AUDIT_PARTIAL7.md/.csv` (33 dòng) + `STATUS.md`. **Đây là kế hoạch, chưa phải kết quả sửa.** Nhãn giữ **PARTIAL/DRAFT — chưa DIGITAL_RELEASE, không READY_TO_PRINT, không READY_TO_COMPETE** cho tới khi từng cổng có bằng chứng thật và QA độc lập ký.
## 1. Nguyên tắc điều hành

- Thứ tự bắt buộc: luật/đo thật → thiết kế cơ cấu thật → coupon/bench cụm → prototype → 20 trận tập. Không in toàn xe trước G2, không mua hàng loạt trước G1.
- Ưu tiên vật lý: đúng nguyên lý/truyền động → khung chắc/vận hành ổn → dòng bóng/điều khiển → nhẹ/ít vật liệu. Bề dày cuốn bóng 1,5 mm, vùng cứng 2 mm, khung/dầm/xà 3 mm; không khoét chân cột/caster/TT/pivot/tời.
- Mọi số dự báo phải thay bằng cân/đo thật. Placeholder không được dùng để 'giảm giấy'. Builder không tự duyệt; TK.Pro.16 thiết kế test, QA độc lập kiểm bằng chứng, Mỹ duyệt cổng, Liêm chốt cổng lớn/phương án chính.
- Stop ngay: pin/dây nóng, reset do stall, tời tuột mất điện, caster/khung nứt, bóng kẹt phải tháo cụm, nguy cơ bị loại luật, P0 cùng nguyên nhân lặp 3 lần, manifest/hash/BOM lệch.
## 2. Ngân sách giảm khối lượng ≥228 g

Baseline 2.627,7 g. Cắt gộp mục tiêu **−431 g**, cộng cơ cấu thật **+79 g** (S2 +12, S3 +10, S5/cóc +12, guide/khóa cột +14, neo/pulley/damper +6, boss/insert +16, idler/tăng đai +9), dự phòng placeholder/cân thật **+60 g** → kế hoạch **≈2.336 g**, biên ~64 g dưới 2.400 g. Nếu chỉ đạt 75% mức cắt vẫn ≈2.384 g. Dự báo cụm >2.380 g phải kích hoạt phương án B (cột carbon nếu BTC cho + bush kim loại + coupon va đập) trước khi in tiếp.

| Hạng mục | Hiện tại → mục tiêu (g) | Δg |
|---|---:|---:|
| FAST ốc/đai ốc | 120→78 | -42 |
| WIRE | 60→38 | -22 |
| Pulley GT2 in PETG/ASA, giữ nhôm S1/S4 | 153→111 | -42 |
| Trục nhôm 7075 + rút ngắn | 81→51 | -30 |
| Hub lái insert + 1 ổ/bên | 72→38 | -34 |
| Caster POM/socket/plate | 104→86 | -18 |
| Ống cột thành0,8 | 204→174 | -30 |
| Móc saddle/roller POM/crossbar | 94→58 | -36 |
| Chân cột socket/gusset | 62→52 | -10 |
| Cờ tay ống/kẹp/cột | 111→83 | -28 |
| Deck1,5+gân/pad3 | 48,6→40 | -8 |
| Vỏ khung+PET | 28→18 | -10 |
| Đáy khay PET0,8 | 32,2→21 | -11 |
| Tấm lưng PET/PETG mỏng | 20,1→14 | -6 |
| Vách hopper1,5 ngoài trụ | 49,2→42 | -7 |
| Máng PET/rail | 26,6→21,6 | -5 |
| Arch PET/gân | 15,2→11,2 | -4 |
| Khung hông web2,4 ngoài băng tải | 110→100 | -10 |
| Xà sau cửa sổ | 32,3→26,3 | -6 |
| Roller foam lõi rỗng | 65→51 | -14 |
| SUP tích hợp in liền | — | -20 |
| Khay pin/TB saddle | 38→29 | -9 |
| Cánh1,2+gân gốc | 32→27 | -5 |
| Tang tời lõi in/flange mỏng | 55→39 | -16 |
| Bỏ đai ghi trùng | — | -8 |
| **Tổng cắt gộp** |  | **−431** |

Cảnh báo: FAST/WIRE/pulley có thể đang ghi cao, nhưng trục thép/bi caster thép thật có thể nặng hơn model. Vì vậy mỗi dòng phải khóa bằng đặc tả vật liệu/kích thước + cân cụm; cờ/pin/dây/ốc tính đủ trong 2.400 g, không dựa miễn trừ BTC.
## 3. CG/tải bánh 21,6/78,4 → 29/71

Nguyên nhân: cụm leo ~629 g ở đuôi, S5 cao/sau, tời và M3 sau; cắt đều không đổi CG. Phương án: S5 xuống cạnh tời (~35,140,−80), tời z −105→−70±5 với pulley dẫn chân cột, cột z→−118 nếu khe cánh ≥3 mm, pin xoay dọc Z tâm z≈95, TB/RX/SW tiến và sang phía nhẹ, S4 hạ y258→150 nếu backlash đai dài đạt, caster z105→90±3. Mục tiêu CG x0±3/y124–128/z−24±2 mm, caster 29±1% ở khay 0 bóng; báo riêng khay 8 bóng. Tải tĩnh tại ~2.350 g: mỗi caster ~0,34 kg, mỗi bánh lái ~0,83 kg. Ballast đầu xe tối đa 30–50 g chỉ là phương án C khi đã dời S5/tời/caster, khối lượng ≤2.330 g mà caster vẫn <27,5%.
## 4. Bảng công việc thực thi (25 gói, phủ AUD-01..33)

| ID | Audit | Ưu tiên/Cổng | Vấn đề → phương án | Mục tiêu/test đạt | Chủ trì → kiểm |
|---|---|---|---|---|---|
| PL-01 | AUD-28/20 | P0/G0 | **Luật/BTC, bao hình 500 vs 850, 24 mục, MG90S/UBEC/tụ/sensor.** Gửi Q01-Q20 một lần; baseline bảo thủ 290x454x290,5; BOM thi không MG90S/UBEC/driver/camera/AI/WiFi/BT; phương án không sensor | Mọi ràng buộc cứng có nguồn/ngày; câu chưa rõ ghi CHƯA RÕ. Test: Đối chiếu checklist trọng tài mô phỏng → 0 mục có thể bị loại chưa có phương án bảo thủ | TK.Pro.10 → QA độc lập |
| PL-02 | AUD-28 | P0/G0 | **Sân/núi/rãnh/lỗ cờ/xà chưa đo.** Phiếu đo 3 lần + ảnh thước; fixture xấu nhất: rãnh lệch cao/thấp, lỗ lệch, xà võng, seam sàn | Kích thước trung bình/min/max/sai số; fixture chỉnh được ± dung sai. Test: Đo lặp 3 lần, 2 người → Sai số ghi rõ; preset S1/S4/móc tính lại từ số đo | TK.Pro.08 → TK.Pro.16 |
| PL-03 | AUD-21 | P0/G1 | **Khối lượng 2627,7g vượt 2400g 227,7g.** Ngân sách cắt gộp -431g, cộng cơ cấu +79g, dự phòng +60g = kế hoạch ~2336g; cân từng cụm, không giảm giấy | Cân thật ≤2400g gồm pin/cờ/dây/ốc; dự báo >2380 kích hoạt phương án B. Test: Cân cụm + cân xe 0/8 bóng → ≤2400g và biên ≥20g | TK.Pro.17 → QA |
| PL-04 | AUD-22/09 | P0/G1-G3 | **CG z-32,2 caster21,6/78,4 chưa 29/71.** S5 xuống (35,140,-80); tời z-105→-70; cột→-118; pin/TB/RX tiến; caster z105→90±3; trim pin/TB ±10 | CG x0±3/y124-128/z-24±2; caster29±1% ở 0 bóng, báo riêng 8 bóng. Test: Cân 4 bánh, quay90, phanh/va bậc → 29±1/71∓1, không trượt/kẹt caster | TK.Pro.12 → TK.Pro.16 |
| PL-05 | AUD-30 | P0/G1-G2 | **S2 kẹp cờ khối bao.** Jaw PETG+TPU rãnh V, lò xo đóng mặc định, over-center, SG90 horn12/link đuôi8, tie-rod parallelogram | Kẹp 25-40N; kéo dọc≥15N; mở khe≥18mm; góc đầu ±3°. Test: 200 chu trình, kéo/rung/mất điện → 0 rơi, trượt<2mm | TK.Pro.12 → QA |
| PL-06 | AUD-30/08 | P0/G1-G2 | **S3 cửa xả double-feed.** Escapement 2 ngón lệch pha cách45mm tại miệng máng + cam trống lost-motion mở cửa cuối; liên động góc S1 | Đúng 1 bóng; ngón R5, slot gia cường. Test: 100 chu trình khay8 → ≥98/100 đúng1, 0 double/kẹt cứng | TK.Pro.12 → TK.Pro.16 |
| PL-07 | AUD-30/12 | P0/G1-G2 | **S5 móc/clutch/cóc tời chưa thật.** Móc latch lò xo thụ động; S5 thấp cạnh tời lái cam 3 trình tự clutch-cóc-phanh; mất điện cóc tự ăn | Ratchet Ø36/18 răng ăn≥2,5mm; giữ 3x tải thiết kế. Test: Treo1,5x robot 10ph mất điện; 50 chu trình → Trượt<2mm, 0 tự nhả/nhảy răng | TK.Pro.12 → QA |
| PL-08 | AUD-31 | P0/G1-G2 | **Guide/khóa cột, racking, móp chốt.** 4 pad POM/PTFE + slider đáy; overlap≥120; chốt lò xo Ø5 bush/doubler 2 vị trí, chỉ thị đỏ/xanh; X-brace nếu lệch>3mm | Khe0,15-0,30/bên; play đỉnh≤2mm; chốt150N/cột. Test: 100 duỗi/thu; kéo150N; ngang20N → Chốt ăn100/100, lệch<3mm, không móp | TK.Pro.15 → TK.Pro.12 |
| PL-09 | AUD-31/12 | P0/G1-G2 | **Neo dây/cáp WLL/tuyến dây.** Dyneema Ø2 đứt≥150N nếu BTC cho hoặc cáp thép1,5; thimble+2 ferrule, pulley dẫn Ø30 guard, tang rãnh 1 lớp ≥3 vòng chết, fleet<2° | Neo làm việc≥36N; mẫu kéo150N không tuột. Test: Kéo mẫu hy sinh; 200 nâng/hạ → 0 tuột/sờn/nhảy rãnh | TK.Pro.12 → QA |
| PL-10 | AUD-29 | P0/G1-G2 | **Đai S1/S4/M4/M3 chưa chuẩn/tensioner.** S1 GT2 L106; S4 L194 hoặc L410 khi hạ S4; M4 L234 rộng9; M3 sửa L184; slot±3-4, idler nhánh chùng, guard | Căng S1 8-12N; đồng phẳng±0,5; võng1-2% nhịp/5N. Test: 1,5x tải làm việc → 0 nhảy răng; góc lặp S1±2/S4±3 | TK.Pro.12 → TK.Pro.17 |
| PL-11 | AUD-32/25 | P0/G1-G2 | **Lỗ ốc/boss/hốc bi/declared joints.** M3 clearance3,4/pilot2,5/boss OD≥9, insert OD≥10; seat625 Ø16-16,1 boss OD≥24 vai+nắp; jig ream 2 má | Mép lỗ≥6, đường lực≥9; khe sau dung sai in. Test: Coupon boss/seat/pulley/flap/guide/jaw → Không tuột/nứt/creep24h quá khe | TK.Pro.15 → QA |
| PL-12 | AUD-14/13 | P0/G0-G2 | **Rail5V servo chưa biết dòng.** Bench tải bước0,5-4A + servo động; sequencing 1 MG996R lớn/lần, ramp góc, hold nhẹ tải/chốt cơ | Rail4,75-5,25V; sụt<4,5V không quá10ms; 0 reset/100 chu trình. Test: Scope/multimeter/nhiệt, pin8,4/7,4/6,4 → Không reset/mất PS2 | TK.Pro.13 → QA |
| PL-13 | AUD-10/11/12/14 | P0/G0-G2 | **Cổng M1-M4 áp/dòng/rpm/nhiệt.** Đo Vpeak/PWM/dòng không tải-tải-stall≤1s/rpm/nhiệt từng cổng; firmware ramp/deadtime/cắt kẹt | Stall trong khả năng cổng/dây; cắt kẹt M3≤1s. Test: Bench TT lái/M3/M4 3 mức pin → Không shutdown/reset/nóng bất thường | TK.Pro.13 → TK.Pro.16 |
| PL-14 | AUD-10/23 | P1/G2-G3 | **Tốc độ lái/quay/caster jam.** Cap theo áp đo; trim 2 TT, slow-align, deadband; caster POM, arch/gusset, skid bảo vệ comb | Tiến≥0,20m/s pin7,4 tải; thẳng2m lệch≤50mm ≥4/5; quay90 lỗi≤5° ≥9/10. Test: 20 lượt thẳng/quay/lùi/seam/bóng chắn → Không kẹt caster/reset; học sinh lái được | TK.Pro.08 → QA |
| PL-15 | AUD-01/02/03/05/06/24 | P0/G2 | **Intake/roller/băng chưa bench.** Rig miệng160; thử gap36/36,5/37/38; comb vát, roller lõi rỗng, tấm lưng/ngón gạt; EVA chỉ thêm nếu bench cần | 100 bóng≥95 vào khay; 0 kẹt cứng/eject/hỏng. Test: 100 bóng nhiều lệch tâm/góc, khay0/4/8 → ≥95/100, dòng/nhiệt M3 ổn | TK.Pro.11 → TK.Pro.16 |
| PL-16 | AUD-07/08 | P0/G2 | **Khay/flap/phễu/discharge.** Flap PET thay nhanh + mép gia cường; phễu/cổng escapement PL-06; preset cam/R1/R2/R3 từ rãnh đo | Giữ8 khi lái/phanh/quay; xả đúng1; đặt rãnh chính≥16/20. Test: 500 flap; 100 xả; 20/rãnh → 0 rơi ngoài ý muốn; ≥98 xả đúng1 | TK.Pro.12 → QA |
| PL-17 | AUD-18/13 | P1/G2 | **S1/S4 torque/backlash/góc.** Giới hạn mô-men trượt S4 0,35Nm; idler/guard; nếu backlash>3° giữ S4 cao đai L194 | S1 lặp±2°, S4±3°, servo<70% stall thường. Test: 20 cắm cờ, 100 preset máng → Cờ≥18/20, không cong cán | TK.Pro.12 → QA |
| PL-18 | AUD-09/22 | P0/G0-G2 | **Caster/bánh định mức/đế/hub.** Đo kit; caster POM Ø25 socket/plate tích hợp thử≥5kg/bên; hub insert nhôm 1 ổ625/bên | Mỗi caster tĩnh~0,34kg, hệ số thử≥5kg; 4 điểm tiếp sàn. Test: Tải tĩnh/động, seam, quay tại chỗ → Không treo/kẹt/gãy, arch khe≥2mm sau võng | TK.Pro.15 → QA |
| PL-19 | AUD-15/16/17/18/19/04 | P1/G1-G3 | **Khung/deck/má/máng độ cứng, cong vênh.** Giữ 1,5 cuốn bóng/2 cứng/3 khung-dầm; pad3 điểm tải, flange/vành/gân; lap-joint nếu quá bàn in | Xoắn10Nm<1,5°; deck50N võng<1mm; má20N võng<0,5mm. Test: Coupon + khung thật + rơi50mm → Không nứt/lệch trục/đai lệch>0,5 | TK.Pro.15 → TK.Pro.16 |
| PL-20 | AUD-25/20 | P0/G1-G3 | **Khe dây/vít/connector/envelope.** Mô hình envelope vít/connector/bán kính uốn; chắn dây vùng đai/cánh/roller; grommet cạnh sắc | Dây-cạnh≥2mm hoặc ống luồn; bao gồm dây/ốc trong giới hạn. Test: Gập-mở20, chạy hết hành trình, khung kiểm bao → 0 cọ/kẹp/căng/vượt bao | TK.Pro.13 → QA |
| PL-21 | AUD-26 | P1/G2-G5 | **Physics solver/timestep/SIM_UNCALIBRATED.** Chốt solver, CCD/substep cho cánh1,5; hội tụ dt/2/dt/4; calibration bóng/PET/EVA/foam/sàn | Thời gian bóng ±15%; phân loại nuốt/kẹt/bật đúng đa số ca biên. Test: Test xuyên thấu + bench B4/B5 đối chiếu → Gỡ SIM_UNCALIBRATED chỉ khi có bảng hiệu chỉnh | TK.Pro.14 → QA |
| PL-22 | AUD-13/30 | P0/G1-G2 | **State machine/interlock/PS2 failsafe.** BOOT_SAFE-IDLE-DRIVE/INTAKE-SCORE-FLAG-CLIMB-FAULT; interlock S3/S2/S5/tời/lái; timeout servo; log | Mất PS2 dừng≤0,5s; nối lại cần neutral; 0 tự chạy lại. Test: 20 lần tắt tay/rút RX/reset ESP32 → 20/20 an toàn, không mở S3/nhả S2/tụt cột | TK.Pro.14 → QA |
| PL-23 | AUD-27/32/33 | P1/G1-G4 | **CAD analytic/dung sai/tài liệu.** Giữ faceted ghi rõ tới khi CAD kernel; parameters lock, part_map/BOM/manifest đồng bộ; bản cũ SUPERSEDED | Mọi trục có motor/trục/ổ/khóa dọc; hash khớp. Test: QA mở STEP/STL/GLB/viewer độc lập → 0 stale, 0 khối bao chức năng | Builder → QA |
| PL-24 | AUD-21/22 | P1/G3-G4 | **Prototype tích hợp, sửa nhanh/phụ tùng.** In/lắp P1 sau G2; ghi giờ in/mass cụm/lỗi; phụ tùng caster/đai/PET/flap/cánh/cáp/servo | Chuỗi nhiệm vụ fixture đạt; thay cụm có quy trình đo giờ. Test: Sáu mặt, bao/mass/CG/dòng/nhiệt → MATCH_CANDIDATE khi QA ký | Builder → QA |
| PL-25 | AUD-01..33 | P0/G5 | **20 trận tập.** 5+5+10; ghi manifest/pin/driver/điểm/kẹt/reset/sửa/nguyên nhân; 5 cuối đóng băng | ≥18/20 không DNF robot; 0 vi phạm luật; P0 lặp3 quay G4. Test: 20 trận180s +5s ổn định → MATCH_RELEASE chỉ sau G5/G6 | TK.Pro.08 → TK.Pro.16+QA |

Chi tiết nguyên nhân/phụ thuộc/lịch từng gói nằm trong `KE-HOACH-CAI-TIEN-PARTIAL7.csv` cùng thư mục.
## 5. Cổng kiểm chứng G0–G6

| Cổng | Nội dung | Qua khi | Không qua khi |
|---|---|---|---|
| G0 Đề/luật/kit | BTC Q01–Q20, đo sân/kit, baseline bất biến, máy in/vật liệu/ngân sách | Bảng ràng buộc có nguồn; giả định bảo thủ rõ | Bao hình/mass/servo/pin có thể bị loại |
| G1 Thiết kế chi tiết | S2/S3/S5/cóc/guide/neo/đai/lỗ-boss/điện/CG-mass | 0 khối bao chức năng; quét 0 giao thoa thật; mọi trục có ổ/khóa dọc | Còn cơ cấu provisional trong đường thi |
| G2 Coupon/bench cụm | Coupon khớp, rig bóng, điện, tời/cột, caster | Ngưỡng PL-05..22 đạt bằng dữ liệu thô/video | Kẹt tháo cụm, reset, tuột mất điện, đai/caster lỗi lặp |
| G3 Prototype P1 | In/lắp 1 xe, chạy từng nhiệm vụ, học sinh lái | Chuỗi fixture đạt, bao/mass/CG/dòng ghi thật | Lỗi an toàn/luật |
| G4 Ứng viên thi | Sửa theo dữ liệu G3, phụ tùng, sáu mặt | BOM/manifest khớp xe, hồi quy đạt | Thay đổi không nguyên nhân/test |
| G5 20 trận tập | 5+5+10, 5 cuối đóng băng | ≥18/20 không DNF robot, 0 vi phạm luật | P0 lặp 3 lần chưa sửa gốc |
| G6 Đóng băng thi | Kiểm như trọng tài, đóng gói/dự phòng | Checklist + manifest giấy + phụ tùng đủ | Sửa cơ khí/điện mới trong tuần thi |

## 6. Lịch tới prototype và 20 trận tập (mốc thi 27/02/2027)

| Tuần | Thời gian | Cổng | Bàn giao |
|---|---|---|---|
| W0 | 24–27/12/2026 | G0 sprint | Câu hỏi BTC, phiếu đo kit/sân, RACI |
| W1 | 28/12/2026–03/01/2027 | G0 đóng/G1 | Bảng luật, S2/S3/S5/tời/điện/đai/CG-mass |
| W2 | 04–10/01/2027 | G1 đóng/G2 | Coupon, rig bóng, bench điện/tời/caster |
| W3 | 11–17/01/2027 | G3 | Prototype P1, chạy từng nhiệm vụ |
| W4 | 18–24/01/2027 | G3 sửa | Tích hợp, mass/CG/caster, học sinh lái |
| W5 | 25–31/01/2027 | G4 | Ứng viên thi, phụ tùng, fixture, sáu mặt |
| W6 | 01–07/02/2027 | G5a | Trận 1–5 |
| W7 | 08–14/02/2027 | G5b | Trận 6–15, driver/sửa nhanh |
| W8 | 15–21/02/2027 | G5c | Trận 16–20 cấu hình đóng băng |
| W9 | 22–27/02/2027 | G6 | Kiểm tra, đóng gói, thi 27/02 |

Lịch nghỉ Tết/lịch học sinh cần Liêm chốt và chèn đệm; không lấy tuần thi để thử cơ cấu mới. Sau 10/01 chưa qua G2 bóng/điện/tời thì cắt tính năng phụ. Sau 24/01 prototype chưa chạy chuỗi nhiệm vụ thì ưu tiên lái+bóng an toàn; leo/cờ chỉ giữ nếu bench riêng đạt. Sau 14/02 còn P0 thì đóng băng phương án an toàn.

## 7. Phân công 10 muse + builder/QA

| Vai | Trách nhiệm | Bàn giao |
|---|---|---|
| Mỹ điều phối | Ưu tiên/cổng/xung đột, duyệt các con, báo Liêm | Quyết định cổng, nhật ký thay đổi |
| TK.Pro.08 Người dùng/hiện trường | Driver học sinh, PS2, sửa nhanh, đo sân | Kịch bản lái, phiếu trận tập |
| TK.Pro.09 Đối thủ/benchmark | Caster/omni/Mecanum, cơ cấu bóng/cờ/leo sẵn có | Benchmark cùng điều kiện |
| TK.Pro.10 Luật/an toàn | BTC Q01–Q20, checklist trọng tài, pin/cạnh sắc | Sổ luật |
| TK.Pro.11 Ý tưởng/kiểu dáng | Phương án dự phòng S2/S3/S5, giảm mass/bố cục | 3 họ phương án + phép thử bác bỏ rẻ |
| TK.Pro.12 Cơ khí/truyền động | S2/S3/S5, tời/cột, đai, trục/ổ, CG | Tính toán + yêu cầu CAD |
| TK.Pro.13 Điện/nguồn | Rail, TT/servo, pin, sụt áp/stall/reset | Sơ đồ điện + bảng dòng |
| TK.Pro.14 Phần mềm/sim | PS2, interlock/failsafe, solver/hiệu chỉnh, log | Control map + test logic |
| TK.Pro.15 Vật liệu/chế tạo | Coupon, in/mica/PET/EVA, dung sai/cong vênh | Coupon report + quy trình lắp |
| TK.Pro.16 Kiểm thử/đội đỏ | Test design, FMEA, nguyên nhân gốc | Test plan + khuyến nghị cổng |
| TK.Pro.17 BOM/tài liệu | BOM/manifest/phiên bản/phụ tùng/chi phí | Gói đóng băng |
| Builder | CAD/model/STL/viewer theo change request | File ứng viên + changelog |
| QA độc lập | Mở file xuất, sáu mặt, đối chiếu xe/BOM/manifest, quyền chặn cổng | Đạt/chưa/chưa đủ bằng chứng |

## 8. Việc cần Liêm/BTC/dữ kiện thật

1. Gửi BTC Q01–Q20: bao hình 500/850 và cách đo dây/cờ; giới hạn mass; servo MG90S; TT/bánh/caster; pin/UBEC/tụ/driver/sensor; vật liệu carbon/Dyneema; cờ/bóng/Human Player; rãnh/xà/hệ số leo; va chạm/sửa trong trận; 24 mục kiểm tra.
2. Tiếp cận sân/núi/xà để đo hoặc chốt dựng fixture; bóng/cán cờ thật để cân/đo.
3. Chốt khổ máy in, vật liệu, laser mica, ngân sách/phụ tùng, lịch học sinh lái tập và đệm nghỉ Tết.
4. Kit thật để bench rail/cổng motor/caster/bánh; không có số đo thì các mục PL-12/13/18 giữ BLOCKED.

## 9. Định nghĩa hoàn thành kế hoạch này

Kế hoạch chỉ hoàn thành khi từng PL có: file/thiết kế ứng viên, dữ liệu test thô, kết quả đạt/chưa, QA độc lập kiểm, manifest cập nhật và nhãn trạng thái đúng. Chưa qua G2 không in toàn xe; chưa qua G5/G6 không gọi READY_TO_COMPETE.


## Trang thai partial-8 (NHIEMVU=6, dem 24/12/2026)
Chi tiet tung PL: QA/PL-STATUS-PARTIAL8.csv. Tom tat: PL-22/23 PASS-SO; PL-03/04 FAIL (mass2383.8g bien16.2g, caster27.7% chua29+-1); 21 PL con lai BLOCKED bench/BTC/do that. Con4/6/7 chua ket qua BLOCKED cho. Nhan PARTIAL/DRAFT.
