# Hình học chế tạo/in — ThingBot HG-1 partial-11 candidate (sprint đợt 2)

**Nhãn:** PARTIAL/DRAFT — SIM_UNCALIBRATED. **Không READY_TO_PRINT, không tự duyệt.**
Không ghi đè release partial-10 hay candidate cơ khí. Mọi kích thước giao diện
phụ thuộc kit chưa đo đều ghi PROVISIONAL/BLOCKED trong manifest.

## Kết luận PASS/FAIL/BLOCKED

- **PASS phân loại candidate 288:** PRINT **103**, MAKE **102** (62 tự chế +
  40 composite chưa tách), BUY-KIT **53**, ENVELOPE **30**. Delta partial-11:
  M3P48 (BUY-KIT, thay M3P36), M3BR/M3SHBR composite có slot tâm 58,9–61,9 mm,
  SUPSW 20×3×16.
- **PASS xử lý hộp đặc diện in nghiêm ngặt:** candidate còn 122/170 STL hộp đặc
  12 tam giác, trong đó **67 thuộc PRINT_3D nghiêm ngặt — cả 67/67 đã có bản
  manufacturing STL** (`improved_parts/`) với channel/lỗ/slot/cửa sổ/profile
  V/capsule thật, bbox khớp kích thước khai báo **67/67**, boundary edge **0**,
  non-manifold edge **0**, hash manifest khớp file **67/67**.
- **FAIL còn lại:** 34 STL hộp đặc thuộc tầng B composite + 21 STL hộp đặc
  tự chế/envelope không phải file in; 36 chi tiết PRINT không-hộp vẫn là hình
  học envelope/frame chưa chắc đủ lỗ mating. Tầng B chưa phát hành in.
- **PASS coupon:** đủ **10 coupon STL thật** CP-BOSS, CP-SEAT, CP-TT, CP-GUI,
  CP-PUL, CP-M3A (48:20, tâm 60,34, slot 58,9–61,9), CP-S3 (tâm ngón 51/khe
  sáng 45), CP-THIN, CP-CHA, CP-JAW; xếp **2 mặt coupon** 256 mm. CP-CAS vẫn
  BLOCKED chờ đo đế caster thật nên không tạo STL bịa lỗ.
- **Lưu ý mesh coupon:** CP-SEAT/CP-TT/CP-S3/CP-THIN/CP-CHA là cụm nhiều khối
  con chạm nhau (gờ/bracket/khối trên đế); tổng boundary/non-manifold trong
  manifest là cạnh tiếp xúc/T-junction giữa các khối con, slicer phải union.
  Từng khối con là prism đóng. CP-BOSS/CP-GUI/CP-PUL/CP-M3A/CP-JAW sạch 0/0.
- **PASS layout candidate:** **143/143 vị trí, 10 mặt in, 0 overlap,
  0 ngoài bàn, 143 ID duy nhất**; SUPSW cập nhật footprint 24→20 mm.
  Ước **856,7 g** filament (+12% purge/brim/support nhẹ, chưa in hỏng; chuẩn
  bị thêm ~15%) và **24,19 giờ** một máy theo mô hình print agent
  (layer 0,20, nozzle 0,4, +12 phút/mặt). Layout vẫn gồm 40 tầng B để khóa
  envelope — chưa phải lệnh in.
- **FAIL >256 mm:** C01L/R, C02L/R ống nhôm 380 mm và F01 300 mm phải tự
  cắt/tách nối, không in nguyên khối. B05L/R 250 mm không brim là rủi ro
  cong vênh, dự phòng tách 2 đoạn + sleeve nếu CP-THIN FAIL.
- **BLOCKED:** đo kit thật (TT/servo/board/receiver/công tắc/caster/cột cờ/
  bóng/puly), coupon in thật, slicer profile/máy/vật liệu, tách 40 composite,
  bench M3/S3/tời/điện, Luật V4/BTC.

## Improved parts — thay đổi chính

- Rail/rib/post/support hộp đặc → U-channel thành 2–3 mm (A01LT/LB/RT/RB,
  A08F/M/R, A09 rails, A10T/B, SUPHL/HR, SUPM3L/R, SUPTB1–4, SUPRX, SUPS1,
  SUPF1).
- Gusset caster A01LF/RF → profile tam giác + lỗ M3, không cửa sổ đường tải.
- Khay pin/ThingBot/receiver → slot strap/bắt mạch/cửa sổ; lỗ công tắc SUPSW
  Ø10 PROVISIONAL.
- SUPW1L/R → seat 625 Ø16,1 + 4 lỗ M3; SUPCL/CR → 4 lỗ M3 không cửa sổ;
  SUPM4 → 2 slot điều chỉnh.
- S3FA/FB profile bo R5 + lỗ trục/link; S3TIP capsule; S2JAW/S2PAD rãnh V;
  CH0/CH3 lỗ bản lề + cửa sổ; FUNL/R cửa sổ giảm liệu **cảnh báo FAIL nếu
  bóng lọt/kẹt cửa sổ**, chỉ dùng sau bench đường bóng.
- Vị trí lỗ mating chưa đo kit là PROVISIONAL; không khóa lắp ghép từ các
  bản này trước coupon/đo thật.

## Composite/long bars

- `composite_split_plan.csv`: **41 dòng** (40 tầng B + F01) — thân PETG in sau
  coupon giao diện + insert alu/POM/EVA/steel tự chế riêng; BLOCKED phát
  hành trước khi tách vật liệu.
- `long_parts_self_make_partial11.csv`: **40 dòng** dài ≥150 mm tự chế hoặc
  ≥200 mm mọi route, sắp giảm dần; 5 chi tiết >256 mm ở đầu danh sách.

## File

Thư mục `hidden_files/sprint-5h-25-12-2026/manufacturing/`, trên máy Mỹ,
chưa Drive, một bộ hiện hành, không ghi đè release:

- `REPORT.md`, `verification.json`, `build_manufacturing.py` (tái lập toàn bộ;
  cần `pip install mapbox-earcut`, bản sprint cài ở `/tmp/mfg_deps`)
- `classification_partial11_288.csv`, `audit_stl_partial11_170.csv`
- `coupons/` 10 STL + `coupon_manifest.csv` + `coupon_plate_layout.csv`
- `improved_parts/` 67 STL + `improved_parts_manifest.csv`
- `composite_split_plan.csv`, `long_parts_self_make_partial11.csv`
- `bed_layout_256_partial11.csv`, `plate_summary_partial11.csv`

## Một việc gỡ chặn

Đo kit thật rồi in coupon theo thứ tự CP-BOSS/CP-SEAT → CP-TT/CP-GUI/CP-PUL →
CP-M3A/CP-S3/CP-THIN → CP-CHA/CP-JAW (CP-CAS sau đo đế caster); coupon giao
diện nào đạt mới mở in chi tiết thật của giao diện đó và tách composite
tương ứng. Chưa xong thì gói này là ứng viên chế tạo có hình học thật cho
67 chi tiết in hộp đặc + coupon, chưa phải READY_TO_PRINT.
