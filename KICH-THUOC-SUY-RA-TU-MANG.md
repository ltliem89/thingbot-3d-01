# Kích thước suy ra từ mạng cho ThingBot HG-1

Ngày rà soát: 25/12/2026. Đây là bảng suy ra để tiếp tục thiết kế số, không thay Luật gốc của BTC và không thay đo kit/sân thật. Mỗi số có nhãn nguồn và độ tin cậy.

## 1. Luật/sân có nguồn công khai

| Hạng mục | Số dùng thiết kế | Căn cứ | Độ tin cậy |
|---|---:|---|---|
| Robot lúc xuất phát | 300 × 300 mm ngang × dọc | Trang tóm tắt Luật V4 và CLB Hoàng Mai | Cao |
| Chiều cao xuất phát | Chưa thống nhất: 850 mm ở nhiều trang tóm tắt; video giải thích chính thức được tóm tắt là 300 × 300 × 500 mm | Nguồn công khai mâu thuẫn | Thấp, phải đọc Luật gốc |
| Mở rộng khi thi | Chỉ một chiều, tối đa 500 mm; chiều còn lại ≤300 mm | Trang tóm tắt Luật V4/CLB | Trung bình-cao |
| Sân | 2.400 × 2.400 mm | Nhiều nguồn FPT/CLB | Cao |
| Rào sân | Cao 300 mm, mặt EVA | Trang FAnRoC Hậu Giang tóm tắt Luật HO | Trung bình |
| Số núi/thang | 4 núi xanh, 2 thang cứu hỏa, 2 khu chữa cháy | Video giải thích chính thức | Trung bình-cao |
| Bóng trong hộp phân phối | 300 bóng: 100 cam + 200 xanh | Video giải thích chính thức | Trung bình-cao |
| Linh kiện | 1 ThingBot, 1 PS2, đúng 2×18650, ≤4 TT, ≤5 servo, công tắc nguồn, cảm biến tự do | Trang tóm tắt Luật V4 | Cao |

## 2. Đối chiếu bao hình partial-15

Mô hình hiện tại: gập 290,0 × 454,0 × 290,82 mm (rộng × cao × sâu), mở 290,0 × 714,0 × 425,99 mm.

- Dấu chân gập 290,0 × 290,82 mm: đạt 300 × 300 mm, dư 10,0 mm và 9,18 mm.
- Cao gập 454 mm: đạt cả hai cách hiểu 500 mm và 850 mm; nếu giới hạn thật là 500 mm thì chỉ dư 46 mm, phải tính dây/cờ/cụm nhô.
- Mở sâu 425,99 mm: dưới 500 mm, dư 74,01 mm; rộng vẫn 290 mm nên đúng nguyên tắc chỉ mở một chiều ngang/dọc.
- Cao mở 714 mm: đạt nếu trần cao khi thi là 850 mm; không đạt nếu trần cao khi thi là 500 mm. Đây là điểm mâu thuẫn lớn nhất cần Luật gốc xác nhận.
- Kết luận an toàn tạm thời: giữ gập ≤500 mm cao và mở sâu ≤500 mm; chưa khóa cột leo cao 714 mm cho tới khi xác nhận trần 850 mm áp dụng cả khi thi.

## 3. Linh kiện suy ra từ sản phẩm/datasheet

