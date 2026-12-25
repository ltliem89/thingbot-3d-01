# PHÊ DUYỆT TỐI ƯU VÀ TỒN ĐỌNG — ThingBot HG-1 R4-partial-12-climb-v2-candidate (sprint 5 giờ, đợt 5 merge climb-v2)

> **Đợt 4 (25/12/2026):** PD-18/TD-04 hàng cũ 36:20/0,169 đã bị R3 thay thế (48:20 đai 190, giấy 0,226 m/s); TD-04 chỉ đóng khi bench tải đạt. Định nghĩa cân: xem STATUS mục cân bóng/caster tray8.

> Ngày phê duyệt: 25/12/2026, 09:08 (Asia/Ho_Chi_Minh).  
> Căn cứ: Liêm ủy quyền cho Mỹ xem xét phương án tối ưu thì phê duyệt, ghi rõ thông số kỹ thuật để cải tiến về sau; hạng mục quá khó thì ghi nhận giải sau, không chờ làm chậm nhiệm vụ.  
> Phạm vi: **chỉ thiết kế phần 3D/mẫu số R4-partial-10 và các lựa chọn thiết kế dưới đây**. Partial-10 là bản sửa FAIL cơ khí của partial-9, chưa tự duyệt; Mỹ/Liêm rà soát rồi mới phê duyệt revision này. Liêm nhắc lại 09:14 25/12/2026: phần in chưa làm. Không bố trí mặt in, không coupon, không chia/tối ưu chi tiết cho in và không thuê in trong đợt này; khổ 256 × 256 × 256 mm chỉ là thông số ghi nhận. Đây không phải phê duyệt hợp lệ thi, không READY_TO_PRINT, không READY_TO_COMPETE, chưa DIGITAL_RELEASE. Nhãn hiện hành vẫn **PARTIAL/DRAFT — SIM_UNCALIBRATED**.  
> Nguồn thông số gốc: `BANG-THONG-SO-KY-THUAT.md` và `.csv` cùng thư mục; trạng thái kiểm định lịch sử partial-9: `QA/PL-STATUS-PARTIAL9.csv`; số hiện hành partial-10 ở STATUS/bảng 381 dòng.  
> SHA-256 bản partial-10: bảng MD `4ac648015708e3982bf40f19e276ab60bf71116776cc136f29096853635f1879`; bảng CSV `41d6c74517899041cbe78dfb84ee80a82e9752f361aaf08ff1e2858ae36b4654`; PL partial-9 lịch sử `41fda7d0768e7f454b9655621e4c70d0583600fb9b2bfa682bc2b24836b5c222`; hash ZIP ghi trong báo cáo chốt sau đóng gói để tránh tự tham chiếu.  
> Revision sổ R1, 25/12/2026: bổ sung định nghĩa trục X ngang/Y cao/Z sâu cho PD-03/PD-04, khóa phạm vi chỉ thiết kế 3D/phần in chưa làm theo Liêm 09:14, và làm rõ PASS-SO/PD không phải nghiệm thu thật.
> Revision sổ R2, 25/12/2026 sprint hạn 09:40: sửa 3 FAIL cơ khí partial-9 — (1) tời CAB1/CAB2 song song chưa phải 2:1 thật → tang → puly động GPUL1 trên cột → neo chết khung ANCH1/FANCHBR; (2) pocket S3 khe sáng có thể 39 mm < bóng Ø40 → tâm ngón s36/s87 = 51 mm, khe sáng 45 mm; (3) bổ sung trục/bracket/khớp S1/S3/S4/S5/M3/M4/jack hút/bắt cánh băng/tai chốt móc-pawl/link phanh. Số đổi: 237→288 chi tiết, 143→170 STL, khối lượng ước 2.361,9→2.373,65 g, CG −4,7/134,7/−24,5→−4,9/138,3/−25,6 mm, caster 29,01/29,14%→28,27/28,40%, Node 51/51→52/52, bảng thông số 320→381 dòng. Bao gập/mở không đổi. Chưa tự duyệt R2; bench/BTC/sân vẫn BLOCKED.  
> Vị trí lưu: máy Mỹ, chưa Drive. Một bản sổ hiện hành; khi sửa phải ghi revision, lý do, số trước/sau và kiểm chứng.

