# Kiểm chứng độc lập gói cuối partial-15 — sprint 5 giờ 25/12/2026

Tự tính từ file trong gói cuối bằng `verify_final_package.py` (ngoài gói, thư mục final-package), không tin số báo cáo merge. Nhãn giữ **PARTIAL/DRAFT — SIM_UNCALIBRATED**; kiểm chứng này chỉ chứng minh tính nhất quán của gói số, không chứng minh in/lắp/bench/luật thật.

- Model `R4-partial-15-insert-offset-candidate`: 307 chi tiết/307 ID duy nhất; mass tự cộng **2364.73 g coupon-gated chưa cân** (+8 bóng giả định 2386.33 g), CG **[-4.24, 138.83, -24.4] mm**, caster tự tính **29.04% khay 0 / 29.17% khay 8 giả định**; provisional 150 chi tiết/759.0 g.
- Spec **427 dòng**: {'PARTIAL/DRAFT': 1, 'PASS-SO': 158, 'BLOCKED': 267, 'FAIL': 1}; FAIL: ['TOAN_XE/TRAVERSE/Nuoc truyen dong doc xa'].
- Part-map/BOM/classification: 307/307/307 dòng.
- STEP gập {'solid': 307, 'closed_shell': 307, 'open_shell': 0}, mở {'solid': 307, 'closed_shell': 307, 'open_shell': 0}; STEP chi tiết 170.
- STL **302** + 33 DXF: in 164 (hộp 12 tam giác: 0, mesh xấu: 0, >256 mm: 0); MAKE ref 27; thanh dài 4; coupon 10+7+9; insert ref 81. Mesh xấu toàn bộ: 0 file.
- Layout print-only **160 vị trí/10 mặt**: overlap 0, ngoài bàn 0, trùng ID 0, khe bbox tối thiểu xấp xỉ 4.0 mm.
- Render partial15: 14 PNG (12 ảnh 6 mặt + 2 contact); 2 contact sheet đã xem trực tiếp khi đóng gói cuối, nhãn partial-15 và bao gập 290×454×290,8/mở 290×714×426,0 nhất quán.
- Chạy lại trên bản sao /tmp: SIM rc=0 `TOTAL pass=52 fail=0`; control rc=0 `TOTAL pass=18 fail=0`.
- ZIP/manifest/hash gói cuối: xem `verification.json` ngoài gói (thư mục final-package) để tránh tự tham chiếu hash trong chính ZIP.

**FAIL/BLOCKED không đổi:** TRAVERSE/Nước FAIL khóa cứng; gói in hoàn chỉnh FAIL (mating provisional, CP-LATCH giả định, chưa slicer/coupon thật); Luật V4/đo kit-xà-sân/cân/bench/fixture/nguyên mẫu BLOCKED.
