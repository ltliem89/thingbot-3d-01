# LUẬT / BOM / PD — SPRINT 5 GIỜ THINGBOT HG-1

**Thời điểm lập:** 25/12/2026, sprint 11:05–16:05.  
**Phạm vi:** agent luật/BOM/tài liệu; chỉ lập ma trận, ánh xạ PD, delta BOM ứng viên, câu hỏi BTC và khung báo cáo. Không gửi BTC/RFQ, không mua, không in thật, không tự duyệt.  
**Nhãn bắt buộc:** `PARTIAL/DRAFT — SIM_UNCALIBRATED`; BOM/RFQ `CHUA_GUI`; hợp lệ thi/mua/in cuối `BLOCKED`.  
**Vị trí:** máy Mỹ, chưa Drive. Đây là hồ sơ làm việc trong sprint, chưa phải bản hiện hành của robot và chưa thay partial-10.

## 1. Kết luận điều hành

- **PASS-SO:** số lượng partial-10 khớp giữa part-map, BOM chi tiết, bảng thông số và STL: 288 chi tiết, 170 chi tiết in/STL, 288 dòng chi tiết trong bảng 381 dòng, khối lượng ước cộng từ part-map/BOM đều 2.373,65 g.
- **FAIL:** M3 partial-10 vẫn 0,169 m/s, chưa đạt tối thiểu 0,20 m/s và mục tiêu sprint trung vị có tải ≥0,22 m/s. Phương án A mới là ứng viên giấy khoảng 0,211–0,228 m/s, chưa bench có tải.
- **BLOCKED:** Luật V4 gốc/phiếu 24 mục, bao mở, điện rail/UBEC/tụ/driver/MG90S, đo kit/sân/xà/rãnh, bench cơ khí/điện, in/lắp nguyên mẫu và hợp lệ thi.
- **Một việc gỡ chặn ưu tiên:** Mỹ/Liêm chốt và gửi BTC một gói duy nhất xin Luật V4 gốc + phiếu 24 mục, ưu tiên trả lời bao gập/mở, tỉ số truyền ngoài/TT, servo được phép và điện/linh kiện ngoài BOM. Trong sprint này agent chỉ soạn câu hỏi, chưa gửi.

## 2. Nguồn đã đọc

1. Kế hoạch sprint: `KE-HOACH-SPRINT-5H-BAN-IN-3D-11H05-16H05-25-12-2026.md`.
2. Sổ PD-01–PD-33/TD-01–TD-13 revision R2: `HG1_R4_RELEASE/PHE-DUYET-TOI-UU-VA-TON-DONG.md`.
3. `HG1_R4_RELEASE/STATUS.md`, `README.md`, `MANIFEST.json`.
4. `HG1_R4_RELEASE/BANG-THONG-SO-KY-THUAT.csv`.
5. `HG1_R4_RELEASE/CAD/part_map.csv`.
6. `HG1_R4_RELEASE/PRINT/BOM.csv` và `PRINT/BOM_R4_36.csv`.
7. Thư mục `HG1_R4_RELEASE/PRINT/STL/` và STEP toàn xe/chi tiết.

Không có Luật V4 gốc trong các nguồn trên; mọi điểm chưa có văn bản đều ghi `BLOCKED`, không suy diễn thành luật.

## 3. Kiểm chéo số lượng partial-10

