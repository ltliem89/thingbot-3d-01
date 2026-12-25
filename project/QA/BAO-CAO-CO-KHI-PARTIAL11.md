# Báo cáo cơ khí ứng viên partial-11 — ThingBot HG-1

**Trạng thái:** `PARTIAL/DRAFT — SIM_UNCALIBRATED`, ứng viên cơ khí để Mỹ/tích hợp xét, **không tự duyệt**, không phải `READY_TO_PRINT`, không phải `READY_TO_COMPETE`, không khẳng định hợp lệ thi.

**Nơi lưu:** `workspace/goals/fanroc-2026-2027-management-web/hidden_files/sprint-5h-25-12-2026/mechanical/`, chưa Drive. Release partial-10 hiện hành không bị ghi đè; ZIP hiện hành vẫn SHA-256 `4c69bb88ff05fc88814c04b9e40cc6d100d3a62db3c24b1951a193dc9f28f90c`.

## 1. Kết luận cơ khí

Ứng viên sửa đúng hai điểm yếu số của partial-10 mà không thêm động cơ/servo, không vượt bao ngang và không thêm khối lượng chết:

- M3 đổi GT2 **36:20 → 48:20**, đai **190 mm**, khoảng cách tâm **60,34 mm**. Tốc độ băng giấy tại 5 V: **0,169 → 0,226 m/s**.
- Dịch cụm điện/công tắc về trước: mạch ThingBot **+6 mm**, receiver PS2 **+15 mm**, công tắc từ sau `z=-118` tới hông trái phía trước `z=48`. Pin giữ nguyên vì mặt trước cell đã sát thanh ngang trước.
- Caster ước: **28,27/28,40% → 28,92/29,05%** ở khay 0/8 bóng.
- Khối lượng ước: **2.373,65 → 2.375,15 g** (+1,50 g), còn dư **24,85 g** so với 2.400 g khi khay trống.
- Bao gập: **290,0 × 454,0 × 290,5 → 290,0 × 454,0 × 290,8 mm**. Bao ngang giữ 290 mm, dưới giới hạn 300 mm.
- Mô hình ứng viên vẫn **288 chi tiết / 170 STL**. Sweep tĩnh và động trong mô hình: **0 giao thoa thật >0,5 mm** sau khi khai báo đúng khớp puly–đai/trục.

Đây là **PASS-SO/PASS mô hình** cho các số trên. Tốc độ có tải, dòng, kẹt, caster thật, độ cứng bracket và hợp lệ luật vẫn **BLOCKED** vì chưa bench/đo kit/sân/Luật V4 gốc.

## 2. Số trước/sau