> Revision sổ R3, 25/12/2026 sprint 5 giờ (hạn 16:05): Mỹ phê duyệt **số mẫu số partial-11** theo ủy quyền Liêm 09:08 — M3 GT2 **48:20**, đai **190 mm**, tâm **60,34 mm**, slot **58,9–61,9 mm**, tốc độ băng giấy **0,226 m/s tại 5 V**; caster shift mạch **+6 mm**, receiver **+15 mm**, công tắc **(-88.5, 50, 48)**; caster ước **28,92/29,05%**, mass ước **2.375,15 g**, CG **−5,10/138,42/−24,60 mm**, bao gập **290×454×290,8 mm**. Phê duyệt này chỉ khóa lựa chọn/số thiết kế số để tích hợp và bench; **không** phê duyệt hợp lệ thi, READY_TO_PRINT hay READY_TO_COMPETE. Bench M3/caster/điện, Luật V4/BTC, đo kit/sân, coupon/in/lắp vẫn BLOCKED. Lệnh sprint 11:05 mở thiết kế bố trí in/coupon 256 mm, thay giữ in 09:14 ở phạm vi thiết kế; in thật vẫn chờ coupon/đo/slicer. Dự phòng M3 47:20 đai 186 tâm 58,87 (0,221 m/s giấy) chỉ mở khi bench 48:20 FAIL.
> Ánh xạ PD R3: PD-05 mass -> 2.375,15 g; PD-06 CG -> −5,10/138,42/−24,60; PD-07 caster -> 28,92/29,05%; PD-09 khổ 256 + bed layout/coupon plan envelope (chưa in); PD-17 vị trí mạch/receiver/công tắc theo caster shift; PD-18 M3 -> 48:20 đai190 (FAIL tốc độ cũ đóng ở mức giấy, bench BLOCKED). PD còn lại giữ lựa chọn số partial-10, không tự chuyển thành nghiệm thu thật; PD-04 bao mở và PD-33 preset máng vẫn BLOCKED BTC/sân. TD-04 cập nhật: giấy 0,226, điều kiện đóng là bench tải/pin thấp đạt trung vị ≥0,22/tối thiểu ≥0,20/P10 ≥0,19 không kẹt lặp. TD-09 cập nhật: thiết kế in đã mở, điều kiện đóng là coupon đạt + slicer/profile thật + bổ sung lỗ/khe/gân cho STL hộp đặc + in/lắp thử.

## 1. Nguyên tắc điều hành đã phê duyệt

1. Phương án nào đã tối ưu trong phạm vi bằng chứng hiện có thì chốt và đi tiếp, không chờ hạng mục khó không liên quan.
2. Mỗi phê duyệt phải khóa thông số, nguồn số và trạng thái bằng chứng: MODEL, PUBLISHED, ESTIMATE hoặc BLOCKED.
3. Hạng mục khó được đưa vào mục 4 với điều kiện mở lại; không dùng nó để chặn phần việc độc lập còn làm được.
4. Không biến số ước lượng, số mô hình hoặc số công bố thành số đo thật. Không tự khẳng định luật khi chưa có Luật V4/phiếu 24 mục/BTC trả lời.
5. Mọi cải tiến sau này phải đối chiếu sổ này và bảng thông số 381 dòng; thay đổi một thông số kéo theo phải rà các khớp, tiếp xúc, khối lượng/CG, bao hình và kiểm tra liên quan.

## 2. Thông số toàn xe đã phê duyệt cho mẫu số

