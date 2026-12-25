# Bố trí mặt in 256 × 256 × 256 mm — partial-11 staging (đợt 4)

> PARTIAL/DRAFT — SIM_UNCALIBRATED. **Lệnh in ứng viên = `BED_LAYOUT_256.csv` / `BED_LAYOUT_256_PRINT_ONLY.csv`: 103 chi tiết PRINT_256, 9 mặt, 0 overlap, 0 ngoài bàn** (kiểm hình chữ nhật bao). Chưa slicer/coupon/máy/vật liệu thật, không READY_TO_PRINT; coupon giao diện đạt mới mở in chi tiết thật tương ứng.
> 40 chi tiết tier B composite **không còn trong lệnh in**: chỉ nằm ở `BED_LAYOUT_256_ENVELOPE_143.csv` (layout envelope 143 vị trí, ghi rõ chưa phát hành) cho tới khi tách vật liệu xong.
> 67/67 STL in hộp đặc nghiêm ngặt đã thay STL chế tạo thật; 10 coupon đã sửa mesh sạch degenerate/boundary/non-manifold = 0 (đợt 4, xem `COUPON_MANIFEST.csv`). Lỗ mating PROVISIONAL chờ coupon/đo kit.

- Mặt thường usable 248×248 mm, lề biên 4 mm, khe bbox tối thiểu 4 mm, brim tối đa 2 mm/mỗi phía.
- B05L/B05R 250×34 mm: dải riêng đầu mặt, 3 mm mỗi đầu, **không brim/skirt**; coupon CP-THIN FAIL thì tách 2 đoạn + sleeve.
- Hướng in: chiều mỏng nhất thẳng đứng; DR1 trục tang thẳng đứng. Support theo proxy envelope, slicer thật có thể đổi.
- Ước print-only 103 chi tiết gồm +12% purge/brim/support nhẹ: **722.1 g**; thời gian một máy khoảng **20.17 giờ** (layer 0,20, nozzle 0,4, flow PETG 8 mm³/s, TPU/POM 4 mm³/s, +12 phút/mặt; chưa gồm in hỏng, chuẩn bị thêm ~15% vật liệu). Layout envelope 143 (kể cả tier B) ước cũ 856,7 g/24,19 giờ **không phải lệnh in**.
- 5 thanh dài >256 mm đã đưa khỏi `PRINT/STL` sang `PRINT/SELF_MAKE_LONG/` (tự cắt/tách nối): C01L/R, C02L/R 380 mm, F01 300 mm — xem `LONG_PARTS_SELF_MAKE.csv`.
- Phân loại 288 chi tiết: `CLASSIFICATION_288.csv` (PRINT 103 / MAKE 102 / BUY-KIT 53 / ENVELOPE 30).

| Mặt in (print-only) | Số chi tiết | ID |
|---|---:|---|
| 1 | 5 | B05L;SHELL1;TB1;H03;A09L |
| 2 | 6 | B05R;A08;SUPM4;SUPM3L;A01L;BAT1 |
| 3 | 7 | BCK1;FUNL;H03TL;A01R;H03TR;A10;SUPBLHI |
| 4 | 10 | H02;SUPCL;CH1;SUPCR;H01R;FUNR;A03L;A09R;A01LB;SUPBRHI |
| 5 | 12 | H01L;CH2L;CH2R;A01LF;SUPBRLO;A01LT;S2JAW1;A01RT;S2JAW2;PAD2;BAT2;SUPSW |
| 6 | 13 | A03R;PAD1;PAD3;S3FA;PAD4;SUPRX;BAT1W1;PAD5;SUPM3R;BAT1W2;A08F;SUPTB1;SUPTB2 |
| 7 | 9 | A01RB;PAD6;SUPW1L;PAD7;A09LT;BAT2W1;BAT2W2;A10B;INDL |
| 8 | 39 | PAD8;A09RB;BRK1;SUPBLLO;SUPW1R;SUPRX2;A01RF;S3FB;A10T;INDR;CH0;CH3;SUPF1;F03;S3CAM;B05LHIB;A08M;SUPTB3;SUPTB4;A08R;SUPHL;SUPSHL;SUPSHR;SUPHLA;SUPHR;S3TIPA;S3TIPB;B05LLOB;B05RHIB;B05RLOB;BOSSL;BOSSR;A09RT;SUPF2;S2PAD1;S2PAD2;SUPHRA;INSL;INSR |
| 9 | 2 | SUPS1;A09LB |


## Cập nhật partial-14 (đợt 8, QA wave7)
Layout print-only hiện hành: **152 vị trí / 9 mặt 256 mm** (`BED_LAYOUT_256.csv` = `BED_LAYOUT_256_PRINT_ONLY_152.csv`), 0 overlap, 0 ngoài bàn, khe trục tối thiểu 4 mm. Mass từng dòng đã làm mới theo mass-caster-v2 (sửa stale SHELL1/A08/TB1/SUPM3L/R theo QA wave7); TB1 (115×52) và SUPTB3/4 (gusset 6×14×18) xếp lại sang mặt 9. Filament ước **913.6 g** (tổng mass layout ×1,12, gồm cả khối lượng insert nên là ước trên), **27.39 giờ** một máy (35,7 g/h + 0,2 h/mặt) — ước thô chưa slicer/profile, không phải lệnh in. Layout envelope 143 cũ giữ làm lịch sử, không phát hành. Insert chưa bản vẽ gia công, lỗ mating provisional; coupon đạt mới phát hành in.


## Cập nhật partial-15 (đợt 10, insert + offset STL, QA wave9)
Layout print-only hiện hành: **160 vị trí / 10 mặt 256 mm** (`BED_LAYOUT_256.csv` = `BED_LAYOUT_256_PRINT_ONLY_160.csv`), 0 overlap, 0 ngoài bàn, khe trục tối thiểu 4 mm. Mặt 10 thêm F01 4 nửa má 150 mm + spacer, WP2, C03L/R từ offset STL đợt 9. Filament ước **970.5 g**, **29.18 giờ** một máy — ước thô chưa slicer, không phải lệnh in. C03 khối lượng layout chỉ thân PETG 6,38 g, insert alu đế ước 3,02 g chưa gồm (BLOCKED-cấu thành). Coupon offset/insert/giao diện đạt mới phát hành in.