| Hạng mục | Partial-10 | Ứng viên partial-11 | Đánh giá |
|---|---:|---:|---|
| M3 GT2 | 36:20 = 1,80 | **48:20 = 2,40** | Hệ số 1,333 so với cũ |
| Đai tăng tốc M3 | mô hình ghi L~192, hình học đúng khoảng 184 | **L190** | Đã sửa bất nhất đai cũ |
| Khoảng cách tâm M3 | 63,80 mm | **60,34 mm**, slot 58,9–61,9 | M3 tiến +3,46 mm |
| Trục băng M3 | 149,4 rpm | **199,2 rpm** | Tại TT 83 rpm/5 V |
| Tốc độ băng giấy | 0,169 m/s | **0,226 m/s** | Đạt mục tiêu giấy ~0,22; có tải BLOCKED |
| Nhịp cánh gạt, pitch 64 mm | 2,65 cánh/s; 0,378 s/cánh | **3,53 cánh/s; 0,283 s/cánh** | Thu nhanh hơn, nguy cơ nảy/kẹt tăng |
| Con lăn hút | 106,7 rpm; 0,335 m/s mặt | **142,3 rpm; 0,447 m/s mặt** | Hút nhanh hơn, phải bench nảy bóng |
| Caster khay 0 | 28,27% | **28,92%** | Trong 28,8–29,2% mục tiêu sprint |
| Caster khay 8 | 28,40% | **29,05%** | Trong 28,8–29,2% mục tiêu sprint |
| Khối lượng ước khay 0 | 2.373,65 g | **2.375,15 g** | +1,50 g; dư 24,85 g |
| Khối lượng ước +8 bóng 2,7 g | 2.395,25 g | **2.396,75 g** | Nếu giới hạn tính cả bóng chỉ dư 3,25 g |
| CG ước | -4,94 / 138,34 / -25,62 mm | **-5,10 / 138,42 / -24,60 mm** | CGz tiến +1,03 mm; CGy gần như không đổi |
| Bao gập X×Y×Z | 290,0 × 454,0 × 290,5 mm | **290,0 × 454,0 × 290,8 mm** | Ngang không đổi |
| Bao mở theo bảng thông số | 290,0 × 714,0 × 425,6 mm | **290,0 × 714,0 × 426,0 mm** | Làm tròn/bảng ứng viên |
| Chi tiết/STL | 288 / 170 | **288 / 170** | Thay M3P36 bằng M3P48 |
| Bảng thông số | 381 dòng: PASS-SO 190, FAIL 2, BLOCKED 188, PARTIAL/DRAFT 1 | **381 dòng: PASS-SO 190, BLOCKED 190, PARTIAL/DRAFT 1** | Hai FAIL M3 chuyển BLOCKED bench, không tự PASS thật |
| Sweep tĩnh | 0 giao thoa thật >0,5 mm | **0 giao thoa thật >0,5 mm** | Gập 508 cặp AABB, mở 486 cặp |
| Sweep động | 200 pose/6 demo, 0 thật >0,5 mm | **200 pose/6 demo, 0 thật >0,5 mm** | Vẫn còn tiếp xúc thiết kế/khai báo khớp |

## 3. Chọn cặp M3 và phương án dự phòng

Công thức tự tính lại từ mô hình hiện hành:

- Puly băng 34T, đường kính pitch `34×2/π = 21,645 mm`.
- TT M3 83 rpm tại 5 V.
- Tốc độ băng `v = 83 × tỉ số tăng tốc × π × 21,645 / 60000`.
- Chiều dài đai GT2: `L = 2C + π(D+d)/2 + (D-d)²/(4C)`.

| Cặp | Tỉ số | Hệ số so 36:20 | Tốc độ giấy | Đai/tâm | Góc ôm puly nhỏ | Nhận xét |
|---|---:|---:|---:|---|---:|---|
| 36:20 hiện hành | 1,800 | 1,000 | 0,169 m/s | L184/C63,80 | 170,8°; 9,49 răng | FAIL tốc độ |
| **48:20 chọn chính** | **2,400** | **1,333** | **0,226 m/s** | **L190/C60,34** | **163,0°; 9,06 răng** | Đủ biên trên 0,22, giữ puly bị dẫn 20T |
| 47:20 dự phòng | 2,350 | 1,306 | 0,221 m/s | L186/C58,87 | 163,2°; 9,07 răng | Gần hệ số 1,31 của TK.Pro.12, mô-men thấp hơn |
| 45:19 | 2,368 | 1,316 | 0,223 m/s | L192/C63,46 | 165,0°; 8,71 răng | Puly 19T nhỏ hơn, hub/lỗ trục rủi ro hơn |
| 46:20 | 2,300 | 1,278 | 0,216 m/s | L194/C63,46 | 165,0°; 9,17 răng | Dưới mục tiêu giấy 0,22 |

**Chọn chính 48:20** vì tốc độ giấy 0,226 m/s nằm trong khoảng phương án A 0,211–0,228 m/s của TK.Pro.12, có biên nhỏ cho sụt tốc độ khi có tải, đồng thời giữ puly bị dẫn 20T và số răng ăn khớp khoảng 9,06. Không chọn 49:20/50:20 vì tốc độ 0,231/0,235 m/s tiến gần ngưỡng thận trọng 0,24 m/s và mô-men yêu cầu tăng 36–39%.

**Dự phòng 47:20, đai 186, tâm 58,87 mm** nếu bench 48:20 cho dòng cao, nóng, kẹt lặp hoặc tốc độ có tải không ổn định. Dự phòng cho 0,221 m/s giấy và mô-men yêu cầu thấp hơn khoảng 2,1% so với 48:20; M3 tiến thêm khoảng 1,47 mm so với ứng viên chính nên caster không xấu đi.