| Hạng mục | Số kiểm được | Đối chiếu | Kết quả |
|---|---:|---|---|
| Part-map | 288 dòng, 288 ID duy nhất | BOM chi tiết 288 dòng, 288 ID duy nhất; không ID thừa/thiếu hai chiều | PASS-SO |
| Chi tiết in | 170 dòng `custom_print=True` | 170 file STL; tiền tố ID STL khớp đúng 170 ID in | PASS-SO |
| Chi tiết mua/kit/tự chế không in | 118 dòng | 288 − 170 = 118; BOM ghi `buy/kit` 118 | PASS-SO về số lượng, chưa chứng minh mua đúng |
| Bảng thông số | 381 dòng | 288 dòng `CHI_TIET` + 93 dòng toàn xe/khớp/tiếp xúc/điện cơ | PASS-SO |
| Trạng thái bảng thông số | PASS-SO 190, FAIL 2, BLOCKED 188, PARTIAL/DRAFT 1 | Hai FAIL cùng lỗi M3 | FAIL M3; BLOCKED lớn |
| Provisional | 117/288 chi tiết | Part-map và BOM cùng 117 | PASS-SO về khớp số; bằng chứng vẫn BLOCKED |
| Khối lượng ước | 2.373,65 g | Cộng `mass_g_est` part-map = cộng BOM = 2.373,65 g | PASS-SO ước lượng, chưa cân |
| STEP | 170 STEP chi tiết + 2 STEP toàn xe = 172 file | Bảng thông số ghi 288 solid × 2 tư thế | PASS-SO theo khai báo; cần agent CAD kiểm mở lại partial-11 |
| Manifest | 438 file được liệt kê | SHA-256/bytes khớp 438/438; cộng chính `MANIFEST.json` = 439 file thực tế | PASS-SO |
| BOM tóm tắt | 36 dòng | Dòng in ghi qty 170; không phải BOM chi tiết 288 dòng | Chỉ dùng tóm tắt, không thay BOM chi tiết |

### Lệch nhãn/số cũ phải sửa khi ra partial-11

1. `BOM_R4_36.csv` còn ghi M3 0,169 m/s, caster 28,27/28,40%, “phần in/coupon chưa làm”. Đây là số partial-10 và phạm vi cũ; partial-11 phải cập nhật hoặc ghi rõ lịch sử.
2. `README.md` banner đúng partial-10 nhưng phần cấu trúc lịch sử còn ghi `PARTS/51`, 147 solid và quét động BLOCKED. Không dùng các số lịch sử này cho partial-11.
3. Envelope contact lệch nội bộ: STATUS/bảng toàn xe/sổ TD-10 ghi gập 29/mở 28 cặp; dòng tiếp xúc dây/vít trong bảng thông số ghi gập 28/mở 27 cặp. **FAIL nhất quán tài liệu**; agent sweep phải chốt một bộ số và nguồn chạy.
4. Phương án A được báo cáo miệng/văn bản là cặp feed 20:24 → 23:21, nhưng part-map partial-10 hiện có M3 GT2 36:20, jack 20:20 và spur con lăn 20:28, không có cặp 20:24. Vì vậy delta BOM chưa khóa được ID thay thế; phải chờ cơ khí cấp part-map delta nguyên văn. Hệ số giấy (23/21)/(20/24) = 1,314 cho 0,169 × 1,314 ≈ 0,222 m/s, nhưng mô-men lý tưởng tại trục băng giảm còn ×0,761 (−23,9%); sụt tốc độ có tải/sụt áp trên khoảng 9,9% sẽ mất mốc 0,20 m/s.
5. Provisional bị rò nhãn: 8 part bánh/caster `W1,W2,CAST1/2,CSK1/2,CPL1/2` ghi `provisional=False`/PASS-SO nhưng ghi chú nói PROVISIONAL/unmeasured/BLOCKED. Khối lượng provisional chính thức 414,05 g (17,4%); cộng 144 g nhóm này, khối lượng chưa chắc chắn ít nhất 558,05 g (khoảng 23,5%). Thêm 7 part `F01,C01L/R,C02L/R,BOSSL/R` ghi chú BLOCKED coupon nhưng vẫn PASS-SO.
6. `BOM_R4_36.csv` hỏng định dạng máy đọc ở 3/36 dòng do dấu phẩy không quote; BOM tóm tắt không có part ID/khối lượng/provisional và có dòng chồng lấn, không cộng dồn để mua.
7. “288 chi tiết” gồm ít nhất 12 dòng envelope không phải chi tiết rời mua/in được (`CENV1/2`, `FAST1–6`, `WIRE1–4`); `FLAG1/2` ghi preplaced/exempt nhưng vẫn tính khối lượng, bóng Ø40 ×8 không nằm trong 288. Báo cáo partial-11 phải ghi rõ phạm vi khối lượng.

## 4. Ma trận luật cứng đã biết và điểm chờ BTC

