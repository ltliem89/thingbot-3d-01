# Bản vẽ gia công insert — composite/climb partial-14

Nhãn: **PARTIAL/DRAFT — SIM_UNCALIBRATED**. Trên máy Mỹ, chưa Drive, một bản ứng viên.
Không READY_TO_PRINT / READY_TO_COMPETE / hợp lệ thi, không tự duyệt.
Mọi lỗ mating kit/xà chưa đo ghi **PROVISIONAL/BLOCKED** — không gia công chốt,
không mua chốt trước coupon/fixture và đo kit/xà thật. Vật liệu/khối lượng chờ BTC-15.

Nguồn: `../composite-climb-stl/split_manifest.csv` (62 dòng: 40 tier B + 19 climb mới
+ 3 climb sửa đổi) và hình học `build_composite_climb.py`. Sổ chi tiết từng insert:
`INSERT_REGISTER.csv` (101 dòng, 136 cái lắp). DXF tấm phẳng trong `dxf/` (33 file,
đơn vị mm), STL tham chiếu trong `stl_insert_ref/` (81 file). STL lò xo là **bao hình**,
không phải hình học dây lò xo để chế tạo.

## 1. Lớp dung sai chung (PROVISIONAL, chốt sau coupon)

| Lớp | Dung sai |
|---|---|
| ALU_PLATE | biên ±0.20; dày ±0.10; vị trí lỗ ±0.15; lỗ khoan +0.10/0; seat doa H7 PROV; phẳng 0.20; via 0.2–0.5 |
| ALU_TURN | OD ±0.05; bore H7 PROV; dài ±0.10; đồng tâm 0.05 |
| POM_TURN | OD ±0.05; đáy rãnh ±0.05; bore H7 PROV; rộng ±0.10; đảo 0.10 |
| POM_PAD | dày ±0.05; biên ±0.15; khe lắp 0.15–0.30/side bench |
| STEEL_PIN | D g6 PROV; dài ±0.20; thẳng 0.10; vát đầu 0.5×45° |
| STEEL_PLATE | biên ±0.15; dày ±0.10; vị trí lỗ ±0.10; lỗ +0.10/0 |
| EVA | biên ±0.50; dày ±0.20; lỗ ±0.30 |
| SPRING | OD/dài tự do ±0.5 PROV; lực tại chiều dài làm việc **BLOCKED bench**, không chốt k trước fixture |
| CABLE | dài cắt **BLOCKED fixture**; đầu bấm kéo thử tải |

Vật liệu PROV: nhôm 6061-T6, POM-C, EVA dán keo, thép 304/carbon, dây lò xo thép.
Chưa khẳng định hợp lệ vật liệu/khối lượng (BTC-15).

## 2. Nhôm — tấm/thanh/hub (48 cái lắp)

- **Hub lái CP1/CP2:** OD24×dài14, bore D6 PROV (trục TT chưa đo), rãnh then 3×4 PROV,
  vít chí M3 ngang tâm. Gate CP-TT + CP-BOSS/CP-SEAT.
- **Tấm đế caster CBR1/CBR2:** 34×32×dày2, 4 rãnh M4 dài12 rộng4.2 tại (±9,±8).
  Không khoan lỗ cố định trước khi đo đế caster. Gate CP-CAS **BLOCKED** (chưa tạo
  coupon vì chưa đo đế) + cân 4 điểm. DXF có sẵn.
- **Tấm khóa M3BR:** 80×20×dày2, 2 rãnh khóa dài16 rộng4.2 tại x±18, tâm trục điều
  chỉnh 58.9–61.9 mm, vít khóa M3 + long đền răng cưa. Gate CP-M3A.
- **Thanh kẹp đai PADCL1–8:** 150×8×dày1.5, 5 lỗ D3.2 tại x −72/−36/0/36/72, số lượng 8.
  Gate bench kẹp đai GT2 (trượt đai, 100 chu kỳ thử). DXF 1 loại dùng cho 8 thanh.