## 4. Thông số M3 ứng viên

- Động cơ: giữ TT vàng 1:120 hiện có, thân mô hình 70×22×18 mm, tâm `(-65, 236, -144,54)`.
- Puly chủ động `M3P48`: GT2 48T, đường kính pitch **30,56 mm**, bề rộng mô hình 6 mm, tâm `(-116, 236, -144,54)`, lỗ trục D5, set screw trên mặt phẳng trục và vai chặn. Ước khối lượng puly rỗng/spoke **12 g**, chưa cân.
- Puly bị dẫn giữ `M3P20`: GT2 20T, đường kính pitch **12,73 mm**, tâm `(-116, 236, -84,2)`.
- Đai: GT2 **190 mm**, rộng 6 mm; hai nhánh mô hình tâm `(-116, 246,8, -114,37)` và `(-116, 225,2, -114,37)`, nghiêng ∓8,5°.
- Khoảng cách tâm danh định **60,34 mm**; bracket slot cho phép **58,9–61,9 mm** để căng đai và bù sai số puly/đai. Sau khi căng phải khóa bằng hai vít M3, long đen răng cưa, keo khóa ren và vạch chứng kiến; không để slot tự trượt.
- Bracket `M3BR`: 80×6×20 mm, tâm `(-65, 222, -144,54)`, ước 9,2 g; cửa sổ giảm khối lượng chỉ ngoài boss/lỗ vít. Hai thanh chéo `SUPM3L/R` dịch theo M3 tới `z=-128,54`, ước 4,7 g mỗi thanh.
- Trục ra `M3OUT`: D5, dài mô hình 24 mm, tâm `(-108, 236, -144,54)`. Tai đỡ ngoài `M3SHBR`: 4×44×16 mm, tâm `(-104, 236, -144,54)`, slot đi theo điều chỉnh tâm đai.
- Khe hở mô hình: puly 48T `x=-119..-113`; nếu flange thật OD tối đa 32,5 mm, mép sau khoảng `z=-160,79`, bao sâu khoảng 291,79 mm, vẫn dưới 300 mm. Đỉnh puly khoảng y252,3, vỏ trên y262, hở khoảng 9,7 mm.
- Backlash: truyền đai răng không có backlash bánh răng, nhưng còn khe răng GT2, giãn đai, lỏng set screw và trượt slot. Chưa có số đo thật; không ghi PASS. Bench phải đo độ võng nhánh đai, độ trễ đảo chiều và độ trôi tâm sau rung/chạy.

## 5. Mô-men, dòng và nguy cơ kẹt

Tăng tốc càng cao thì mô-men TT phải cấp càng lớn. Với cùng lực kéo băng `F`, mô-men motor yêu cầu tăng **33,3%** so với 36:20; mô-men khả dụng tại trục băng giảm 25% nếu motor giữ cùng mô-men.

Lực kéo băng chưa đo. Bảng nhạy dưới đây chỉ để thấy rủi ro, không phải số đo:

| Lực kéo băng giả định | Mô-men TT 36:20 | Mô-men TT 48:20 | Nhận xét |
|---:|---:|---:|---|
| 1 N | 0,199 kg·cm | 0,265 kg·cm | Nhẹ |
| 2 N | 0,397 kg·cm | 0,530 kg·cm | Cần đo dòng/sụt áp |
| 3 N | 0,596 kg·cm | 0,795 kg·cm | Gần vùng nặng cho TT |
| 4 N | 0,795 kg·cm | 1,060 kg·cm | Vượt mốc 1,0 kg·cm đã tra, nguy cơ stall/kẹt |

Nếu mốc 1,0 kg·cm là mô-men stall và dòng stall 0,65 A tại 5 V, lực kéo 2–3 N có thể đưa dòng M3 vào vùng khoảng 0,36–0,52 A theo nội suy tuyến tính thô. Đây chỉ là cảnh báo thiết kế; dòng thật, rail ThingBot, sụt áp, reset và nhiệt đều **BLOCKED bench điện**.