Quy ước: `HARD_KNOWN` là giới hạn đã ghi trong kế hoạch/sổ hiện hành; `DESIGN_TARGET` là mục tiêu nội bộ, không gọi là luật; `SNAPSHOT` là số mô hình chờ xác nhận; `BLOCKED_BTC` là chưa được khẳng định.

| Mã | Nội dung | Mức bằng chứng | Áp dụng cho partial-11 | Việc còn chặn |
|---|---|---|---|---|
| L-01 | 1 mạch ThingBot | HARD_KNOWN | Không thêm mạch điều khiển thứ hai | Kích thước/dòng rail/cổng còn đo/bench |
| L-02 | 1 tay cầm PS2 + đầu thu | HARD_KNOWN | Điều khiển chính bằng PS2; mất tín hiệu dừng an toàn là yêu cầu thiết kế | Dự phòng/thay thế khi hỏng chờ BTC |
| L-03 | Đúng 2 viên 18650 | HARD_KNOWN | Không thêm viên thứ ba để tăng dung lượng/CG | Thay pin, pin dự phòng, sạc và trạng thái kiểm tra chờ BTC |
| L-04 | Tối đa 4 TT | HARD_KNOWN | M3 tăng tốc bằng tỉ số/cơ cấu, không thêm motor | Tỉ số TT, sửa hộp số, bánh răng/puly ngoài và dự phòng chờ BTC |
| L-05 | Tối đa 5 servo | HARD_KNOWN | S1–S5 giữ nguyên số lượng | Loại/biến thể servo, MG90S, servo quay liên tục và dự phòng chờ BTC |
| L-06 | Có công tắc nguồn | HARD_KNOWN | Giữ công tắc, mục tiêu thiết kế ≥10 A | Yêu cầu dòng/vị trí/tiếp cận của BTC chưa rõ |
| L-07 | Không đưa MG90S/UBEC/driver/tụ ngoài BOM khi chưa BTC xác nhận | HARD_KNOWN dạng cấm tạm thời | Qty lắp trên xe = 0; chỉ ghi phương án chờ | BTC xác nhận văn bản mới được mở |
| L-08 | Bề ngang thiết kế khoảng 290 mm, không quá 300 mm | DESIGN_TARGET + snapshot | M3/in tách chi tiết không làm tăng ngang vượt 300 mm | Giới hạn luật thật và vật tính vào bao chờ BTC |
| L-09 | Bao gập mô hình 290,0 × 454,0 × 290,5 mm | SNAPSHOT | Chỉ giữ nếu sweep partial-11 không tăng bao | Trục/trạng thái đo/vật tính vào bao chờ BTC |
| L-10 | Bao mở mô hình 290,0 × 714,0 × 425,6 mm | SNAPSHOT/BLOCKED_BTC | Không gọi đạt luật | BTC xác nhận giới hạn từng trục và thời điểm/ vùng mở |
| L-11 | Thu/chứa tối đa 8 bóng, xả đúng rãnh/màu, cắm cờ, leo Đất/Nước | Nhiệm vụ thiết kế đã biết | Tối ưu công suất nhưng không đánh đổi kẹt/can thiệp | Kích thước sân/rãnh/lỗ cờ/xà và tiêu chí tính điểm chờ BTC/đo |
| L-12 | Servo không là phần tử duy nhất giữ tải treo; khóa cơ khí dương | Yêu cầu an toàn/thiết kế | S5 chỉ gạt cam/khóa, pawl/lò xo giữ tải | Bench treo/mất điện/rung và yêu cầu BTC còn chặn |
| L-13 | M3 mục tiêu trung vị có tải ≥0,22 m/s, tối thiểu ≥0,20, P10 ≥0,19 | DESIGN_TARGET | Phương án A phải qua bench mới PASS | Chưa bench; số giấy 0,211–0,228 chưa đủ |
| L-14 | Thu 8 bóng trung vị ≤13 giây, P90 ≤18; kẹt/can thiệp lặp là FAIL | DESIGN_TARGET | Không hạ ngưỡng để nhận phương án A | Chưa nguyên mẫu/log thật |
| L-15 | Caster mục tiêu 29±1%; khối lượng ước ≤2.400 g | DESIGN_TARGET | Chỉnh bằng dịch pin/mạch/giảm vật liệu ngoài đường lực, không đối trọng chết | Cân thật/CG/caster và giới hạn khối lượng luật chờ xác nhận |
| L-16 | Khổ thiết kế in 256 × 256 × 256 mm, coupon và bố trí mặt in trong sprint | Lệnh Liêm/kế hoạch sprint | Được thiết kế bố trí/coupon/tách nối; chưa in thật trong nhiệm vụ này | Vật liệu/profile/máy/support/dung sai thật còn bench/coupon |
| L-17 | Nhãn PARTIAL/DRAFT, SIM_UNCALIBRATED, CHUA_GUI, BLOCKED | Quy tắc hồ sơ nội bộ | Mọi BOM/báo cáo partial-11 giữ nhãn tới khi cổng thật đóng | Không tự nâng READY_TO_PRINT/COMPETE |