| Mã | Hạng mục phê duyệt | Thông số khóa | Nguồn/trạng thái |
|---|---|---|---|
| PD-01 | Kiến trúc chassis | 2 bánh vàng Ø65 lái vi sai, TT 1:120 trực tiếp; 2 caster cầu Ø25 cao tổng 34 mm phía trước; bỏ Mecanum/R3 | MODEL + PUBLISHED; bề rộng/hub bánh và đế/lỗ caster còn BLOCKED đo kit |
| PD-02 | Vị trí bánh/caster | Bánh lái tâm x±128 mm, z−70 mm; caster tâm x±115 mm, z+87 mm; wheelbase 157 mm; track lái tâm–tâm 256 mm, ngoài–ngoài 282 mm; track caster 230 mm | MODEL, PASS-SO |
| PD-03 | Bao hình gập | X × Y × Z = 290,0 × 454,0 × 290,5 mm, trong đó X ngang, Y cao, Z sâu; footprint X × Z = 290,0 × 290,5 mm; cao gập Y = 454,0 mm | MODEL, PASS-SO; ngang 290 mm, không quá 300 mm |
| PD-04 | Bao hình mở | X × Y × Z = 290,0 × 714,0 × 425,6 mm, trong đó X ngang, Y cao, Z sâu; cao thi Y = 714,0 mm; footprint mở X × Z = 290,0 × 425,6 mm | MODEL, PASS-SO theo giới hạn snapshot; BTC chưa xác nhận văn bản/trục/trạng thái/vật tính vào bao |
| PD-05 | Khối lượng mục tiêu mẫu số | 2.373,65 g; biên 26,35 g tới 2.400 g | ESTIMATE, PASS-SO; chưa cân thật |
| PD-06 | Trọng tâm mẫu số | CG x/y/z = −4,9 / 138,3 / −25,6 mm | ESTIMATE, PASS-SO; chưa cân 4 điểm |
| PD-07 | Phân bổ tải | Caster/drive = 28,27/71,73% khi khay 0 bóng; 28,40/71,60% khi khay 8 bóng; biên dưới 28% còn mỏng | ESTIMATE, PASS-SO; giả định bóng 2,7 g/bóng, chưa cân từng bánh |
| PD-08 | Actuator | 4 TT vàng 1:120; 5 servo gồm S1/S4/S5 MG996R, S2/S3 SG90 | MODEL + PUBLISHED; dòng/mô-men thật còn bench |
| PD-09 | Khổ in ghi nhận | 256 × 256 × 256 mm; bỏ khổ 40 cm | Liêm chốt; bố trí mặt in/coupon để sau |
| PD-10 | Độ đầy đủ mẫu số | 288 chi tiết; 170 STL; STEP 288 solid ở 2 tư thế | MODEL, PASS-SO; CAD analytic còn BLOCKED |
| PD-11 | Giao thoa mẫu số | Quét tĩnh gập/mở và động 200 pose/6 demo: 0 giao thoa thật >0,5 mm | MODEL, PASS-SO; envelope dây/vít còn BLOCKED chế tạo |
| PD-12 | Kiểm tra phần mềm mẫu số | Node tests 52/52 PASS; NV10-05 kiểm tời 2:1 thật, pocket S3 sáng 45 mm, 44 ID trục/bracket | MODEL, PASS-SO; kinematics SIM_UNCALIBRATED |

## 3. Lựa chọn cơ cấu/khớp đã phê duyệt trong mẫu số

> PD-13–PD-33 chỉ phê duyệt lựa chọn hình học/cơ cấu trong mẫu 3D số để tiếp tục thiết kế; các khớp tương ứng vẫn BLOCKED về khe thật, lực, backlash, bench và độ bền, nên không được suy ra đã lắp được, giữ tải được hoặc vận hành đạt. Riêng PD-18 chỉ khóa tạm hình học băng M3; chức năng tốc độ vẫn FAIL 0,169/0,20 m/s theo TD-04.

