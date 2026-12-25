# BÁO CÁO TỔNG THỂ THINGBOT HG-1 — BÀN GIAO CODEX

Ngày: 25/12/2026. Repo: https://github.com/ltliem89/thingbot-3d-01 (`ltliem89/thingbot-3d-01`), nhánh `main`, commit nền partial-16: `40a3a405545aae9e40a3aee056199e8a80ab7d23`.
Chủ dự án: Lê Thanh Liêm. Đội Thanh Hoả, FPT Hậu Giang, FANROC Robotics THCS 2026–2027.

> Mục đích file này: Codex đọc một file là nắm toàn bộ dự án, không đọc lại từ đầu. Chỉ mở file chi tiết khi sửa đúng cụm đó.

## 1. Nhãn trạng thái — không được phá

- Bản hiện hành: **R4-partial-16-round2-box-envelope-candidate**.
- Nhãn bắt buộc: **PARTIAL/DRAFT — SIM_UNCALIBRATED**.
- Chưa hợp lệ thi, chưa sẵn sàng in toàn robot, chưa cân/bench/coupon/nguyên mẫu thật.
- **TRAVERSE/Nước FAIL**, khóa kế hoạch leo Đất. Không mở Nước khi chưa có cơ cấu traverse + bench.
- Khối lượng/caster/M3 là số giấy/ước lượng coupon-gated, không phải số thật.
- Một bản hiện hành duy nhất; bản cũ ghi superseded, không để hai số mâu thuẫn cùng là hiện hành.
- Chắc chắn quan trọng hơn tốc độ: không khẳng định PASS khi chưa có bằng chứng; phân biệt PASS-SỐ / FAIL / BLOCKED.

## 2. Nhiệm vụ robot

Học sinh lái PS2. Trận: 10 giây xả bóng + 180 giây thi + 5 giây ổn định.
Robot phải: di chuyển tốt trên EVA mềm lún khoảng 2 mm, thu/chứa tối đa 8 bóng Ø40, xả đúng rãnh/màu, cắm cờ, leo xà Đất, giữ ổn định khi mất điện.
Chiến thuật chính: 2 vòng chất lượng + cờ + leo Đất. Mốc cạnh tranh giấy: vòng P90 ≤60 s, tổng P90 ≤165 s, cờ Đất ≤115 s, móc Đất ≤133 s, thu 8 bóng trung vị ≤13 s / P90 ≤18 s.

## 3. Cấu hình chốt

- 2 bánh vàng Ø65 lái vi sai, mỗi bánh 1 TT vàng 1:120.
- 2 bánh xe xoay 360° đa năng mini Đồ Sáng Tạo phía trước: cao tổng 35 mm, bánh ghi Ø12,5×24 mm, đế thép 37×32 mm, lỗ Ø4, 32 g/cái, chịu lực công bố 10 kg/cái, không kèm vít. Liêm duyệt 25/12/2026, thay caster cầu Ø25.
- Tổng 4 TT vàng: 2 lái, 1 băng bóng M3, 1 tời M4.
- 5 servo: S1 MG996R máng/xả, S2 SG90 kẹp cờ, S3 SG90 cổng xả, S4 MG996R tay cờ, S5 MG996R leo/móc.
- 1 mạch ThingBot, 1 bộ PS2, đúng 2 pin 18650 nối tiếp, công tắc nguồn bắt buộc.
- Không MG90S, không UBEC, không driver motor, không tụ/mạch phụ, không tăng/hạ áp. Motor/servo đấu trực tiếp ThingBot.
- Khóa leo cơ khí dương; S5 không được là bộ phận duy nhất giữ tải, không giữ cóc mở khi mất điện.
- Khổ in thiết kế 256×256×256 mm.

## 4. Luật gốc đã đọc

Nguồn: Google Docs “FANROC 2026 - Luật thi đấu Bảng Robotics.docx”, bản cập nhật 08/12/2026. Chi tiết: `KICH-THUOC-SUY-RA-TU-MANG.md`.

