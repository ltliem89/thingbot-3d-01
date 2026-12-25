# Thẩm định di chuyển ThingBot HG-1 trên nền mềm lún khoảng 2 mm

Ngày: 25/12/2026. Caster mới: Bánh Xe Xoay 360 Độ Đa Năng Mini, Đồ Sáng Tạo, cao tổng 35 mm, đế thép 37×32 mm, lỗ Ø4, 32 g, chịu lực công bố 10 kg/cái. Mô hình đối chiếu: R4-partial-15.

## Kết luận

FAIL nếu lắp caster mới trực tiếp vào gá partial-15. PASS-SỐ về tải tĩnh và lực kéo đi thẳng. BLOCKED vòng quét thật, mô-men quay tại chỗ và chênh lún vì chưa đo trail/càng caster, dòng TT và EVA thật.

## Số chính

- Bánh lái Ø65 tâm x=±128, z=-70; caster cũ x=±115, z=87; wheelbase 157 mm.
- Mặt gá caster mới phải ở y=35 mm, nâng 1 mm so với gá cũ y=34.
- PET intake comb đáy y=0,875 mm; lún 2 mm thành -1,125 mm: cày thảm, FAIL.
- Thanh khung dưới đáy y=3 mm; sau lún còn 1 mm: dễ cọ mối nối.
- Khối lượng ước 2,365 kg; mỗi caster 0,343 kg, mỗi bánh lái 0,839 kg. Caster dùng khoảng 3,4% tải công bố.
- Cản lăn EVA ước 0,83–1,66 N, mô-men mỗi TT lái 0,14–0,28 kg·cm: đi thẳng PASS-SỐ.
- Quay tại chỗ: ma sát ngang EVA 0,3/0,5/0,8 cần khoảng 0,41/0,68/1,10 kg·cm mỗi TT, chưa cộng PET comb và sụt áp: BLOCKED/FAIL-SỐ ở ma sát cao.
- Vòng quét caster: trail giả định 10–15 mm + bán kính bánh 12 mm cho đường kính quét 44–54 mm, lớn hơn bao cũ 44×40 mm; có thể va khung bên x≈98,5–101,5 hoặc khay pin x=81–95.
- Gờ 2 mm: hai caster cần thêm khoảng 4,47 N, tương ứng 0,73 kg·cm/TT trước cản lăn; qua chậm lặp lại BLOCKED bench.
- Gờ núi 15 mm: caster Ø24 và bánh lái Ø65 không tự leo an toàn; phải dừng trước núi.

## Sửa partial-16

1. Mặt gá caster y=35 mm; shim chỉnh 0/0,5/1,0/1,5 mm; chênh lún caster so với bánh lái mục tiêu ≤0,5 mm.
2. Trục caster đề xuất x=±124, z=87 nếu bán kính quét đo được ≤22 mm; vùng trống hình trụ tối thiểu Ø48, ưu tiên Ø56 tới khi đo thật. Đế 37×32 đặt chiều 32 theo X, mép ngoài ≤140.
3. Không chi tiết cố định, dây, vít, đầu trục lọt hình trụ quét caster.
4. PET comb nâng đáy lên y=4,0 mm hoặc comb đàn hồi có chặn cứng y=3,5 mm; chia đoạn mềm qua mối nối.
5. Thanh khung dưới nâng đáy lên y=6 mm, vát 45° hai đầu.
6. Ramp tăng tốc; creep khi quay tại chỗ; tránh đảo tiến-lùi tức thời.
7. Bench EVA thật: chênh lún, dòng/sụt áp, quay tại chỗ 20 lần mỗi chiều, lùi 20 lần, qua gờ 1 và 2 mm mỗi loại 20 lần. PASS khi không kẹt/reset/cọ và caster tự xếp hướng.