| Mã | Cụm | Lựa chọn tối ưu đã khóa | Thông số/điểm giữ chặt chính | Phần chưa chứng minh |
|---|---|---|---|---|
| PD-13 | Bánh lái | Hub kẹp + trục thép Ø5 + set screw; bạc đạn 625 trong boss Ø24, có vai và nắp giữ | Seat bạc đạn Ø16–16,1 mm; chống xoay bằng set screw, chống tuột dọc trục bằng vai/nắp | Khe hub/trục, press/slip seat |
| PD-14 | TT lái M1/M2 | Nest TT + vít M3 vào insert boss | Thân TT 70 × 22 × 18 mm; nest chống xoay | Khe nest theo kit thật |
| PD-15 | Caster | Đế 4 lỗ + bracket + gusset 3 mm, vít M3×4 | Bi Ø25, cao tổng 34 mm, tâm y12,5 mm; đế tạm 38 × 32 mm | Đế/lỗ/định mức tải thật |
| PD-16 | Pin | Hai khay hai bên, hai đầu chặn, strap và foam | Cell 18650 Ø18 × 65 mm; khay z62..127 mm | Khe strap; luật thay pin |
| PD-17 | Mạch/đầu thu/công tắc | Khay mạch tháo nhanh 4 trụ; shelf đầu thu có cột và dây rút; bracket công tắc 3 mm + đai ốc | Board envelope tạm 100 × 35 mm; receiver envelope tạm 45 × 32 × 15 mm; công tắc mục tiêu ≥10 A | Kích thước thật, dòng rail/cổng, nguồn công tắc |
| PD-18 | Băng nâng bóng M3 | Hai đai GT2, cánh bắt bằng thanh kep PADCL1–8 vào đai, puly 34T, trục Ø5, trục ra M3OUT + tai M3SHBR; tăng tốc 36:20 | Pitch cánh 64 mm, rộng 150 mm, đai L512; tốc độ tính 0,169 m/s | FAIL mục tiêu 0,20 m/s; căng đai/pha cánh/bench |
| PD-19 | Con lăn hút | Con lăn Ø60 × 156 mm; bánh răng 20:28 đảo chiều; đai 20:20 trục jack; bracket jack JBR + bracket trục con lăn ROLBR | Trục Ø5; đường tâm bóng cách tâm con lăn ≥47,3 mm trong test mẫu | Nén foam/bóng thật, khe răng/căng đai |
| PD-20 | Dẫn bóng | Tấm lưng 1,5 mm, ngón gạt trong khe cánh, flap PET một chiều, phễu về miệng máng | Khe cánh x±30 mm rộng 26 mm, ngón 20 mm; miệng máng x±27 mm | Bench strip/giữ 8 bóng |
| PD-21 | Khay bóng | Vách 2 mm, trụ chống, đáy PET dốc 8,93°, mở H03 54 mm | Khay trong khoảng 180 × 140 mm | Độ cứng/võng và bench giữ bóng khi lái |
| PD-22 | Máng S1 | Trục ra S1OUT + bracket bạc đạn S1BR; trục máng Ø5 x−34..102 qua hai thanh máng tới puly, bracket trái S1SHBR; S1 truyền đai 25:20 | Máng dài 180 mm, rộng 54 mm; trục y190/z90 mm; servo 111,7°/120° | Backlash, dòng giữ máng |
| PD-23 | Cổng xả S3 | Bracket S3BR + trục ra S3OUT đồng trục cam lost-motion + link + hai ngón lệch pha chot quay S3PINA/B + lò xo đóng; cửa miệng/cuối chot bản lề GATEPIN0/3 | Ngón tại s36/s87 mm, tâm cách 51 mm; pocket sáng 45 mm cho bóng Ø40 mm; cửa s12/s132 mm | Bench đúng 1 bóng, pha/khe thật |
| PD-24 | Tay cờ S4 | Bracket S4BR + trục ra S4OUT; tay dài 230 mm trục pivot F02SH/bracket F02BR/bạc đạn F02BRG, truyền đai 20:30, chot tie rod TIEPIN1/2 | Pivot (−115, 330, −10) mm; servo 97,5°/120° | Backlash/dòng thật |
| PD-25 | Kẹp cờ S2 | Hàm V, pad TPU, chot quay Ø4, lò xo đóng trục X, over-center | Khe pad 8 mm so pole mô hình Ø10 mm, giả định nén 1 mm/bên | Đường kính pole và lực kẹp/kéo thật |
| PD-26 | Cột leo | Ống 15×15/12×12 lồng nhau, overlap ≥120 mm; 2 collar POM 4 pad; chốt lò xo Ø5 hai vị trí | Khe pad mục tiêu 0,15–0,30 mm/bên | Trượt, buckling, thử 150 N |
| PD-27 | Đầu móc | Xà ngang, yên móc, 2 con lăn Ø30 trục HOOKAXL/R tai HOOKEARL/R, chốt Ø5 đóng yên retainer LOCKRETL/R | Yên 90 × 18 × 44 mm; con lăn x±35/y438 mm | Tiết diện/đường kính xà thật |
| PD-28 | Tời M4 | Đai 16:96 = 6:1, tang Ø20 rộng 34 mm, trục ra M4OUT, reeving 2:1 thật: tang → puly động GPUL1 trên cột → neo chết khung ANCH1 | Tốc độ nâng tính 7,2 mm/s; puly động tâm y402/z−119 mm | Bench tải/nhiệt/dòng |
| PD-29 | Khóa leo | Ratchet Ø36/18T trên trục tang; pawl thép chốt Ø5 tai PAWEAR1/2; lò xo giữ ăn khớp; S5 bracket/trục ra đồng trục cam/chot link chỉ gạt cam, không giữ tải | Ăn khớp mục tiêu ≥2,5 mm | Treo mất điện/rung thật |
| PD-30 | Phanh hạ | Guốc ma sát PETG/TPU ép mặt bích tang, chot quay BRKPIV/bracket BRKBR/tay BRKARM/link BRKLINK tới cross leg S5/lò xo BRKSPR | Guốc 8 × 14 × 20 mm, bích Ø36 mm | Lực phanh/nhiệt |
| PD-31 | Dây tời | 3 vòng chết một lớp trên tang; nhánh CAB1 x−2 tang→puly động, nhánh CAB2 x+2 puly động→neo chết khung ANCH1/FANCHBR thimble + 2 ferrule; tai puly MPULBRL/R + chot MPULPIN | Fleet angle mục tiêu <2°; dây tạm Ø2 Dyneema hoặc Ø1,5 thép; neo khung z−124 mm | Vật liệu/WLL/spooling và BTC |
| PD-32 | Khung | Vùng cuốn bóng 1,5 mm; vùng cứng 2 mm; khung/dầm/gusset 3 mm; cửa sổ ngoài đường lực; insert boss Ø10 + vít M3 | Giữ vùng đặc tại TT/bạc đạn/caster/servo/tời/cột | FEA/võng/coupon/in |
| PD-33 | Điểm dừng máng | Cam/R1 116 mm, R2 174 mm, R3 181 mm từ trục xe; preset góc −57,61/−23,58/−11,86° | Số đo từ model | Rãnh/lỗ cờ/sân thật |