- Xuất phát: 300 rộng × 300 dài × 500 cao mm, lá cờ đặt sẵn không tính kích thước, không nạp bóng trước.
- Khi thi: chỉ mở một chiều tới tối đa 500 mm, chiều còn lại ≤300 mm, cao mở rộng ≤850 mm tính cả cơ cấu bám xà.
- Khối lượng không giới hạn nếu không hư sân. Mốc 2.400 g là nội bộ.
- Sân 2.400×2.400 mm, rào cao 300 mm, mặt EVA.
- Núi khoảng 400×400 mm, cao 160 mm; rãnh 1/2/3 cao 15/95/130 mm; lỗ cờ Ø45 sâu 45 mm.
- Bóng bàn Ø40 mm, 100 cam + 200 xanh.
- Cờ dài 70–100 mm, tỉ lệ 2:3, cột 120–150 mm, nghiêng sau cắm ≤45°.
- Xà dài 1.300 mm, cao 650 mm; Đất khoảng 430 mm, Nước khoảng 870 mm; phải bám Đất rồi traverse Nước, rơi leo lại từ Đất.
- Điện: servo chỉ SG90/MG996R tối đa 5; TT vàng tối đa 4; đúng 2×18650; 1 ThingBot; 1 PS2; không driver/tăng-hạ áp; cảm biến phải cắm/lấy nguồn ThingBot.
- Mâu thuẫn còn lại: hình 15 vẫn ghi cao xuất phát 850 mm; tiết diện xà, độ sâu/rộng rãnh, kích thước hộp phân phối, rail servo ThingBot chưa có số. Cần BTC xác nhận, không tự chốt.

## 5. Partial-16 hiện tại — số chính

- 345 chi tiết model. Bao gập **290,0 × 454,0 × 296,0 mm** (rộng×cao×sâu), z −160..+136.
- Khối lượng ước **2.394,03 g** coupon-gated, chưa cân. Giảm khối lượng 53 g ở chi tiết không chịu tải chính, độ cứng coupon BLOCKED.
- CG ước **[0,73; 141,78; −25,78] mm**. Tải caster ước **29,48%**, mục tiêu 29±1%, chưa cân 4 điểm.
- Caster trục x=±124, z=80, mặt gá y=35, shim 0/0,5/1,0/1,5 mm, bao quét guard Ø42 với trail giả định ≤21 mm. **BLOCKED đo trail/càng/lỗ thật**; trail thật >21 mm phải đưa trục vào trong.
- PET comb đáy y=4,0 mm; thanh khung dưới đáy y=6,0 mm. Nền lún 2 mm còn khe lần lượt 2 và 4 mm.
- Bao điện/máng dây giao đường bóng/băng/con lăn: 0 cặp AABB. Vòng quét caster giao chi tiết cố định: 0 cặp, không vượt nửa rộng 145 mm.
- Puly thị trường: tời **20:60**, băng **36:36**, M3 **48:20**. M3 giấy 0,226 m/s, bench tải/dòng/nhiệt/kẹt BLOCKED.
- Máng dây U trống 15×15 mm, 7 đoạn, 16 mốc giữ dây. Vòng bi 625 bổ sung cho băng/con lăn/tang/puly/móc/máng/S1 trong model.

## 6. Bao điện trừ hao — không thu nhỏ

Liêm chốt: mạch điện trừ hao/lấy cái lớn. Không thu nhỏ bao để ép vừa mô hình.

| Cụm | Bao thiết kế |
|---|---:|
| ThingBot Core+Shield | 90×90×45 mm, khay/gá 120×100 mm |
| Đầu thu PS2 | 60×45×25 mm |
| Công tắc nguồn | 30×25×20 mm |
| Mỗi đế pin 18650 + dây/strap | 24×75×28 mm |
| Mỗi TT vàng | 80×40×30 mm |
| Mỗi MG996R + horn/dây | 60×30×55 mm |
| Mỗi SG90 + horn/dây | 38×20×42 mm |
| Máng dây | trống ≥15×15 mm, uốn ≥30 mm, chừa ≥20 mm trước đầu nối |

Dây điện: máng U dọc khung, tai luồn dây rút/móc C mỗi 80–100 mm, tại góc cua và cách đầu nối 20–30 mm, vòng chùng qua khớp động S1/S4/S5/cột, nhãn hai đầu M1–M4/S1–S5/PS2/BAT/SW, tháo sửa được, không lọt đường bóng/băng/caster/tời.

## 7. Linh kiện thật