## 5. Ánh xạ PD partial-10 → partial-11 ứng viên

Định nghĩa:

- `CARRIED_OVER`: giữ lựa chọn/hình học; bằng chứng cũ không tự nâng cấp.
- `REVISED`: cùng hạng mục nhưng số/vị trí/số lượng/bằng chứng phải cập nhật.
- `SUPERSEDED`: phát biểu/cấu hình cũ bị thay thế.
- `BLOCKED`: không khóa được cho thi/in/vận hành vì thiếu BTC/đo/bench.

| Mã | Trạng thái ứng viên | Lý do delta M3/caster/in 3D | Bằng chứng phải bổ sung |
|---|---|---|---|
| PD-01 | CARRIED_OVER | Chassis 2 bánh Ø65 + 2 caster Ø25 không đổi | Đo hub/bánh/đế caster |
| PD-02 | CARRIED_OVER | Ưu tiên dịch pin/mạch, không dịch bánh/caster | Nếu dịch caster thì chuyển REVISED và rà bao/track |
| PD-03 | CARRIED_OVER có điều kiện | Bao gập chỉ giữ nếu M3/tách in không tăng bao | Bbox/sweep partial-11 |
| PD-04 | BLOCKED | Bao mở chờ BTC xác nhận trục/trạng thái/vật tính vào bao | Luật V4/BTC + bbox mở |
| PD-05 | REVISED | M3, tách/nối in, lightening và dịch cụm điện đổi khối lượng | Bảng khối lượng delta, giữ ước ≤2.400 g |
| PD-06 | REVISED | Dịch pin/mạch và đổi M3 đổi CG | CG tính lại; cân 4 điểm sau nguyên mẫu |
| PD-07 | REVISED | Caster là delta trực tiếp, biên dưới hiện mỏng | Caster khay 0/8 tính lại và cân từng bánh |
| PD-08 | CARRIED_OVER | Giữ 4 TT + 5 servo, không thêm actuator | Bench dòng/mô-men/sụt áp, nhất là M3 nhanh hơn |
| PD-09 | SUPERSEDED ở mệnh đề phạm vi | “Phần in chưa làm/để sau” bị sprint thay bằng thiết kế bố trí/coupon 256 mm | PD-09′ ghi bố trí/coupon; chưa in thật nên chưa READY |
| PD-10 | REVISED | Số part/STL/STEP đổi theo M3 và tách/nối in | Part-map/manifest mới, chứng minh không thiếu |
| PD-11 | REVISED | Sweep cũ không chứng minh hình học mới | Sweep tĩnh/động/envelope mới, chốt lệch 29/28 hay 28/27 |
| PD-12 | REVISED | Test phải thêm M3/caster/in/interlock | Node/validator chạy lại, không dùng 52/52 cũ làm bằng chứng mới |
| PD-13 | CARRIED_OVER | Hub/trục/bạc đạn lái không đổi | Coupon/đo seat và khe hub |
| PD-14 | CARRIED_OVER | Nest TT lái không đổi | Đo TT thật/coupon nest |
| PD-15 | CARRIED_OVER | Bracket/gusset caster giữ, tải phân bổ thay đổi | Rà lực theo caster mới; đo đế/lỗ/tải caster |
| PD-16 | REVISED | Khay pin là biến chỉnh CG/caster | Tọa độ mới, strap/bao/khối lượng |
| PD-17 | REVISED | Cụm mạch/đầu thu/công tắc có thể dịch chỉnh CG | Đo board/receiver, bench rail/dòng |
| PD-18 | SUPERSEDED ở cấu hình tốc độ cũ | M3 0,169 m/s FAIL bị phương án A thay thế; đai/cánh/puly còn lại phải rà theo delta thật | PD-18′ khóa tỉ số/part ID/khối lượng; bench có tải |
| PD-19 | REVISED | Con lăn/jack phải đồng bộ tốc độ/pha với M3 mới | Tỉ số/pha/khe răng và bench hút |
| PD-20 | REVISED | Nhịp cánh/ngón gạt/flap/phễu đổi theo M3 | Đường bóng, strip và giữ 8 bóng bench |
| PD-21 | CARRIED_OVER | Khay bóng giữ hình học | Bench giữ bóng khi lái; tải 8 vào PD-05/06/07 |
| PD-22 | CARRIED_OVER | Máng S1 không thuộc delta chính | Backlash/dòng giữ máng bench |
| PD-23 | CARRIED_OVER | Pocket S3 sáng 45 mm giữ; nhịp cấp bóng nhanh hơn phải thử lại | Bench đúng một bóng ở tốc độ M3 mới |
| PD-24 | CARRIED_OVER | Tay cờ S4 giữ | Backlash/dòng bench |
| PD-25 | CARRIED_OVER | Kẹp cờ S2 giữ | Đo pole, lực kẹp/kéo bench |
| PD-26 | CARRIED_OVER | Cột leo giữ | Trượt/buckling/tải bench |
| PD-27 | CARRIED_OVER | Đầu móc giữ | Đo tiết diện/đường kính xà |
| PD-28 | CARRIED_OVER | Hình học tời 2:1 giữ, nhưng định nghĩa đầu mút/travel/tension phải ghi rõ để kiểm độc lập | Bench tải/nhiệt/dòng/spooling |
| PD-29 | CARRIED_OVER | Ratchet/pawl/S5 chỉ gạt cam giữ | Treo mất điện/rung bench |
| PD-30 | CARRIED_OVER | Phanh hạ giữ | Lực phanh/nhiệt bench |
| PD-31 | CARRIED_OVER | Đường dây/neo khung giữ, đầu mút phải khớp PD-28 | Vật liệu/WLL/spooling/BTC |
| PD-32 | REVISED | Bố trí in/tách nối/hướng in/lightening tác động khung | Coupon, bbox từng chi tiết, support dự kiến, rà đường lực |
| PD-33 | BLOCKED | Preset máng chỉ là snapshot model | Đo rãnh/lỗ cờ/sân và hiệu chuẩn |