## 4. Tồn đọng khó — ghi nhận giải sau, không chặn việc độc lập

| Mã | Tồn đọng | Vì sao chưa chốt | Điều kiện mở lại/gỡ chặn | Không được suy ra |
|---|---|---|---|---|
| TD-01 | Luật V4, phiếu 24 mục, bao gập/mở, UBEC/tụ, MG90S, thay pin | Chưa có văn bản/BTC trả lời | Nhận văn bản gốc hoặc trả lời BTC | Không khẳng định hợp lệ thi |
| TD-02 | Sân, núi, rãnh, lỗ cờ, xà Đất/Nước | Chưa đo thật | Bảng đo sân/xà/rãnh/lỗ cờ | Preset hiện tại chỉ là snapshot |
| TD-03 | Rail servo 5 V, cổng M1–M4, sụt áp/reset | Chưa bench điện | Bench rail/dòng/sụt áp/stall/failsafe | Không chốt UBEC/driver ngoài BOM |
| TD-04 | M3 đạt 0,20 m/s | Mẫu số 0,169 m/s, FAIL | Bench cản/kẹt/dòng rồi chọn tỉ số/cơ cấu | Không gọi tốc độ hiện tại là đạt |
| TD-05 | Bench S2/S3/S5, cột, tời, pawl, dây | Chưa nguyên mẫu/bench tải | Bench từng cụm khi nguyên mẫu được phép chế tạo; coupon chỉ khi Liêm mở phần in theo TD-09 | Không khẳng định giữ tải/kẹp/xả đúng 1 |
| TD-06 | Intake/khay/máng 100 bóng | Chưa bench bóng thật | Bench hút/giữ/xả theo tiêu chí đã lập | Hình học thông không bằng vận hành đạt |
| TD-07 | Kích thước kit thật: board, receiver, TT, bánh, caster, servo, công tắc | Một số envelope còn PROVISIONAL | Ảnh + đo trực tiếp kit | Không in cuối theo envelope tạm |
| TD-08 | Khối lượng/CG/tải caster thật | Mới ESTIMATE | Cân toàn xe và 4 điểm ở khay 0/8 bóng, có/không cờ | Không gọi 28,27% là số cân thật; biên caster dưới mỏng |
| TD-09 | Toàn bộ phần in: coupon boss/insert/khung, bố trí/chia chi tiết theo khổ 256 mm, profile/vật liệu/thuê in | Liêm chốt chỉ thiết kế 3D, phần in chưa làm | Chỉ mở khi Liêm ra lệnh làm phần in; khi đó mới coupon B-PAIR, profile/máy/vật liệu thật | Không READY_TO_PRINT; không giao việc in trong đợt thiết kế 3D |
| TD-10 | Envelope dây/vít/caster khi chế tạo | Sweep còn ENVELOPE_CONTACT gập 29/mở 28 cặp | Chứng minh khe ≥2 mm hoặc sleeve/bọc và rà lắp thật | Không gọi đã hết chạm chế tạo |
| TD-11 | Physics/ARENA và va chạm | SIM_UNCALIBRATED; va chạm lịch sử 83,5/trận FAIL-SIM | Solver/contact có thông số thật và chạy lại đủ mẫu | Không gọi điểm sim là điểm thật |
| TD-12 | Nguyên mẫu và 20 trận tập | Chưa in/lắp/chạy | Nguyên mẫu hoàn chỉnh + log/video đủ trường | Không READY_TO_COMPETE |
| TD-13 | Con 4 chưa tổng quan, con 6 chưa bench điện | Chưa phản hồi/chưa chọn A/B | Con 4 trình bày 6/6; con 6 nộp khung bench hoặc Liêm ra lệnh trực tiếp tài khoản | Không giao chuyên môn cho con 4 trước tổng quan |

