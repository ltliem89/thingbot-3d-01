# Kiểm định bản vẽ ThingBot HG-1 theo thông số Luật/mạng/trừ hao điện

Ngày kiểm: 25/12/2026. Đối tượng: R4-partial-15, `model.json` 307 chi tiết, pose gập và bao mở đã báo 290 × 714 × 425,99 mm. Kiểm độc lập bằng tính lại AABB từ `model.json`, đối chiếu Luật gốc cập nhật 08/12/2026, bảng kích thước suy ra và quy tắc trừ hao điện Liêm chốt. Đây là kiểm định số, chưa phải bench/nguyên mẫu.

## Kết luận

**CHƯA ĐẠT để khóa chế tạo.** Bao hình luật và giao diện sân chính đạt trên số; bao trừ hao điện chưa đạt ở nhiều cụm và nếu phóng tại vị trí hiện tại sẽ giao thoa đường bóng/khung. TRAVERSE/Nước vẫn FAIL. Cần bản partial-16 bố trí lại điện trước khi in toàn bộ.

Tổng hợp 24 mục: **11 PASS-SỐ, 8 FAIL, 5 BLOCKED**.

## PASS-SỐ

1. Bao gập tính lại: 290,0 × 454,0 × 290,82 mm. Luật xuất phát 300 × 300 × 500 mm; dư 10,0 / 46,0 / 9,18 mm.
2. Bao mở: 290,0 × 714,0 × 425,99 mm. Luật mở một chiều ≤500 mm, chiều còn lại ≤300 mm, cao ≤850 mm; dư sâu 74,01 mm, cao 136 mm.
3. Hai robot trong Starting Zone 700 × 300 mm: hai dấu chân 290 × 290,82 mm đặt cạnh nhau chiếm 580 × 290,82 mm, vừa trên số nhưng dư sâu chỉ 9,18 mm.
4. Loading Zone 375 × 375 mm và Fire Zone 600 × 600 mm đều chứa dấu chân robot.
5. Bóng Ø40 mm: máng CH1 rộng 54 mm, hai thành trong cách nhau khoảng 52 mm, dư tổng 12 mm cho bóng.
6. Cao độ rãnh trong sim khớp Luật: R1 15 mm, R2 95 mm, R3 130 mm; preset góc máng lần lượt -57,61°, -23,58°, -11,86°.
7. Cờ mô hình: cột 135 mm trong khoảng 120–150 mm; lá 90 × 60 mm đúng tỉ lệ 2:3 và dài trong 70–100 mm.
8. Lỗ cờ Ø45 mm sâu 45 mm, đỉnh núi 160 mm: đầu dưới cột khi cắm hết ở cao độ 115 mm; tay cờ dài 230 mm, trục quay cao 330 mm, đủ tầm hình học để đưa đầu cột xuống vùng 115–160 mm, nhưng chưa chứng minh căn tâm/cắm thật.
9. Xà cao 650 mm: bao mở cao 714 mm, cao hơn xà 64 mm; cột/móc có tầm hình học chạm xà. Đất 430 mm/Nước 870 mm đã ghi đúng.
10. Số lượng điện: 4 TT, 5 servo gồm 3 MG996R + 2 SG90, 2 cell 18650, 1 ThingBot, 1 đầu thu PS2; không MG90S/UBEC/driver/tụ trong mô hình.
11. Khối lượng tính lại 2.364,73 g. Luật không giới hạn khối lượng nếu không hư sân; mốc 2.400 g chỉ là mục tiêu nội bộ và số hiện tại chưa cân.

## FAIL

1. **ThingBot:** bao cũ 100 × 3 × 35 mm, khay 115 × 2 × 52 mm. Bao trừ hao yêu cầu 90 × 90 × 45 mm và khay 120 × 100 mm. Nếu đặt bao 90 × 45 × 90 mm tại vị trí hiện tại, AABB giao thoa BCK1, PAD1/PAD8, BSLO, ROL1, PADCL1/PADCL8 — tức lấn đường băng/bóng/con lăn hút. Phải dời cụm mạch, không chỉ phóng khay.
2. **Đầu thu PS2:** bao cũ 45 × 15 × 32 mm, yêu cầu trừ hao 60 × 25 × 45 mm theo trục mô hình. Phóng tại tâm hiện tại chỉ giao thoa kệ SUPRX2, khả thi sửa kệ.
3. **Công tắc:** bao cũ 20 × 15 × 12 mm, yêu cầu 30 × 25 × 20 mm. Phóng tại tâm hiện tại giao thoa khung A01R/A01RT/A01RF, ROL1, INSR, ROLBR. Phải dời ra mặt ngoài hoặc đổi hướng.
4. **Pin:** cell Ø18 × 65 mm đúng, nhưng đế mô hình rộng 14 mm, dài khay 62 mm, hai đầu giữ chỉ phủ khoảng 59 mm; cell nhô khỏi vùng giữ. Yêu cầu mỗi đế 24 × 75 × 28 mm. Chưa đạt giữ pin/kẹp chắc theo trừ hao.
5. **TT:** thân mô hình 70 × 22 × 18 mm, yêu cầu bao 80 × 40 × 30 mm. Bốn vị trí M1–M4 chưa có bao trống trừ hao; M1/M2 sát bánh/khung, M3 sát má tháp, M4 sát cột/tời.
6. **Servo:** MG996R mô hình chỉ thân 19,7 × 42,9 × 40,7 mm; SG90 chỉ 12 × 23 × 23 mm. Chưa gồm tai bắt/horn/dây theo bao MG996R 60 × 30 × 55 mm và SG90 38 × 20 × 42 mm.
7. **Dây:** WIRE1–WIRE4 đều bao 8 × 8 mm, nhỏ hơn máng trống tối thiểu 15 × 15 mm; chưa chứng minh bán kính uốn ≥30 mm và khoảng cắm/rút ≥20 mm.
8. **TRAVERSE/Nước:** chưa có cơ cấu traverse chứng minh được; khóa leo Đất. Luật yêu cầu bám Đất rồi traverse sang Nước, không bám thẳng Nước.