| Linh kiện | Kích thước suy ra | Ghi chú thiết kế |
|---|---:|---|
| Mạch ThingBot Shield + Core | Khoảng 58–62 × 64–68 mm mặt PCB; bao lắp an toàn nên chừa 70 × 75 mm và cao cụm 25–35 mm | Trang bán không công bố kích thước. Suy từ ảnh chính diện và hàng 15 chân servo bước 2,54 mm: tâm chân đầu-cuối 35,56 mm, tỉ lệ ảnh cho PCB khoảng 57,6 × 63,6 mm; nếu tính vỏ header 38,1 mm thì khoảng 61,7 × 68,1 mm. Mô hình cũ dùng bao mạch 100 × 35 mm là sai hình dạng, cần sửa. |
| TT vàng | Thân khoảng 70 × 22 × 18 mm; một số bản ghi 71 × 37 × 22 mm gồm phần nhô/trục | Dùng bao thiết kế 72 × 38 × 24 mm cho mỗi TT tới khi đo bản 1:120 thật. |
| Bánh vàng | Ø65 mm, rộng khoảng 26–27 mm, trục dẹt khoảng 5,3 × 3,0 mm | Khớp cấu hình hiện tại; cần đo độ đảo/lốp nén. |
| Caster Ø25 | Đế phổ biến 38 × 33 mm, cao tổng 30–35 mm, lỗ vít Ø4–4,7 mm, tâm lỗ khoảng 29 × 23 mm | Mô hình dùng bi Ø25, cao 34 mm, đế 38 × 32 mm là hợp lý; nên đổi đế thành 38 × 33 mm và chừa rãnh chỉnh. |
| MG996R | Thân 40,7 × 19,7 × 42,9 mm, tai bắt rộng khoảng 53,6 mm, 55 g | Dùng bao khoang tối thiểu 56 × 24 × 48 mm gồm horn/dây. |
| SG90 | Khoảng 22,2 × 11,8 × 31 mm, 9 g; bản sao có thể tới 22,8 × 12,6 × 34,5 mm | Dùng bao khoang 32 × 16 × 36 mm. |
| Pin 18650 | Ø18 mm × dài 65 mm mỗi viên | Khay 2 viên song song cần bao khoảng 76 × 42 × 22 mm gồm tiếp điểm/dây, tùy hướng đặt. |
| Bóng | Giả định bóng bàn Ø40 mm, 2,7 g | Chưa thấy nguồn FANROC công khai xác nhận đường kính; chỉ là suy luận từ thiết kế hiện tại và bóng bàn tiêu chuẩn. Kênh bóng nên chỉnh được 43–48 mm. |

## 4. Sân/núi/xà chưa suy chắc từ mạng

Chưa tìm thấy bản vẽ công khai đủ số cho:

- Kích thước đáy/chiều cao 4 núi, cao độ 3 rãnh, bề rộng/sâu rãnh.
- Đường kính/vị trí lỗ cờ và kích thước cờ.
- Tiết diện/chiều cao xà Đất/Nước, khoảng cách hai trụ thang, vùng bám hợp lệ.
- Kích thước hộp phân phối/khu chữa cháy/vị trí xuất phát.

Không nên bịa các số này từ ảnh phối cảnh. Thiết kế số nên giữ các giao diện chỉnh được:

- Máng xả chỉnh cao độ/độ dốc để phủ rãnh thấp-trung-cao.
- Móc leo chỉnh miệng theo tiết diện xà dự kiến 20–40 mm, có đệm thay thế.
- Tay cờ chỉnh hành trình cắm và độ sâu, kẹp cán cờ Ø6–12 mm.
- Coupon CP-LATCH chỉ là giả định, không chứng minh leo thật.

## 5. Việc sửa mô hình ưu tiên

1. Sửa bao mạch ThingBot từ 100 × 35 mm thành bao lắp 70 × 75 × 35 mm, kiểm va chạm khay/băng/cột và đường dây.
2. Giữ dấu chân gập ≤292 × 292 mm để còn dung sai đo; hiện 290 × 290,82 mm đạt.
3. Gắn cảnh báo hai trần cao 500/850 mm; không khóa cột 714 mm trước Luật gốc.
4. Đổi caster đế 38 × 33 mm, cao lắp chỉnh 30–35 mm bằng đệm.
5. Chừa khoang servo theo bao tai/horn/dây, không chỉ thân servo.
6. Kênh bóng/cổng một bóng chỉnh 43–48 mm cho tới khi đo bóng thật.

## Nguồn chính

- https://hoangmairobotics.github.io/fanroc/
- https://fanroc2627.vercel.app/#robotics
- https://fschool.fpt.edu.vn/fpt-school-binh-duong-chinh-thuc-khoi-dong-fanroc-2026-2027/
- https://www.facebook.com/reel/1137566045772152/
- https://thingedges.com/products/mach-thingbot-meo
- https://www.mechsen.com/sg90-vs-mg996r/
- https://hshop.vn/banh-xe-xoay-da-huong-bang-nhua-25mm-caster-wheel

## 6. Luật gốc đọc ngày 25/12/2026 — số chốt mới

Nguồn: Google Docs “FANROC 2026 - Luật thi đấu Bảng Robotics.docx”, bản cập nhật ghi ngày 08/12/2026 đổi chiều cao xuất phát từ 850 mm thành 500 mm.