Bench M3 bắt buộc ghi: điện áp đầu vào, tốc độ băng không tải/có 8 bóng/pin thấp, dòng trung bình/đỉnh, nhiệt motor, số lần kẹt/trượt đai, thời gian thu 8 bóng và khả năng tự thoát kẹt. Cổng sprint: trung vị có tải ≥0,22 m/s, tối thiểu ≥0,20, P10 ≥0,19; kẹt lặp/cần can thiệp là FAIL.

## 6. Dịch cụm điện để tăng caster

| Cụm | Trước | Ứng viên | Lý do/kiểm tra |
|---|---|---|---|
| Khay/mạch/cọc ThingBot | tâm z -23/-22/-35,-5 | **+6 mm z** | Đóng góp mô-men về trước; sweep động không có giao thoa thật >0,5 mm, nhưng đầu nối/dây/cánh gạt vẫn BLOCKED đo thật |
| Receiver PS2 + shelf/bracket | tâm z78 | **+15 mm z**, bracket x-88 | Shelf z74–112; hở con lăn theo chiều cao khoảng 11,85 mm trong mô hình; anten/dây chưa đo |
| Công tắc nguồn + bracket | `(-75,50,-118)` | **`(-88.5,50,48)`** | Hông trái phía trước, dễ bật; mép x-78,5 hở cánh gạt x-75 khoảng 3,5 mm; hở con lăn z56,5 khoảng 2,5 mm; hở pin z62 khoảng 8 mm |
| Pin 18650/khay | tâm cell z95 | **giữ nguyên** | Mặt trước cell z127,5, thanh ngang trước bắt đầu khoảng z128; dịch +2 mm sẽ chạm/xuyên thanh ngang |
| Cụm M3 | tâm z-148 | **z-144,54** | Đai ngắn hơn, M3 tiến +3,46 mm, hỗ trợ caster |

Kết quả caster mô hình 28,92/29,05% đạt vùng sprint 28,8–29,2%. Tải caster tương đương khay 0 khoảng 686,9 g, trục lái khoảng 1.688,3 g. Tải trục lái giảm nhẹ so với partial-10 nên phải thử tăng tốc/phanh/quay để kiểm tra bám bánh và caster không bị nhấc/kẹt. Số thật vẫn BLOCKED cân 4 điểm, caster quay và dung sai lắp.

## 7. Thu/thả bóng, di chuyển, trọng lượng, dễ điều khiển

- **Thu bóng:** tốc độ băng và con lăn tăng 33,3% trên giấy; nhịp cánh gạt 0,283 s/cánh. Thời gian một vòng băng 512 mm giảm lý thuyết 3,02 → 2,27 s. Đây không phải thời gian thu 8 bóng thật; bóng có thể nảy ở con lăn, kẹt ở stripper hoặc trượt đai.
- **Thả bóng:** không đổi S3 pocket hở 45 mm, máng S1 và preset; ứng viên không làm xấu cơ cấu thả. Đúng một bóng/đúng rãnh vẫn BLOCKED bench.
- **Di chuyển:** caster về gần 29%, CGy gần như giữ nguyên, bao ngang 290 mm. Không đổi bánh lái/caster/track. Cần thử lái thật vì tải caster tăng có thể tăng scrub và giảm bám trục lái.
- **Trọng lượng:** chỉ +1,50 g nhờ puly rỗng, bracket/support giảm vật liệu ngoài đường lực. Không thêm khối lượng chết. Nếu giới hạn 2.400 g tính cả 8 bóng, biên chỉ 3,25 g nên phải cân thật và giữ dự phòng.
- **Dễ điều khiển:** công tắc ra hông trái phía trước, dễ với tay hơn vị trí sau; receiver/mạch tiến về trước nhưng vẫn trong bao. Không đổi macro PS2 trong ứng viên cơ khí này; interlock/failsafe thuộc kiểm tra điện/phần mềm.

## 8. FAIL/BLOCKED còn lại