## 5. Quy tắc thay đổi sau phê duyệt

- Thay đổi PD nào cũng phải tạo revision mới, ghi ngày, người đề xuất/phê duyệt, lý do, thông số trước/sau, cụm liên quan và kết quả kiểm tra độc lập.
- Không sửa trực tiếp số đã khóa mà không để lại dấu vết. Bản cũ giữ để truy vết; bản hiện hành chỉ một.
- Khi có số đo thật, số đo thật thay ESTIMATE/PROVISIONAL tương ứng và phải tính lại khối lượng, CG, tải caster, bao hình, khớp và tiếp xúc bị ảnh hưởng.
- TD chỉ đóng khi có bằng chứng nêu ở cột điều kiện mở lại; ý kiến đồng thuận hoặc mô phỏng chưa hiệu chuẩn không đủ đóng TD.


> Revision sổ R4, 25/12/2026 đợt 5: Mỹ phê duyệt **số climb-v2** theo ủy quyền Liêm 09:08 — M4 **24:72** dual-spool quấn ngược (tang nâng r15 + tang vươn r7.5, dự phòng **20:80**), S5 cam đa góc −50/−25/0/+25/+50° + Bowden nhả PINL/PINR ≥8 mm, latch C07/C07R thụ động + chỉ thị, TRAVERSE/Nước khóa cứng leo Đất. Số: 300 chi tiết, mass ước **2372.25 g có điều kiện** mục tiêu giảm F01/SHELL1/A08 (không đạt 2.392,15 g), CG **-4.62/138.29/-25.18 mm**, caster ước **28.55%/28.68%**. Phê duyệt chỉ khóa lựa chọn/số thiết kế số; không phê duyệt hợp lệ thi/READY_TO_PRINT/READY_TO_COMPETE. TD leo: fixture CL-01..CL-08, đo xà, bench M4/S5/Bowden/latch, cân thật, Luật V4 bao xuất phát/mở vẫn BLOCKED; điều kiện đóng TD là fixture tích hợp Đất đạt + cân 4 điểm + BTC xác nhận.


## QA độc lập climb-v2 — FAIL cứng, chưa hoàn chỉnh
Đọc `QA/QA-DOC-LAP-CLIMB-V2.md`. FAIL: (1) hành trình PIN cần rút ≥23 mm, S5 chỉ kéo 6,54 mm @−25°/13,09 mm @−50°; (2) pitch radius cáp chưa chốt, lệch đồng bộ −23,6 mm/duỗi nếu r là đáy rãnh, fleet angle 4,57°; (3) sweep 0 REVIEW giả tạo; (4) mass 2.372,25 g chỉ khi đạt 48,9 g mục tiêu giảm, không đạt 2.421,15 g vượt 2.400; (5) cửa sổ cờ→móc 18 s chưa chốt thời điểm duỗi; (6) control đã đồng bộ ghi FAIL này, C07 provisional đã sửa True. Giữ PARTIAL/DRAFT — SIM_UNCALIBRATED, không gọi climb hoàn chỉnh/READY. Chưa có climb-v3 sửa trong gói này.