**Tổng ánh xạ:** CARRIED_OVER 18, REVISED 11, SUPERSEDED 2, BLOCKED 2.  
Lưu ý: `CARRIED_OVER` không đóng TD đo/bench/BTC đi kèm. PD-09′ và PD-18′ là bản kế nhiệm ứng viên, chưa được Mỹ/Liêm phê duyệt trong hồ sơ này.

## 6. Delta BOM phương án A

Chi tiết máy đọc nằm ở `02-DELTA-BOM-PHUONG-AN-A.csv`. Nguyên tắc:

- Không thêm TT/servo/mạch; phương án A chỉ đổi truyền động thụ động và bracket/trục liên quan.
- Không ghi part ID mới như đã khóa khi cơ khí chưa cấp part-map partial-11.
- Cặp 20:24 → 23:21 chưa khớp ID partial-10 hiện có, nên dòng thay thế ghi `BLOCKED_MAPPING`.
- Mọi dòng mua/RFQ giữ `CHUA_GUI`, `BLOCKED_BUY_FINAL`; dòng in giữ `BLOCKED_PRINT_FINAL` cho in toàn bộ, chỉ thiết kế bố trí/coupon trong sprint.
- Spare ngoài xe không tính vào BOM lắp xe và không tự suy được phép mang/thay.

## 7. Câu hỏi BTC ưu tiên