- **BLOCKED bench M3:** tốc độ có tải/pin thấp, dòng, nhiệt, stall, trượt đai, kẹt bóng, độ bền bracket/slot.
- **BLOCKED đo kit:** mạch ThingBot, receiver, công tắc, TT, puly thật, flange/bore/set screw, dây/đầu nối.
- **BLOCKED caster thật:** cân 4 điểm khay 0/8, lệch trái-phải, caster quay, tăng tốc/phanh/quay/leo.
- **BLOCKED luật:** Luật V4 gốc, phiếu kiểm 24 mục, bao hình/trục đo, puly/đai phụ, công tắc và vị trí receiver có được chấp nhận hay không.
- **BLOCKED chế tạo:** coupon lỗ TT/servo/caster/puly, bố trí mặt in 256 mm, STL đóng kín/hướng in/support và render sáu mặt cho ứng viên. STEP ứng viên đã xuất hai tư thế và mở lại kiểm tra, nhưng chưa phải bằng chứng in/lắp thật.
- **BLOCKED cơ cấu khác:** tời 2:1/endpoints, pawl/khóa leo, S3 một bóng, máng xả, cờ và leo Đất/Nước vẫn cần bench; ứng viên cơ khí này không đóng các mục đó.
- Không còn FAIL số M3/caster/mass/bao ngang trong mô hình ứng viên, nhưng **không được gọi là đạt thật** khi bench/luật còn BLOCKED.

## 9. Một việc gỡ chặn ưu tiên

**Bench cụm M3 48:20 trên bàn với TT/puly/đai thật, đo đồng thời tốc độ băng có tải, dòng, sụt áp và kẹt trong ít nhất 30 lượt thu bóng.** Nếu 48:20 kẹt/dòng cao, chuyển ngay dự phòng 47:20 đai 186; nếu cả hai không đạt, phải giảm ma sát đường bóng hoặc xét lại tỉ số TT theo BTC-08, không tăng tốc thêm.

## 10. File và lệnh kiểm

Thư mục ứng viên:

- Mã sao chép/patch: `work-r4-partial11/build_model.py`, `make_spec.py`, `sweep.py`, `dynamic_sweep.py`, `make_step.py`.
- Patch so với mã partial-10: `partial11-mechanical.patch`.
- Mô hình/bảng/STL/STEP ứng viên: `HG1_R4_RELEASE_CANDIDATE/CAD/model.json`, `CAD/part_map.csv`, `CAD/FULL_R4_STOWED.step`, `CAD/FULL_R4_ACTIVE.step`, `CAD/PARTS/` 170 STEP chi tiết, `BANG-THONG-SO-KY-THUAT.md/.csv`, `PRINT/BOM.csv`, `PRINT/STL/` 170 STL.
- Sweep: `HG1_R4_RELEASE_CANDIDATE/QA/sweep_pairs.csv`, `QA/dynamic_sweep.csv`.
- Kiểm số độc lập: `check_partial11.py`, kết quả `check_partial11.out`.

Lệnh đã chạy trong thư mục ứng viên:

```bash
cd workspace/goals/fanroc-2026-2027-management-web/hidden_files/sprint-5h-25-12-2026/mechanical/work-r4-partial11
python3 build_model.py
python3 make_spec.py
python3 sweep.py
python3 dynamic_sweep.py
python3 make_step.py
python3 validate_step.py ../HG1_R4_RELEASE_CANDIDATE/CAD/FULL_R4_STOWED.step ../HG1_R4_RELEASE_CANDIDATE/CAD/FULL_R4_ACTIVE.step
python3 ../check_partial11.py
```

Kết quả chính: build 288 chi tiết/170 STL, bao gập 290,0×454,0×290,8 mm, khối lượng 2.375,15 g; make_spec 381 dòng, caster 28,92/29,05%; sweep tĩnh exit 0, dynamic exit 0, không giao thoa thật >0,5 mm trong mô hình; STEP gập/mở mỗi file 288 solid đóng, 0 bad shell, 0 missing reference, bao mở 290,0×714,0×425,99 mm. `package.py` không chạy trên release hiện hành để tránh ghi đè; render/ZIP ứng viên thuộc bước tích hợp sau khi Mỹ duyệt hướng.