> Revision sổ R5, 25/12/2026 đợt 6 merge climb-v3: Mỹ phê duyệt **số climb-v3** theo ủy quyền Liêm 09:08 — chốt PIN ngắn Ø6 dài 20 một thành, đầu khóa x46 rút 6,0 mm hở ống trên 4,0 mm, tang S5 pitch r20, LIFT_RELEASE −35° kéo thô 12,22 ròng 10,72 mm sau hao Bowden 1,5 (QA biên cũ −25° chỉ dư 0,23 mm); pitch radius cáp tang nâng r15,0 (đáy D28 cáp Ø2,0) / tang vươn r7,5 (đáy D13,5 cáp Ø1,5) tỉ lệ 2:1 fleet 0°, một lớp cáp, neo chỉnh ±6 mm; ống cột 360/340 overlap duỗi 60 mm; chiến thuật duỗi sớm trước cờ, cứu hộ móc 139 s; TRAVERSE/Nước khóa cứng leo Đất. Số: 307 chi tiết, mass **2414.73 g FAIL 2400 chưa offset**, offset tầng 1 phía sau −38,9 g → **2375.83 g** (+8 bóng 2397.43 g) conditional coupon, CG **-4.61/140.35/-25.82 mm**, caster ước **28.14%/28.28%**. Phê duyệt chỉ khóa lựa chọn/số thiết kế số; không phê duyệt hợp lệ thi/READY_TO_PRINT/READY_TO_COMPETE. TD leo: fixture climb-v3, coupon offset tầng 1, đo xà, bench M4/S5/Bowden/latch, cân thật, Luật V4 bao xuất phát/mở/di chuyển vẫn BLOCKED.


> Revision sổ R6, 25/12/2026 đợt 8 merge partial-14: Mỹ phê duyệt **số mass-caster-v2 + composite/climb split** theo ủy quyền Liêm 09:08 — offset −50,0 g từng chi tiết (F01 twin cheeks 28,3 g, SHELL1 da 1,2 mm 9,6 g, A08 pocket 28,0 g, C05 má+crown 18,0 g, C06L/R POM rỗng 9,0 g, WP2 pocket 13,0 g, RATCH1 6×Ø7 10,0 g, C03L/R pocket 11,0 g, TB1 cantilever 9,1 g) + dịch TB2 +3/RX +2/SW +12 mm z, pin không dịch; split 62 dòng = 49 thân in PETG + insert, 8 MAKE tham chiếu POM/thép, 5 cáp mua-cắt, 7 coupon leo, layout 152/9. Số: 307 chi tiết, mass **2364.73 g coupon-gated chưa cân** (+8 bóng 2386.33 g; chưa offset 2414,73 g FAIL), CG **-4.24/138.83/-24.40 mm**, caster ước **29.04%/29.17%**, filament ước 913.6 g/27.39 giờ. QA wave7: layout mass stale đã sửa + filament/giờ tính lại; insert chưa bản vẽ gia công, lỗ mating provisional, CP-LATCH-01 giả định. Phê duyệt chỉ khóa lựa chọn/số thiết kế số; không phê duyệt hợp lệ thi/READY_TO_PRINT/READY_TO_COMPETE. TD: coupon offset + cân từng mục, cân 4 điểm, đo kit/xà, bản vẽ insert, fixture leo, bench M3/M4/S5/điện, Luật V4 vẫn BLOCKED.


> Revision sổ R7, 25/12/2026 đợt 10 merge partial-15: Mỹ phê duyệt **số insert-drawings + offset-stl** theo ủy quyền Liêm 09:08 — insert 62/62 parent, 101 dòng/136 cái, BOM 64 loại, 33 DXF, 81 STL tham chiếu; offset STL 11 chi tiết + 9 coupon, F01 tách in 150 mm, SHELL1 da 1,0, A08 pocket 1,2, C03 thân PETG + insert alu, RATCH1 alu (thép cùng hình học 26,7 g FAIL mass), SUPTB3/4 gusset có lỗ. QA wave9: mass_est C05/WP2 đã gồm extra (tách body/extra/total, cấm cộng trùng), C03 hạ BLOCKED-cấu thành (insert ước 3,02 g, tổng ước 9,40 g), PADCL1..8 ánh xạ 8 ID. **5 FAIL gốc chỉ đóng khi coupon đạt.** Số giữ nguyên partial-14: 307 chi tiết, mass 2364.73 g coupon-gated chưa cân, CG -4.24/138.83/-24.40 mm, caster 29.04%/29.17%, layout 160/10 filament ước 970.5 g/29.18 giờ. Phê duyệt chỉ khóa lựa chọn/số thiết kế số; không phê duyệt hợp lệ thi/READY_TO_PRINT/READY_TO_COMPETE. TD: coupon offset/insert + cân từng mục, đo kit/xà, fixture leo, cân 4 điểm, bench M3/M4/S5/điện, Luật V4 vẫn BLOCKED.