## BLOCKED

1. Tiết diện/vật liệu xà chưa có trong Luật; móc C05 rộng 90 mm, sâu 44 mm, con lăn Ø30 mm chưa thể kết luận ăn khớp xà thật.
2. Chiều rộng/độ sâu rãnh núi ngoài gờ chưa rõ; preset máng đúng cao độ nhưng điểm rơi/bóng lăn vào rãnh chưa bench.
3. Kích thước thật ThingBot/PS2/TT/servo/caster chưa đo; bao trừ hao là bao thiết kế, không thay đo kit.
4. Caster đế mô hình 38 × 32 mm, gần mẫu phổ biến 38 × 33 mm nhưng thiếu 1 mm một chiều; cao tổng khoảng 34 mm trong dải 30–35 mm. Lỗ/pitch/tải thật chưa xác nhận.
5. Điện áp/dòng rail servo, sụt áp, reset, M3 tải, khóa leo và PS2 failsafe chưa bench.

## Việc sửa partial-16 theo thứ tự

1. Bố trí lại cụm ThingBot 90 × 90 × 45 mm ngoài đường bóng/băng; khay 120 × 100 mm, kiểm tháo/lắp và dây.
2. Phóng bao PS2/công tắc/pin/TT/servo/dây theo mục 7 bảng kích thước; sweep giao thoa toàn robot ở gập/mở/chuyển động.
3. Sửa đế pin thành 24 × 75 × 28 mm mỗi viên, kẹp chắc, không tape-only, không hàn trực tiếp cực cell.
4. Đổi đế caster thành 38 × 33 mm hoặc rãnh chỉnh phủ pitch phổ biến; giữ cao lắp chỉnh 30–35 mm.
5. Giữ bao gập ≤292 × 292 mm dấu chân và cao ≤470 mm để còn dung sai; hiện 290 × 290,82 × 454 mm đạt.
6. Chỉ sau khi bao điện đạt mới khóa STL/in; coupon giao diện và bench vẫn bắt buộc.

## Bổ sung kiểm dây điện — 25/12/2026

**Chưa có rãnh/mốc giữ dây điện thật trong partial-15.** Mô hình chỉ có 4 bao đường dây WIRE1–WIRE4 kích thước 8 × 8 mm để giữ chỗ; chưa có máng chữ U, tai luồn dây rút, móc chữ C, kẹp, nắp máng hay điểm neo chống kéo.

Yêu cầu partial-16:

- Máng dây chữ U trống tối thiểu 15 × 15 mm dọc hai khung bên và từ ThingBot tới từng TT/servo/PS2/công tắc/pin; thành 1,5–2 mm, mép bo tròn, không cạnh sắc.
- Mốc giữ dây: tai có lỗ luồn dây rút hoặc móc chữ C mở ngang mỗi 80–100 mm, tại mọi góc cua và cách đầu nối 20–30 mm để chống kéo nhưng vẫn cắm/rút được.
- Góc cua bán kính ≥30 mm; dây qua khớp động S1/S4/S5/cột leo phải có vòng chùng dịch vụ, kiểm ở hai đầu hành trình.
- Tách bó nguồn/motor khỏi bó servo/PS2 khi có thể; ghi nhãn hai đầu dây M1–M4, S1–S5, PS2, BAT, SW.
- Không để dây lọt đường bóng/băng/cánh băng/con lăn/caster/tời; khoảng hở mục tiêu ≥5 mm tới bộ phận chuyển động, hoặc có vách chắn.
- Nắp/strap tháo được để sửa, không dán chết dây vào khung.

## Bổ sung kiểm khớp nối — 25/12/2026

**Có giải pháp khớp trên bản vẽ cho phần lớn cụm, nhưng chưa chắc chắn để chế tạo/thi.** Chưa có coupon tải/chu kỳ, dung sai/backlash và chi tiết giữ trục đầy đủ cho mọi khớp.

Đã có trên mô hình:

- Bánh lái: trục thép D5, hub/coupling, vít hãm + vai trục, hai bạc đạn 625 mỗi bên, boss đế bạc đạn OD24, lỗ đế D16–16,1, vai + nắp giữ.
- Băng/con lăn: trục D5, boss bạc đạn 625 thành 3 mm, puly GT2, một số puly ghi vít hãm + vai.
- Servo S1/S4/S5: trục ra có bracket/bạc đỡ ngoài; S2 kẹp cờ chốt D4 giữ hai đầu; S3 ngón cổng hai chốt D4 xuyên thành máng.
- Tay cờ: trục D5, bạc đạn 625, vai + retainer; thanh song song hai chốt clevis D4 giữ hai đầu.
- Tời/leo: trục tang D5, hai tấm đỡ, cóc thép chốt D5 trong cặp tai, ratchet, puly động chốt D5 + spacer, neo cáp thimble + 2 ferrule, chốt cột D6 lò xo + boss/doubler + yoke chặn cứng/lost-motion.
- Móc: trục con lăn D5 trong cặp tai, retainer chống chốt đi ra.

Chưa chắc/chưa đủ:

- FAST2/FAST5 chỉ là bao khối lượng vít; chiều dài vít, đầu vít, đai ốc/insert và khe thao tác chưa đo theo chồng chi tiết thật.
- Insert M3 mới có mẫu boss OD10, chưa áp đủ mọi điểm bắt khung/servo/TT/caster.
- Khớp trục TT double-D, spline/horn servo, lỗ puly in 3D, đế caster và khớp tấm khung chưa có dung sai/backlash/chống xoay rõ.
- Chưa quy định thống nhất vòng hãm/chốt chẻ/đai ốc khóa/vít hãm cho từng đầu trục; một số chốt mới ghi retained nhưng chưa vẽ chi tiết giữ.
- Cột telescopic chưa rõ khe trượt, miếng đệm mòn, chống lắc và dung sai ống trong/ngoài.
- Đầu Bowden, ferrule cáp, lò xo cóc/chốt và lực kéo chưa bench.

Yêu cầu partial-16: lập sổ khớp nối từng cụm gồm loại khớp, trục/bạc đạn, giữ hai chiều trục, chống xoay, backlash mục tiêu, cách tháo bảo trì, vật liệu, coupon tải/chu kỳ và tiêu chí PASS/FAIL. Không gọi khớp chắc chắn trước coupon.

## Bổ sung kiểm vòng bi mini — 25/12/2026

**Chưa đặt vòng bi mini đầy đủ cho mọi trục quay.** Mô hình chỉ có 4 vòng bi 625 vẽ thành chi tiết riêng ở hai trục bánh lái và 1 đế 625 ở trục tay cờ. Nhiều trục mới có boss/bracket ghi đế bạc đạn nhưng chưa có vòng bi, vai giữ, nắp/vòng hãm và dung sai lắp.

| Trục quay | Hiện trạng |
|---|---|
| Bánh lái SH1/SH2 | Có BR11/BR12 và BR21/BR22: 2 vòng bi 625 mỗi bên, boss OD24, đế D16–16,1, vai + nắp |
| Tay cờ F02SH | Có F02BRG đế 625; chưa chốt press/slip, giữ trục |
| Băng BSLO/BSHI | Có 4 boss B05*LOB/HIB ghi khoan/ép đế 625; chưa vẽ 4 vòng bi và giữ trục |
| Con lăn hút ROL2 | Có bracket ROLBR một bên, phía còn lại dựa boss má; chưa vẽ vòng bi hai đầu |
| Trục trung gian JSH1 | Có JBR ghi đế bạc đạn; chưa vẽ vòng bi/giữ trục |
| Trục máng S1SH, trục ra S1OUT | Có bracket S1SHBR/S1BR; chưa vẽ vòng bi |
| Trục ra M3OUT | Có bracket đỡ M3SHBR; chưa vẽ vòng bi |
| Tang tời DRSH | Hai tấm SUPW1L/R mới là tấm đỡ; chưa vẽ vòng bi hai đầu |
| Puly động GPUL1, puly dẫn DEP_GUIDE | Chốt D5, chưa rõ vòng bi/bạc lót trong puly |
| Con lăn móc HOOKAXL/R | Trục D5 trong tai; chưa rõ vòng bi/bạc lót POM |
| Trục ra S4/S5/M4, cam S3 | Chủ yếu dựa bạc đạn trong servo/TT hoặc bracket; chưa có vòng bi đỡ ngoài đầy đủ |

Yêu cầu partial-16: mọi trục quay liên tục hoặc chịu tải phải có vòng bi mini 625 (5 × 16 × 5 mm) hoặc bạc lót POM ghi rõ lý do; vẽ chi tiết vòng bi, đế D16–16,1, vai/nắp/vòng hãm, giữ trục hai chiều, khe dọc trục và cách tháo thay. Trục servo/TT không ép vòng bi ngoài nếu làm lệch tâm; khi dùng đỡ ngoài phải có khớp mềm/căn tâm.
