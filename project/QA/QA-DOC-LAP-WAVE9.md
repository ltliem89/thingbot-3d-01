# QA độc lập đợt 9 — insert-drawings + offset-stl

Nhãn giữ **PARTIAL/DRAFT — SIM_UNCALIBRATED**. QA tự parse CSV/STL/DXF từ file, không tin verification.json của agent gốc. Không tự duyệt. Trên máy Mỹ, chưa Drive.

## PASS-SO tự kiểm lại

- **62/62 parent**: split_manifest 62 dòng; register phủ đủ, trong đó PADCL1–8 gộp một dòng `PADCL1..8` qty 8 — không thiếu parent, nhưng khóa gộp này phải khai rõ khi merge part-map (truy vết từng PADCL riêng).
- **101 dòng insert, 136 cái lắp**: đếm lại khớp; BOM tổng hợp 64 loại, tổng qty_installed = 136 khớp register, dự phòng PROV 70 cái. 101/101 dòng có kích thước + dung sai + coupon gate, 101/101 `provisional=True`, 101/101 status BLOCKED coupon/đo kit-xà trước gia công chốt.
- **81 STL insert + 33 DXF**: tham chiếu register 81/33 duy nhất, không thiếu file, không file mồ côi. Parse lại 81 STL: boundary/non-manifold/degenerate **0/0/0**. DXF 33/33 có ENTITIES+EOF và nhãn PROV. audit_insert 114 file hash/bytes khớp 114/114.
- **Offset STL**: 10 in + 5 MAKE + 9 coupon = 24 file parse lại mesh sạch 0/0/0, bbox khớp khai báo. F01: 4 nửa má + 4 spacer thể tích cộng = 22,368 cm³ khớp assembly ref và manifest; mỗi nửa má 150 mm ≤256.
- **Coupon offset**: layout 9 coupon 1 mặt, 0 overlap, max x 238 / max y 184 mm trong bàn 256.
- **Khối lượng offset trên giấy**: F01 28,41 (mục tiêu 28,3), SHELL1 9,65 (9,6), A08 28,10 (28,0), C06L/R 9,04 (9,0), RATCH1 9,19 (10,0), TB1 7,78 (9,1) — trong ±0,5 g như báo cáo gốc, với mật độ hiệu dụng SHELL1 1,17 / A08 1,02 g/cm³ là giả định chờ cân coupon.

## FAIL sửa trước merge/16:05

1. **Cột khối lượng offset gây cộng trùng**: `mass_est_g` của C05 (16,90 = thân 14,00 + extra 2,90) và WP2 (9,63 = 8,83 + 0,80) **đã gồm** `extra_fastener_insert_g`. Ai cộng hai cột sẽ ra C05 19,80 g > mục tiêu 18,0 và kết luận FAIL sai; báo cáo gốc viết "16,90+2,9" cũng gây hiểu cộng trùng. Sửa: đổi tên/ghi rõ `mass_est_g` đã gồm extra, hoặc tách `mass_body_g` + `extra_g` = `mass_total_g` trước merge.
2. **C03L/R khối lượng chưa đủ cấu thành**: thân PETG 6,38 g, insert alu đế chưa có khối lượng trong manifest (extra = 0) nhưng verdict PASS-SO so mục tiêu 11,0 g. Chưa tính insert thì không chốt được offset C03; ghi khối lượng insert dự kiến + coupon gate, verdict hạ xuống BLOCKED-cấu thành.
3. **RATCH1 thép trong manifest sai số**: manifest ghi thép cùng hình học "~29 g", tự tính 3,404 cm³ × 7,85 = **26,7 g** (báo cáo gốc ghi đúng 26,7). Sửa manifest cho khớp, kết luận FAIL mass của thép không đổi.
4. **5 FAIL gốc — xác nhận hướng, chưa đóng**: SHELL1 da1,2 = 11,99 g và A08 pocket0,5 = 34,04 g là số hình học của bản cũ không còn file để QA parse lại (chỉ có trong note/script); bản STL hiện hành đã đổi da1,0/pocket1,2 nên PASS giấy phụ thuộc độ cứng coupon. C03 alu đặc ~39 g, RATCH1 thép 26,7 g, F01 300>256 tách đôi — ba mục này QA tính lại khớp hướng. Cả 5 chỉ đóng khi coupon đạt, không đóng bằng STL.
5. **PADCL gộp khóa**: register/BOM dùng `PADCL1..8` một dòng qty 8; merge part-map 307 chi tiết cần bung hoặc ghi ánh xạ 8 ID, tránh mất truy vết từng thanh kẹp.

## BLOCKED

- Lỗ mating kit/xà chưa đo (bore TT/S5, seat bi, đế caster, ống cột, tiết diện xà latch), lực/k lò xo, profile cam/Bowden/latch — 101/101 insert provisional.
- Coupon offset chưa in/cân/thử độ cứng; SHELL1/A08/C03 độ cứng, C05 tiết diện xà, TB1 board/connector, baseline F01/WP2 chưa cân.
- Vật liệu/khối lượng insert chờ BTC-15; Luật V4/BTC, cân 4 điểm caster, fixture cột–tời–móc.

**Một việc gỡ chặn:** sửa 3 điểm số liệu trên (cột mass, insert C03, RATCH1 manifest) trước merge; rồi đo kit/xà + in coupon CP-SHELL/CP-A08/CP-F01 và coupon giao diện theo gate, cân từng mục — mục nào coupon FAIL thì không tính offset mục đó vào mass/caster.

## File QA

- `qa_wave9.py` — script parse độc lập, chạy lại được.
- `qa_wave9_numbers.json` — số liệu đầy đủ gồm audit từng STL.
- `MA-TRAN-QA-WAVE9.csv` — ma trận PASS/FAIL/BLOCKED.