Bảng 45 linh kiện DOCX đã lập tên/công dụng/hình ảnh/thông số/nguồn; Liêm duyệt từng món, món cần đổi tìm tiếp. File đối chiếu: `DANH-SACH-THIET-BI-CODEX-PARTIAL16.md` (45 dòng) và `SAN-PHAM-MUA-THAT-25-12-2026.md`.
Kết luận: hầu hết linh kiện có bán tại Việt Nam; không một cửa hàng đủ toàn bộ; phương án ThingEdges + Hshop + Shopee/Lazada. Cụm chính tạm tính 1.864.000 đ, toàn giỏ ước 2,5–3,2 triệu đ chưa giao hàng. Chưa mua/đặt hàng/gửi RFQ.
Puly GT2 có sẵn răng phổ biến 16/20/25/30/36/40/48/60/80T đai 6 lỗ 5; không giữ cứng răng hiếm.

## 8. Bản in chi tiết partial-16

Thư mục `partial16-print/`: 20 STL phần sửa + coupon, layout 52 bản in/3 mặt 256×256, bảng chi tiết, hướng dẫn lắp.
STL: gá caster L/R, shim 0,5/1,0/1,5, thanh khung dưới, PET holder, khay ThingBot, máng dây thẳng/góc R30, tai dây rút, móc C, đế vòng bi 625 băng/con lăn/tang, 4 coupon caster/khay/máng/khớp.
Kiểm: 20/20 watertight, 0 non-manifold, bbox lớn nhất 210 mm, layout 0 chồng lấp, khối lượng ước 317,3 g gồm coupon/shim dự phòng.
STL nhị phân trong repo ở `partial16-print/STL.tar.gz.b64`, khôi phục: `python3 partial16-print/restore_stl.py`.
Giới hạn: STL toàn robot vẫn là bộ partial-15 trong `project/`; partial-16 chưa sinh lại toàn bộ STL 345 chi tiết. Coupon phải đạt trước khi in chi tiết thật.

## 9. Sổ khớp và nghiệm thu

- `partial16-docs/SO-KHOP-PARTIAL16.md`: 28 cụm K01–K28, loại khớp, trục/vòng bi 625 hoặc bạc POM, giữ hai chiều, chống xoay, backlash, tháo bảo trì, coupon PASS/FAIL.
- `partial16-docs/BANG-THONG-SO-PARTIAL16.md`: bảng thông số đối chiếu Luật/bao điện/caster/nền mềm/puly.
- `partial16-docs/CHECKLIST-NGHIEM-THU-PARTIAL16.md`: 41 mục, 6 cổng trước in → coupon → lắp → bench → chạy EVA → đóng gói.
- Mọi trục quay liên tục/chịu tải: vòng bi mini 625 (5×16×5) hoặc bạc POM có lý do, đế Ø16–16,1, vai/nắp/vòng hãm, giữ trục hai chiều, khe dọc trục, tháo thay được. Boss ghi bearing seat chưa tính là đã đặt vòng bi.
- Khớp chưa chắc chắn chế tạo/thi khi chưa coupon tải/chu kỳ, dung sai/backlash, giữ đầu trục, spline servo, double-D TT, khe cột telescopic, Bowden/ferrule/lò xo bench.

## 10. Chuyển động nền mềm lún 2 mm

Chi tiết: `THAM-DINH-DI-CHUYEN-NEN-MEM-LUN-2MM-25-12-2026.md`.
- Mỗi caster chịu khoảng 0,34 kg, tải tĩnh PASS-SỐ.
- Đi thẳng PASS-SỐ: cản lăn ước 0,83–1,66 N, mô-men mỗi TT lái 0,14–0,28 kg·cm.
- Quay tại chỗ BLOCKED: ma sát ngang EVA cao có thể cần tới 1,10 kg·cm/TT, chưa cộng sụt áp.
- Qua gờ 2 mm BLOCKED bench; gờ núi 15 mm không đâm/leo, dừng trước núi.
- Điều khiển: ramp tăng tốc, creep khi quay tại chỗ, tránh đảo tiến–lùi tức thời, caster cần thời gian xếp hướng khi lùi.

## 11. Ưu tiên chế tạo

