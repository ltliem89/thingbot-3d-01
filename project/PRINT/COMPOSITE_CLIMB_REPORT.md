# Đợt 7 — Tách composite tier B + climb-v3.1 thành STL/MAKE

Nhãn: **PARTIAL/DRAFT — SIM_UNCALIBRATED**. Không READY_TO_PRINT, không tự duyệt.
Trên máy Mỹ, chưa Drive. Không ghi đè staging/release.
Mọi kích thước giao diện kit/xà chưa đo ghi **PROVISIONAL/BLOCKED** trong manifest;
không bịa số đo thật (bore trục TT/S5, seat bi, đế caster, tiết diện xà, profile cam).

Chạy lại: `PYTHONPATH=/tmp/mfg_deps python3 build_composite_climb.py`

## Phạm vi và kết quả

| Nhóm | Số | Kết quả |
|---|---:|---|
| Tier B composite | 40 | 38 thân PETG in thật + insert MAKE; 2 POM tiện (GPUL1, S5FOL) |
| Climb-v3.1 mới | 19 | 11 thân PETG + insert; 2 POM tiện (DEP_SPOOL, DEP_GUIDE); 1 thép cắt (C07R); 5 cáp mua/cắt không STL |
| Climb sửa đổi thêm | 3 | PINL/PINR/C07 thép cắt (DR1, S5CAM đã trong tier B) |
| **Tổng dòng tách** | **62** | **49 STL in + 8 STL MAKE tham chiếu + 5 cáp không STL** |

- Thân in PETG có hình học thật: lỗ seat/vít, rãnh điều chỉnh (M3BR tâm trục
  58.9–61.9, CBR rãnh đế caster, M3SHBR rãnh seat), cửa sổ giảm liệu, kênh
  vuông + hốc đệm POM (GUIDE), rãnh cáp pitch r15 (DR1), bậc detent cam
  (S5CAM), tang chốt pitch r20 + lỗ neo detent −40/−35/0/25/50
  (S5_PINDRUM), rãnh lost-motion (PIN_YOKE), hốc lò xo (PIN_BOSS/DEP_ANCHOR),
  lỗ neo cáp x−16 (UP_TIE), lỗ vít tại x±72 (PADCL1–8).
- Insert MAKE ghi rõ từng dòng trong `split_manifest.csv`: tấm/thanh alu cùng
  hình, đệm POM/EVA, trục/chốt thép, hub alu, lò xo, tang-đơ. Tải chính qua
  insert/chốt, thân PETG định vị — chưa bench nên chưa khẳng định bền.
- STL MAKE tham chiếu chỉ để tiện/cắt (POM: GPUL1, S5FOL, DEP_SPOOL,
  DEP_GUIDE; thép: C07, C07R, PINL, PINR), không phát hành in FDM chịu tải.
- Cáp/Bowden 5 dòng không STL: cắt sau fixture, ghi rõ trong manifest.

## Coupon climb

7 coupon STL trong `coupons/`, xếp 1 mặt 256 (`coupon_plate_layout.csv`):
CP-PIN-01/02, CP-CABLE-01/02, CP-MAST-01, CP-LATCH-01, CP-OFFSET-01.
CP-LATCH-01 là ma trận rãnh 10/14/18/22 **giả định để thử**, không phải tiết
diện xà thật. FX-CLIMB-01 fixture tích hợp vẫn BLOCKED dựng thật.
Coupon nào đạt mới mở in/lắp chi tiết thật của giao diện đó.

## Bed layout print-only cập nhật

`bed_layout_256_print_only_capnhat.csv`: **152 vị trí / 9 mặt** =
103 PRINT cũ + 38 thân tier B + 11 thân climb mới. Khe bbox tối thiểu 4 mm,
0 overlap, 0 ngoài bàn (kiểm độc lập lại từ CSV). B05L/R dài 250 mm vẫn rủi
ro không brim như cũ. Filament ước ~924 g (+12%, tính cả khối lượng insert
nên là ước trên), ~27,7 giờ một máy — ước thô, chưa slicer/profile thật,
chưa in hỏng. Đây là layout ứng viên sau coupon, không phải lệnh in.

## Audit mesh

64 file STL (49 in + 8 MAKE + 7 coupon), audit từ file trong
`audit_mesh.csv` kèm SHA-256/bytes: boundary **0**, non-manifold **0**,
degenerate **0**. Sai bbox lớn nhất 0,36 mm (S5CAM bậc cam cắt giảm bao;
đĩa tròn đa giác 96 cạnh sai <0,02 mm). Đầu chốt PINL/R D10 vượt envelope
thân chốt 6 mm đã ghi rõ (bbox thiết kế 20×10×10). Coupon CP-PIN-01/
CP-CABLE-01/CP-MAST-01 nhiều component là mẫu thử tách nhau có chủ đích.

## PASS / FAIL / BLOCKED

- **PASS-SO:** tách 62/62 dòng có route rõ; 49 STL in + 8 STL MAKE + 7 coupon
  mesh sạch 0/0/0; layout 152/9 mặt 0 overlap/ngoài bàn.
- **FAIL:** chưa đạt gói in hoàn chỉnh — insert chưa có bản vẽ gia công chi
  tiết, lỗ mating PROVISIONAL, chưa slicer/coupon in thật, mass climb chưa
  offset vẫn FAIL 2.400 g (ngoài phạm vi đợt này).
- **BLOCKED:** đo kit (trục TT/S5, seat bi, đế caster), đo xà Đất, profile
  cam −40..−35°, lực Bowden/latch, coupon + fixture cột–tời–móc, cân
  4 điểm, Luật V4/BTC.

**Một việc gỡ chặn:** đo kit + xà, in 7 coupon climb + coupon giao diện cũ
theo thứ tự, fixture cột–tời–móc; giao diện nào đạt mới chốt lỗ mating và
phát hành in thân tương ứng.

## File

- `build_composite_climb.py` — script tái lập toàn bộ
- `split_manifest.csv` — 62 dòng tách PRINT/MAKE/cáp + insert + gate
- `stl_print/` 49 STL · `stl_make_reference/` 8 STL · `coupons/` 7 STL
- `coupon_climb_manifest.csv`, `coupon_plate_layout.csv`
- `bed_layout_256_print_only_capnhat.csv`, `plate_summary_capnhat.csv`
- `audit_mesh.csv`, `verification.json`