- Xuất phát: 300 × 300 × 500 mm, không tính lá cờ đặt sẵn; không nạp bóng trước.
- Khi thi: chỉ mở một chiều dài/rộng tới 500 mm, chiều còn lại ≤300 mm; cao khi mở rộng ≤850 mm tính cả cơ cấu bám xà. Hình minh họa còn ghi 850 mm ở tư thế xuất phát nên vẫn có mâu thuẫn hình/text, nhưng text R01 và bảng cập nhật rõ hơn.
- Khối lượng robot: không giới hạn, miễn không hư mặt sân. Mốc 2.400 g của partial-15 là mục tiêu nội bộ, không phải giới hạn luật.
- Sân 2.400 × 2.400 mm, rào cao 300 mm. Starting Zone mỗi liên minh 700 × 300 mm; Loading Zone 375 × 375 mm; Driver Station 1.200 × 600 mm; Fire Zone 600 × 600 mm.
- Núi: mặt bằng khoảng 400 × 400 mm, cao 160 mm chưa cột cờ. Rãnh 1 cao 15 mm chứa 20–25 bóng; tầng trang trí cao 50 mm; Rãnh 2 cao 95 mm chứa 10–15 bóng; Rãnh 3 cao 130 mm chứa 6–10 bóng; đỉnh cao 160 mm, lỗ cờ Ø45 mm sâu 45 mm. Hình mặt cắt ghi gờ cao lần lượt khoảng 10/15/20/30 mm nhưng tổng đoạn không khớp 160 mm, cần đo sân thật.
- Bóng bàn Ø40 mm: 100 cam + 200 xanh.
- Cờ: dài 70–100 mm, rộng bằng 2/3 dài; cột cao 120–150 mm; đế cắm vừa lỗ Ø45 × sâu 45 mm; nghiêng tối đa 45°.
- Xà: 2 thanh dài 1.300 mm, cao 650 mm so mặt sàn. Đất khoảng 430 mm từ phía rào tới vạch, Nước khoảng 870 mm còn lại; phải bám từ Đất rồi traverse sang Nước, không bám thẳng Nước. Tiết diện/vật liệu xà chưa ghi.
- Điện: 1 ThingBot, 1 bộ PS2, đúng 2×18650 nối tiếp tổng danh định ≤9 V trong đế thương mại/kẹp chắc, không thay pin trong trận; servo chỉ SG90 hoặc MG996R, 180° hoặc 360° liên tục, tối đa 5; TT vàng tối đa 4, mọi tỉ số; motor/pin đấu trực tiếp ThingBot, không driver, không tăng/hạ áp; cảm biến/công tắc/dây nối dài không giới hạn số lượng nhưng cảm biến phải cắm và lấy nguồn từ ThingBot.
- Hệ quả partial-15: gập cao 454 mm đạt 500 mm; mở cao 714 mm đạt trần mở rộng 850 mm; mở sâu 425,99 mm đạt 500 mm. TRAVERSE/Nước vẫn FAIL vì chưa có cơ cấu traverse chứng minh được, không phải vì bao hình.

## 7. Quy tắc trừ hao mạch điện — Liêm chốt 25/12/2026

Liêm chốt: phần mạch điện phải trừ hao hoặc lấy kích thước lớn. Áp dụng bao thiết kế lớn hơn số suy ra, gồm đầu nối, dây, bán kính uốn, thao tác tháo/lắp và sai khác lô sản xuất:

| Cụm điện | Bao thiết kế trừ hao |
|---|---:|
| Mạch ThingBot Core + Shield | 90 × 90 × 45 mm; khay/gá mục tiêu 120 × 100 mm, không dùng khay cũ 115 × 52 mm |
| Đầu thu PS2 | 60 × 45 × 25 mm |
| Công tắc nguồn | 30 × 25 × 20 mm |
| Mỗi đế pin 18650 + dây/strap | 24 × 75 × 28 mm |
| Mỗi TT vàng | 80 × 40 × 30 mm |
| Mỗi MG996R + horn/dây | 60 × 30 × 55 mm |
| Mỗi SG90 + horn/dây | 38 × 20 × 42 mm |
| Mỗi cảm biến dự phòng | 30 × 30 × 20 mm |
| Máng dây | Tiết diện trống tối thiểu 15 × 15 mm, bán kính uốn ≥30 mm, chừa ≥20 mm trước mỗi đầu nối để cắm/rút |

Hệ quả: partial-15 chưa đạt quy tắc trừ hao này ở khay ThingBot và một số bao điện; bản sửa tiếp theo phải phóng bao điện trước, kiểm giao thoa đường bóng/băng/cột/caster rồi mới khóa vị trí. Không thu nhỏ bao điện để ép vừa mô hình.