Thứ tự Liêm chốt: đúng nguyên lí vật lí → khung chắc/vận hành ổn định → dòng bóng hợp lí/điều khiển tốt → cuối cùng ít vật liệu/nhẹ.
- Thành: đường bóng lăn 1,5 mm, vùng cứng 2 mm, dầm/khung tới 3 mm; lỗ giảm khối lượng có gân chỉ ở vùng không chịu lực; không khoét chân motor/caster/servo/tời/cột.
- Dính liền được thì một khối; chỉ tách để lắp/đưa vào/in được; ít support, ít vật liệu, đúng luật, dáng hiện đại.
- Bóng không kẹt/vướng, truyền động đầy đủ, không bộ phận tự quay lơ lửng, không cạnh sắc.
- Vật liệu khối lượng thấp nhưng cứng, chịu va đập: ưu tiên PETG cho khung/chi tiết va đập, PLA chỉ chi tiết cứng ít va đập, POM bạc/trượt, nhôm/thép mỏng tại điểm tải/khóa, EVA đệm va chạm. Mọi giảm khối lượng phải kèm tính độ cứng/va đập và coupon.

## 12. Việc còn BLOCKED — không tự bịa

1. Trail/càng/pitch lỗ caster thật; chênh lún caster/bánh lái trên EVA thật.
2. Kích thước thật ThingBot/PS2/pin/TT/servo, horn sweep, đầu nối, rail servo/dòng/sụt/reset.
3. Căn trục nối dài TT lái M1/M2; backlash/dung sai khớp; spline/double-D; cột telescopic; Bowden/ferrule/lò xo.
4. Đai puly 20:60/36:36/48:20: chiều dài, căng, trượt, mòn, mô-men/dòng/nhiệt M3 và tời.
5. Coupon độ cứng phần giảm khối lượng; cân khối lượng/CG/caster 4 điểm.
6. Bench thu/xả bóng, S3 đúng một bóng, cờ, khóa leo/mất điện, PS2 failsafe, quay tại chỗ/qua gờ EVA.
7. BTC xác nhận mâu thuẫn Luật, tiết diện xà, rãnh, hộp phân phối, biến thể/dự phòng điện.
8. Sinh STL toàn bộ partial-16, slicer profile thật, nguyên mẫu, 20 trận luyện.

## 13. Cấu trúc repo

- `index.html`, `model.json`, `sim.js`, `vendor/three.module.js`: trang 3D partial-16 deploy Vercel từ gốc.
- `partial16/`: model + script + báo cáo kiểm số.
- `partial16-print/`: STL phần sửa nén + layout + bảng chi tiết + hướng dẫn lắp.
- `partial16-docs/`: sổ khớp, bảng thông số, checklist, handoff.
- `project/`: gói partial-15 text, STEP toàn robot dạng `.step.gz.b64`, khôi phục `python3 project/CAD/restore_full_step.py`.
- `BINARY-MANIFEST.csv`: 204 file nhị phân partial-15 chưa trong repo.
- Báo cáo gốc: `KICH-THUOC-SUY-RA-TU-MANG.md`, `KIEM-DINH-BAN-VE-THEO-THONG-SO-25-12-2026.md`, `SAN-PHAM-MUA-THAT-25-12-2026.md`, `THAM-DINH-DI-CHUYEN-NEN-MEM-LUN-2MM-25-12-2026.md`.
- `AGENTS.md`: quy tắc không được phá. `CODEX-HANDOFF.md`: handoff partial-16.

## 14. Cách Codex làm việc

1. Đọc file này + `AGENTS.md` + `CODEX-HANDOFF.md` trước. Chỉ mở file chi tiết của cụm đang sửa.
2. Mỗi đề xuất cải tiến phải có: vấn đề, bằng chứng/số hiện tại, phương án, tính toán, tác động khối lượng/CG/caster/bao/điện/đường bóng, rủi ro, coupon/bench chứng minh, tiêu chí PASS/FAIL.
3. Không tự duyệt việc của mình: sửa xong phải kiểm độc lập bằng script/số/render/STL audit.
4. Sửa mô hình phải kiểm: bao, khối lượng/CG/caster, giao thoa, đường bóng, truyền động, khóa leo, khe gầm lún 2 mm, STL đóng/bbox/hướng lắp, trang 3D tải mới.
5. Không đổi cấu hình chốt, không thêm thiết bị ngoài Luật, không thu nhỏ bao điện, không mở Nước, không gọi PASS thật khi thiếu bench.
6. Ưu tiên chắc chắn: truyền động mượt, lấy bóng trơn tru, điều khiển không giật/reset, vật liệu nhẹ nhưng cứng/chịu va đập, tháo sửa nhanh.
7. Báo cáo cuối mỗi vòng: đã sửa gì, số trước/sau, file đã đổi, kiểm chứng đã chạy, còn FAIL/BLOCKED gì, một việc gỡ chặn tiếp theo.