Chi tiết nằm ở `03-CAU-HOI-BTC-UU-TIEN.md`. Thứ tự gửi đề xuất:

1. Luật V4 gốc + phiếu 24 mục + bao gập/mở.
2. TT/tỉ số truyền ngoài/bánh răng/puly/dự phòng.
3. Servo được phép/MG90S/servo quay liên tục/dự phòng.
4. Điện rail/UBEC/tụ/driver/công tắc/thay pin.
5. Sân/núi/rãnh/lỗ cờ/xà/bóng/cờ và dung sai.
6. Điểm/penalty/Human Player/sự cố/mất PS2.
7. Vật liệu/khối lượng/cạnh sắc/in 3D/cảm biến/điều khiển.

## 8. Khung báo cáo chi tiết cuối sprint

Báo cáo 16:05 phải có tối thiểu các mục sau, mỗi mục ghi PASS/FAIL/BLOCKED và bằng chứng:

1. **Tóm tắt điều hành:** bản hiện hành là partial-10 hay partial-11; một ZIP hay trùng; vị trí lưu; Drive hay chưa; toàn xe hay cụm thử.
2. **Đối chiếu lệnh Liêm từng ý:** tương tác thực tế, luật đã biết, công suất thu/thả, chiến thuật, thu bóng, tốc độ, di chuyển, trọng lượng, mọi tính năng, dễ điều khiển, báo cáo chi tiết.
3. **Số trước/sau:** M3, thu 8 bóng, S3, caster, CG, khối lượng, bao gập/mở, part/STL/STEP/spec/BOM, sweep/test.
4. **Cơ khí/truyền động:** đường lực, đường bóng, khe hở/backlash, điểm kẹt, khóa leo, tời/pawl/phanh, cờ/máng.
5. **Điện/điều khiển:** ThingBot/PS2/pin/công tắc, rail/dòng/sụt áp/reset/failsafe/interlock, macro và dễ lái.
6. **In 3D 256 mm:** bố trí mặt in đủ chi tiết, hướng in, support dự kiến, coupon, thanh dài tự chế, bbox từng chi tiết, hướng lắp.
7. **Luật/BOM:** ma trận luật cứng, điểm chờ BTC, PD mapping, TD còn mở, delta BOM, nhãn CHUA_GUI/BLOCKED.
8. **Kiểm chứng độc lập:** ai/agent nào kiểm, phương pháp, số chạy lại, FAIL bắt được và cách sửa; không tự duyệt.
9. **Ảnh/render:** 6 mặt gập/mở và cụm M3/S3/cờ/tời nếu thay đổi.
10. **Tồn đọng và điều kiện mở lại:** TD-01–TD-13 cập nhật, việc Liêm/BTC/bench/in thử cần làm tiếp.
11. **Quyết định Mỹ phê duyệt:** phương án tối ưu, thông số khóa, nguồn số, phần chưa chứng minh.
12. **Kết luận nhãn:** giữ PARTIAL/DRAFT/SIM_UNCALIBRATED nếu cổng thật chưa đóng; không READY_TO_PRINT/COMPETE khi chưa đủ bằng chứng.

## 9. PASS / FAIL / BLOCKED của nhiệm vụ luật/BOM

- **PASS-SO:** kiểm chéo số lượng partial-10 khớp 288/170/381 và khối lượng cộng khớp; ma trận luật, ánh xạ PD, delta BOM khung và câu hỏi BTC đã lập.
- **FAIL:** M3 partial-10 FAIL tốc độ; tài liệu còn lệch envelope contact 29/28 so với 28/27 và số lịch sử trong README/BOM tóm tắt.
- **BLOCKED:** khóa delta BOM phương án A theo part ID, hợp lệ thi, mua/in cuối, bench và nghiệm thu thật.
- **Một việc gỡ chặn:** cơ khí cấp delta part-map partial-11 nguyên văn cho phương án A (ID cũ/mới, tỉ số, tâm trục, bbox, khối lượng, bracket/trục/đai) để luật/BOM khóa dòng thay thế; song song Mỹ/Liêm gửi BTC gói Luật V4/bao hình/truyền động/điện.
