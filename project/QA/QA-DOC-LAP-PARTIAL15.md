# QA độc lập partial-15 — ThingBot HG-1 sprint 5 giờ (25/12/2026)

Không tự duyệt. Nhãn giữ **PARTIAL/DRAFT — SIM_UNCALIBRATED**, chưa đạt sản phẩm/bản in hoàn thành, không READY_TO_PRINT/COMPETE/hợp lệ thi. Gói trên máy Mỹ, chưa Drive, toàn xe mẫu số. QA tự tính lại từ file (`qa_partial15.py`), không tin số báo cáo merge.

## Số QA tự kiểm lại — khớp báo cáo merge

- Cây staging **671 file**, ZIP **671 entry**, `testzip=None`, SHA-256 `8df2e6c728b8b74879ecf436818385f8f3b8b50dbc7ebeb5a6245b21a96d6d13` (7.690.809 bytes); ZIP khớp đĩa 671/671 nội dung, không thiếu/thừa. MANIFEST **670 entry** hash/bytes khớp 670/670 (file thứ 671 là chính MANIFEST.json — đúng quy ước).
- Model/part-map/BOM/classification **307/307 ID** duy nhất, khớp nhau; STEP toàn xe **307 MANIFOLD_SOLID_BREP + 307 CLOSED_SHELL ×2 tư thế**, 0 OPEN_SHELL; 170 STEP chi tiết.
- Spec **427 dòng**: PASS-SO 158 / **FAIL 1** (TRAVERSE/Nước, traverseEnabled=false khóa cứng) / BLOCKED 267 / PARTIAL-DRAFT 1.
- Mass tự cộng từ model = part-map = **2.364,73 g coupon-gated chưa cân** (chưa offset 2.414,73 g FAIL 2.400; +8 bóng giả định 2,7 g = 2.386,33 g), CG **−4,24/138,83/−24,40 mm**, caster tự tính (CGz+70)/157 = **29,04% khay0 / 29,17% khay8** (khay8 chỉ với giả định bóng CG z=−2). **150 chi tiết provisional = 759,0 g (32,1% khối lượng)** — mass/caster vẫn là ước.
- Bao gập AABB có xoay (63 chi tiết rot≠0) **290,0×454,0×290,82 mm** khớp khai báo.
- STL **302** = 164 PRINT/STL + 27 MAKE_REFERENCE + 4 SELF_MAKE_LONG + 26 coupon (10+7+9) + 81 insert ref; +33 DXF. Audit mesh từ file: boundary/non-manifold/degenerate **0/0/0 cả 302**. **0 hộp 12 tam giác trong PRINT/STL** (19 hộp QA partial-14 đã hết). Hộp 12 tam giác còn lại đúng chỗ: 4 thanh dài SELF_MAKE_LONG (380 mm, tự chế) + 5 đệm POM insert (tấm phẳng thật). STL >256 mm chỉ ở SELF_MAKE_LONG (4×380) và F01_assembly_ref MAKE (300, tham chiếu lắp, bản in tách 150 mm).
- Layout print-only **160 vị trí/10 mặt**: 0 overlap, 0 ngoài bàn 256, 0 trùng ID, khe tối thiểu **4,0 mm**; tổng mass layout 866,5 g ×1,12 ≈ filament ước 970,5 g khớp. Nguồn layout: 103 cũ + 38 tier B + 11 climb + 8 offset.
- Render **12 ảnh 6 mặt (1100×900) + 2 contact (1650×900)** đã xem trực tiếp 2 contact: nhãn partial-15, bbox gập 290×454×290,8 / mở 290×714×426,0, hình học nhất quán 6 mặt.
- Chạy lại bản sao /tmp: SIM **52/52**, control **18/18** (bản sao phải gồm VIEW+QA mới chạy SIM — thiếu là lỗi bản sao QA, không phải lỗi gói).
- QA wave9 đã sửa thật trong gói: offset manifest tách mass_body/extra/mass_total + cờ includes_extra (C05 14,00+2,90=16,90; WP2 8,83+0,80=9,63), C03L/R verdict **BLOCKED-cấu thành** (6,38+3,02=9,40), RATCH1 thép **26,7 g**, PADCL1_8_MAPPING.csv 8 dòng, insert register 101 dòng/BOM 64 loại.

## FAIL sửa trước 16:05 (tài liệu, sửa nhanh)

1. **README.md/STATUS.md còn nguyên banner partial-11 bên dưới banner partial-15** ("STAGING MỘT BẢN HIỆN HÀNH: R4-partial-11… 288 chi tiết, 2.375,15 g, spec 381 dòng") không ghi "lịch sử/superseded" — hai câu "một bản hiện hành" mâu thuẫn trong cùng file, dễ phát hành nhầm số. Đánh dấu rõ phần partial-11 là LỊCH SỬ hoặc chuyển xuống mục lịch sử.
2. **CHANGELOG.md mục partial-15 nằm ở dòng 55**, sau partial-12/14, đầu file vẫn là partial-11 — thứ tự không phải mới-nhất-trước. Đưa mục partial-15 lên đầu.
3. TRAVERSE/Nước **FAIL khóa cứng** (đã ghi đúng trong spec) — không sửa trong sprint, kế hoạch leo Đất.
4. Gói in/gia công hoàn chỉnh **FAIL**: lỗ mating insert/offset provisional, CP-LATCH-01 giả định tiết diện xà, chưa slicer/profile/coupon in thật, 5 FAIL gốc offset chỉ đóng khi coupon đạt.

## BLOCKED

Coupon offset/insert/leo + cân từng mục (gồm insert C03), đo kit/xà Đất, fixture leo cột–tời–móc, cân 4 điểm caster khay0/8, bench M3 48:20 tải/pin thấp + M4/S5/điện/PS2, Luật V4 + phiếu 24 mục/BTC (bao mở, khối lượng tính bóng hay không, vật liệu), nguyên mẫu + trận tập.

## Theo yêu cầu Liêm

Bản in 3D **FAIL hoàn chỉnh** (đóng gói/layout/mesh PASS-SO, mating/coupon/slicer chưa); tương tác thật/luật chơi/công suất thu-thả/chiến thuật/tốc độ **BLOCKED** bench+Luật V4; trọng lượng/caster **PASS-SO ước coupon-gated / BLOCKED thật** (32,1% mass provisional); điều khiển dễ **PASS-SO logic 18/18 / BLOCKED bench PS2 thật**.

**Một việc gỡ chặn:** đo kit/xà thật + in CP-SHELL/CP-A08/CP-F01 và coupon giao diện theo gate, cân từng mục chỉ giữ mục đạt, song song cân 4 điểm; đạt mới chốt mass/caster/lỗ mating và phát hành in/gia công. Trước 16:05 chỉ cần sửa 2 điểm tài liệu README/STATUS/CHANGELOG rồi đóng băng lại manifest/ZIP/hash một bản.
