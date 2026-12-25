# ThingBot HG-1 3D — R4-partial-15

Trang xem 3D tương tác của ThingBot HG-1, triển khai tĩnh trên Vercel từ thư mục gốc repo.

- Mở `index.html` qua web server/Vercel để xoay, zoom, chọn chi tiết, xem exploded và chạy demo.
- Dữ liệu mô hình: `model.json` (307 chi tiết, revision R4-partial-15-insert-offset-candidate).
- Toàn bộ phần text của gói dự án nằm trong `project/`; riêng 2 STEP toàn robot được nén gzip+base64 vì mỗi file gốc hơn 8 MB, chạy `python3 project/CAD/restore_full_step.py` để khôi phục đúng SHA-256.
- 204 file nhị phân gốc (STL nhị phân/PNG/PDF/GLB) chưa đưa lên repo bằng connector GitHub hiện tại; danh sách, dung lượng và SHA-256 nằm trong `BINARY-MANIFEST.csv`. ZIP gốc 680 file có SHA-256 `29da22b9017f6cc3900288a6b72259a499f169b497ddccc1cbabb32796f971a5`.

## Trạng thái

PARTIAL/DRAFT — SIM_UNCALIBRATED. Đây là mẫu số để xem/kiểm tra, chưa phải robot hoàn thiện, chưa hợp lệ thi, chưa sẵn sàng in toàn bộ. TRAVERSE/Nước FAIL, kế hoạch leo Đất; khối lượng/caster/M3 còn chờ coupon, cân và bench thật.

## Deploy Vercel

Import repo này vào Vercel, Framework Preset: Other, Root Directory: `./`, không cần Build Command. Mỗi lần push nhánh production sẽ tự deploy lại.