- **Cầu neo FANCHBR:** thanh 68×8×dày3, lỗ D4.2 tại x −28/0/28, 2 rãnh dài16 rộng4
  tại x±14 + mắt neo thép 20×12×dày3 lỗ D4.2 PROV. Gate CP-CABLE-01/02.
- **Tấm bracket cùng hình chịu lực** (DXF từng tấm, 4 lỗ D3.2 cách mép 5, seat tâm PROV):
  MPULBRL/R 34×24×2 seat D5; HOOKEARL/R 26×36×2.5 seat D8; PAWEAR1/2 30×24×1.5 seat D5;
  BRKBR 30×24×2 seat D5; S3BR/S5BR 34×34×3 và 54×48×3 seat D10; S1BR/S1SHBR 36×36×3
  seat D16; S4BR 54×48×3 seat D10; F02BR 44×36×2.5 seat D16; JBR 44×44×2.5 seat D16;
  ROLBR 36×36×2.5 seat D16; M3SHBR 44×16×2.5 rãnh seat dài26 rộng12 seat D16 PROV.
  Tải chính qua tấm nhôm/chốt; seat bi/trục chưa đo nên chưa chốt doa.
- **Thanh nối cột climb:** DEP_GBR 28×10×3 lỗ D3.2 tại x±9; DEP_GBR2 12×10×3 lỗ tâm;
  UP_TIE 84×10×3 lỗ đầu x±37 + lỗ neo cáp D4.2 tại x−16; UP_TIE_STUB_L/R 20×16×3 lỗ tâm.
  Gate fixture cột–tời–móc.
- **Hub S5 (S5CAM, S5_PINDRUM):** OD16×dài10, bore trục S5 PROV (thân đĩa D34/D40×6
  bore D8 PROV), 2 vít M3 tại r11. Không chốt bore trước khi đo trục/horn S5 thật.
  Gate CP-PIN-01 + fixture profile cam −40..−35°.
- **Doubler boss chốt PIN_BOSS_L/R:** 24×20×dày3, lỗ dẫn D6.4 tâm, 4 lỗ đinh tán D3.2
  tại (±8,±6), đinh tán D3×4/boss. Gate CP-PIN-01/02.

## 3. POM — tiện/đệm (28 cái lắp, gồm vòng seat)

- **Đệm dẫn hướng cột GUIDE/GUIDE2:** 4 đệm/mặt trong. GUIDE lớn: đệm 13.4×14×dày2,
  kênh vuông 15.4 PROV; GUIDE2 nhỏ: 10.4×8×dày2, kênh 12.4 PROV. Khe 0.15–0.30/side
  bench, ống cột chưa đo. Gate CP-MAST-01 + CP-GUI (lực duỗi, stick-slip ≤5 mm, play).
- **Puly động GPUL1:** OD30×rộng8, đáy rãnh D24 rộng3.2, bore D5 PROV + chốt thép D5×20.
- **Con lăn S5FOL:** OD12×rộng6, đáy rãnh D10 rộng3, bore D4 PROV + chốt D4×14.
- **Tang vươn DEP_SPOOL:** bích OD24×rộng14, đáy rãnh D13.5 rộng9.4, pitch r7.5,
  bore D8 PROV; cáp D1.5 một lớp, đồng trục tang nâng DR1 pitch r15 tỉ lệ 2:1.
- **Puly dẫn DEP_GUIDE:** OD16×rộng8, đáy rãnh D13 rộng3, bore D5 PROV + chốt D5×18.
- **Vòng seat/bi:** OD10/OD16 theo bracket, rộng = dày tấm+3 PROV, **ID trục chưa đo
  BLOCKED** — không chọn mã bi tiêu chuẩn trước khi đo trục.

## 4. EVA (2 cái)

Đệm TOP1L/R: 20×72×dày1, 2 lỗ D3.2 tại y±28, dán mặt dưới ngón gạt 1.5 mm.
Độ cứng/mài mòn BLOCKED bench đường bóng (CP-S3). DXF có sẵn.

## 5. Thép — chốt/trục/latch/neo

