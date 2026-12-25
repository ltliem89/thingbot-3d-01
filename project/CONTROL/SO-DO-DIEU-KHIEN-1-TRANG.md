# Sơ đồ điều khiển 1 trang — climb-v3 sync

**Nhãn:** PARTIAL/DRAFT — SIM_UNCALIBRATED · 1 ThingBot, 1 PS2, 2×18650, M1–M4 TT, S1/S4/S5 MG996R, S2/S3 SG90 · Kế hoạch: 2 vòng + cờ + leo Đất; **TRAVERSE/Nước khóa cứng**.

## Leo (thay DEPLOY_ALIGN cột-vươn-trước-trận của control-v2)
- Vươn cột trong trận bằng M4 hai tang quấn ngược (pitch r15/r7,5); S5 cam −40° rút chốt ngắn 6 mm, 0° khóa, −25° nhả chốt nâng, +25° nâng, +50° hạ.
- Chiến thuật cạnh tranh: duỗi + khóa chốt khi lái tới núi cuối vòng 2, trước cờ; cờ ≤115 s, móc ≤133 s. Chưa duỗi khi tới cờ → cứu hộ móc ≤139 s.
- Latch móc C07/C07R thụ động + chỉ thị; chưa xanh cấm preload. S5 không giữ tải; cóc/phanh/latch giữ.
- Trình tự đầy đủ: `TRINH-TU-LEO-V3.md`. Logic patch còn thiếu: `LOGIC-PATCH.md`.

**FAIL:** TRAVERSE/Nước; logic chưa có trạng thái DEPLOY_MAST. **BLOCKED:** Luật V4/bao di chuyển cột vươn/xà, bench M4/S5/Bowden/latch, cân thật.
