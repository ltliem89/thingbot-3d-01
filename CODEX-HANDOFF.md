# Bàn giao Codex — ThingBot HG-1 R4-partial-15

## Đã có
- Mẫu số 307 chi tiết; trang 3D xoay/zoom/chọn chi tiết/exploded/demo lái, hút 8 bóng, nhả, cờ, leo Đất.
- Bao gập 290×454×290,82 mm; bao mở 290×714×425,99 mm.
- STEP 307 solid × 2 tư thế (2 file toàn robot nén gzip+base64 trong repo, có script khôi phục kiểm SHA-256), 302 STL + 33 DXF trong gói gốc; repo chứa phần text và manifest phần nhị phân.
- Layout in 160 vị trí/10 mặt 256×256 mm, chưa slicer/coupon thật.
- SIM 52/52, control logic 18/18 trong phạm vi số.

## Chưa đạt / BLOCKED
- TRAVERSE/Nước FAIL.
- Chưa Luật V4 + phiếu kiểm 24 mục; chưa đo kit/mạch/sân/xà/rãnh thật.
- Chưa in coupon CP-SHELL → CP-A08 → CP-F01 và coupon giao diện/leo; chưa cân từng mục/cân 4 điểm.
- Chưa bench M3 GT2 48:20 tải 8 bóng/pin thấp, điện rail servo/dòng/sụt/reset/PS2, S3 đúng 1 bóng, cột leo/chốt/móc/tời/khóa mất điện.
- Mating còn provisional; CP-LATCH còn giả định theo xà chưa đo.

## Việc tiếp theo theo thứ tự
1. Đọc `project/README.md`, `project/STATUS.md`, báo cáo QA và bảng thông số trong `project/` trước khi sửa.
2. Giữ trang gốc deploy được; mọi sửa `model.json`/`sim.js` phải chạy thử tải mới và demo.
3. Khi có số đo/coupon/bench thật, cập nhật một bản hiện hành, ghi nguồn số, chạy kiểm tra độc lập rồi mới đổi nhãn PASS.
4. Không in toàn bộ robot trước khi coupon đạt.