- **Trục tang nâng DR1:** D8 PROV × dài36 (tang rộng22 + 7 mỗi bên PROV), then/vít chí PROV.
  Tang rãnh đáy D28 pitch r15 cáp D2.
- **Chốt seat bracket:** D5/D8 PROV, dài = dày tấm+16 PROV, vòng giữ/vít chặn PROV.
- **Chốt cột PINL/PINR:** thân D6×dài20, đầu D10×dày4, lỗ cáp D3.2 ở đầu; hành trình
  rút 6.0 mm (đầu chốt x46→52). Gate CP-PIN-01/02.
- **Chốt cang PIN_YOKE_L/R:** D6×dài18 PROV, lỗ yoke D6.4, rãnh lost-motion ≥5 mm.
- **Ngón latch C07/C07R:** tấm thép 36×14×dày6, khía móc + vát đầu cam PROV, lỗ trục
  D4.2, chốt trục D4×16. **Tiết diện xà Đất chưa đo BLOCKED** — không chốt khía móc
  trước khi đo xà; CP-LATCH-01 chỉ là ma trận rãnh giả định để thử.
- **Tăng-đơ neo DEP_ANCHOR:** ren M4 PROV, chỉnh ±6 mm, lỗ neo D4.2, cáp D1.5.
- **Cáp/Bowden (cắt sau fixture, envelope không phải dài cắt chốt):** DEP_CABLE 319,
  DEP_CABLE2 281.7, BOWDEN_L 195, BOWDEN_L_IN 92, BOWDEN_SYNC 136 mm PROV + dư cắt;
  bán kính uốn Bowden ≥40 PROV. Đầu bấm kéo thử tải.

## 6. Lò xo (9 cái, mọi lực/k BLOCKED bench)

| Vị trí | Spec PROV | Gate |
|---|---|---|
| PIN_YOKE_L/R nối tiếp nhẹ | OD≤9, hành trình ≥5, k BLOCKED | CP-PIN-01/02, kéo thừa qua hard-stop 6.0 |
| PIN_BOSS_L/R chốt nén | OD≤9.5, ID≥6.5, hốc D10 sâu6, lực snap BLOCKED | CP-PIN-01/02 |
| PINL/PINR đẩy chốt | OD≤9.5, ID≥6.5, lực đẩy/snap BLOCKED | CP-PIN-01/02 (dùng chung hốc boss nếu fixture xác nhận — tránh mua trùng) |
| DEP_ANCHOR nối tiếp | k≈2 N/mm PROV, hành trình ≥12, preload BLOCKED | CP-CABLE-02 |
| C07/C07R latch | xoắn/kéo PROV, lực đóng BLOCKED | đo xà + fixture treo/mất điện, chỉ thị đỏ/xanh không giả xanh |

## 7. Cổng coupon — thứ tự mở gia công

1. Đo kit/xà thật (trục TT/S5, seat bi, đế caster, ống cột, tiết diện xà Đất).
2. In coupon giao diện cũ (CP-BOSS/SEAT/TT/GUI/PUL/M3A/S3/THIN/CHA/JAW; CP-CAS sau đo đế)
   + 7 coupon leo (CP-PIN-01/02, CP-CABLE-01/02, CP-MAST-01, CP-LATCH-01, CP-OFFSET-01).
3. Fixture cột–tời–móc FX-CLIMB-01: hành trình/lực nhả chốt hai bên ở −35°, profile cam,
   lực duỗi, tốc độ/dòng M4 hai tỉ số, giữ tải mất điện, latch/chỉ thị.
4. Giao diện nào đạt mới chốt lỗ mating và phát hành gia công insert của giao diện đó;
   chưa đạt giữ PROVISIONAL/BLOCKED, không mua/gia công chốt.

Chi tiết từng dòng + gate: `INSERT_REGISTER.csv`, `COUPON_GATE_INSERT.csv`.
BOM tổng hợp + dự phòng PROV: `INSERT_BOM_TONG_HOP.csv` (64 loại).
Audit file/hash: `audit_insert.csv`, `verification.json`.
