# Audit bố trí in 3D — ThingBot HG-1 R4-partial-10

**Nhãn:** PARTIAL/DRAFT — SIM_UNCALIBRATED. **Không READY_TO_PRINT cuối** khi chưa coupon/đo kit/slicer thật.
**Phạm vi:** audit 170 STL + part-map/BOM 288 dòng; bố trí ứng viên in FDM lên bàn 256×256×256 mm; không ghi đè release.

## Kết luận PASS/FAIL/BLOCKED

- **PASS số lượng/đối chiếu:** part-map 288 dòng/288 ID; BOM 288 dòng/288 ID; STL 170 file/170 ID; `custom_print=True` = 170 khớp 170 STL.
- **PASS hình học envelope:** 170/170 STL parse được, bbox khớp `size_mm`, cạnh biên 0, non-manifold 0.
- **FAIL gói in nguyên trạng:** 122/170 STL là hộp đặc 12 tam giác; trong 143 ứng viên in có 101 hộp đặc chưa lỗ/khe/gân. Bố trí dưới đây là bố trí envelope để khóa số mặt in, chưa phải file in lắp được.
- **FAIL >256 mm:** C01L 15x380x15, C01R 15x380x15, C02L 12x380x12, C02R 12x380x12, F01 12x300x20. Bốn ống cột 380 mm và F01 300 mm phải tự chế/tách nối, không in nguyên khối.
- **BLOCKED:** coupon B-PAIR, đo đế caster/hub/TT/servo/board/receiver, slicer profile/máy/vật liệu thật, bench M3/S3/tời/điện, Luật V4/BTC.

## Phân loại 288 chi tiết

- `BUY_FASTENER_ENVELOPE`: **6**
- `BUY_KIT`: **59**
- `BUY_OR_FORM_SPRING`: **4**
- `ENVELOPE_ONLY`: **3**
- `PRINT_3D_CANDIDATE`: **143**
- `SELF_MAKE_CABLE`: **7**
- `SELF_MAKE_CUT_MACHINE`: **26**
- `SELF_MAKE_HYBRID_SPLIT`: **1**
- `SELF_MAKE_STANDARD_STOCK`: **35**
- `SELF_MAKE_WIRING`: **4**

Điểm sửa phân loại quan trọng: `custom_print=True` không đồng nghĩa in FDM. Kiểm độc lập phân loại nghiêm ngặt cho **103 in 3D** (85 PETG + 2 TPU + 2 thân boss gắn brass insert + 14 PETG/TPU đa vật liệu có điều kiện), **102 tự chế**, **53 mua/kit/task**, **30 envelope/đoạn mô hình**. Bố trí mặt in vẫn giữ thêm 40 chi tiết composite/POM ở tầng B để khóa envelope: 38 composite PETG-alu/POM/EVA chưa tách vật liệu + 2 POM; cộng tầng A 103 thành 143 vị trí trên mặt in. Tầng B chưa được phát hành in cho tới khi tách thân in/insert hoặc chốt vật liệu thay thế.

## Bố trí mặt in

- **10 mặt in** cho đủ 143/143 ứng viên in, không thiếu/trùng ID.
- Mặt thường: usable 248×248 mm trong bàn 256×256, lề biên 4 mm, khe bbox tối thiểu 4 mm; kiểm overlap độc lập: 0 lỗi.
- B05L/B05R dài 250×34 mm: mỗi chi tiết một dải riêng đầu mặt in, còn 3 mm mỗi đầu, **không brim/skirt**. Đây là điểm rủi ro cong vênh/bám bàn; coupon CP-THIN FAIL thì tách B05 thành 2 đoạn + sleeve/nối chồng, không ép in.
- Hướng in mặc định: chiều mỏng nhất thẳng đứng để tấm/disc/rail nằm phẳng; DR1 đặt trục tang thẳng đứng. Chi tiết composite in thân chính rồi lắp insert. Khe 4 mm chỉ cho brim tối đa 2 mm mỗi phía; tấm mỏng lớn ưu tiên keo/mouse-ear, brim rộng hơn phải bố trí lại. Support ghi theo proxy mặt hướng xuống của STL envelope; slicer thật có thể đổi kết luận khi bổ sung lỗ/gân.
- Ước vật liệu: **856.6 g** filament gồm +12% purge/brim/support nhẹ, chưa gồm in hỏng; nên chuẩn bị thêm 15% dự phòng.
- Ước thời gian: **24.19 giờ** một máy, giả định layer 0.20 mm, nozzle 0.4, flow hiệu dụng PETG 8 mm³/s, TPU/POM 4 mm³/s, +12 phút/mặt và 0.4 phút/chi tiết. Đây là ước theo `mass_g_est`, không dùng thể tích STL đặc vì STL envelope phóng đại khối lượng.

## Coupon trước

Thứ tự: CP-BOSS + CP-SEAT → CP-TT + CP-GUI + CP-PUL → CP-M3A + CP-S3 + CP-THIN → CP-CAS (chỉ sau đo đế thật) + CP-CHA + CP-JAW. Coupon đạt của giao diện nào mới mở in chi tiết thật của giao diện đó.

## Tách/nối và tự chế

- C01L/R, C02L/R: ống nhôm 380 mm tự cắt, không tách in.
- F01: lõi nhôm 300 mm tự cắt + vỏ PETG hai đoạn/sleeve; cần bản vẽ đoạn vỏ và chốt nối trước khi tính là chi tiết in.
- B05L/R: in nguyên 250 mm chỉ là phương án envelope; phương án dự phòng tách 2 đoạn + sleeve nếu cong vênh.
- Thanh/trục dài tự chế và toàn bộ chi tiết cắt-gia công nằm ở `self_make_and_long_bars.csv`, sắp theo chiều dài giảm dần.
- BOM_R4_36 có dòng CSV lỗi cột do dấu phẩy trong ghi chú: [7, 10, 30]; không dùng file này làm nguồn đếm chính, dùng BOM.csv 288 dòng.

## Một việc gỡ chặn

Đo kit thật và in coupon B-PAIR theo thứ tự trên, đồng thời bổ sung lỗ/khe/gân thật cho các STL hộp đặc thuộc diện in; chưa xong hai việc này thì bố trí mặt in chỉ là kế hoạch envelope, không phải gói READY_TO_PRINT.
