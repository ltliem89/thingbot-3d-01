# QA độc lập climb-v3 — ThingBot HG-1 sprint

**Nhãn giữ:** PARTIAL/DRAFT — SIM_UNCALIBRATED. QA tự tính lại từ `climb-v3/model_climb_v3.json` (307 chi tiết), `mass_offsets.csv`, `sweep_climb_v3.csv`, `control-sync/`; đối chiếu 6 FAIL của `qa-climb/QA-DOC-LAP-CLIMB-V2.md`. Script: `qa_climb_v3_recalc.py`. Không tự duyệt.

## Kết luận

**4 FAIL cứng climb-v2 đã sửa đúng hướng trên giấy** (chốt ngắn, pitch radius/fleet, sweep theo pha, mass tách mục tiêu) và chiến thuật/control đã đồng bộ tài liệu. **Chưa đạt merge hoàn chỉnh**: mass model vẫn FAIL 2.400 g khi chưa đạt offset, biên hành trình chốt và biên caster đều rất mỏng, logic điều khiển chưa patch/test, chưa STL/STEP/coupon climb-v3. TRAVERSE/Nước FAIL khóa cứng là đúng.

## 1. Chốt PIN ngắn — hành trình/lực

- QA khớp hình học: PINL/R Ø6×20 tâm x=±56 → đầu chốt x=46, xuyên thành ngoài ống dưới (48,7..49,5) + thành ngoài ống trên (47,2..48), nhô vào lòng ống trên; rút 6,0 mm → đầu x=52, hở mặt ngoài ống trên 4,0 mm, hở ống dưới 2,5 mm. Không còn cần 23 mm. Lỗ ống trên local y295 thu / y35 duỗi khớp pin y375 với đáy ống trên 80/340.
- Kéo S5 tang pitch r20: −25° = 8,73 mm, trừ hao Bowden giả định 1,5 → ròng **7,23 mm** so yêu cầu 6,0+1,0 biên = 7,0. **Biên dư chỉ 0,23 mm** trên một hao hụt Bowden chưa đo; cáp đồng bộ ngang + lệch ma sát hai bên có thể ăn hết biên này ở một phía. Đây là điểm yếu nhất của bản sửa.
- Lực: MG996R 9,4 kg·cm @4,8 V qua tang r20 cho tối đa ~46 N tổng cho cả hai chốt + cam cóc/phanh cùng lúc ở −25°; profile cam/lực lò xo chốt/ma sát Bowden chưa có số → BLOCKED bench. Note PINL/R trong model còn ghi stale "releases pin outward >=8mm" của climb-v2 — sửa trước merge.
- Ăn khớp một thành: bearing 150 N trên thành 0,8 mm ≈ 31 MPa/chốt (Ø6×0,8) trước doubler; doubler trong ống trên còn BLOCKED coupon. Chốt chỉ khóa cột, tải nâng qua cáp — đúng nguyên lý; coupon 150 N/cột + snap/chỉ thị không giả là cổng bắt buộc.

**Sửa trước 16:05:** tăng biên hành trình LIFT_RELEASE (góc −30/−35° nếu profile cam cho phép, hoặc tang r22) để ròng ≥8 mm sau hao 1,5; sửa note stale ≥8 mm; ghi lực kéo hai chốt + cam là BLOCKED bench, không PASS lực.

## 2. Pitch radius / fleet

- PASS-SO: pitch tâm cáp 15,0/7,5 tỉ lệ đúng 2:1, đáy rãnh D28 (cáp Ø2) và D13,5 (cáp Ø1,5) nhất quán; 5,52 vòng cả hai tang; bề rộng một lớp 16,5<22 và 9,4<14 mm. Fleet 0° do puly dẫn cùng mặt phẳng x=−16.
- BLOCKED spooling thật (một lớp, neo chỉnh ±6 + lò xo k≈2 N/mm preload 5 N là TARGET), giãn cáp/sai số pitch tích lũy vòng kín, chọn 24:72 vs 20:80 theo đường cong TT pin thấp.

## 3. Sweep 5 pha / 1 REVIEW

- QA đếm lại: 233 dòng, 5 pha gồm `lift_frame_plus80_pin_out`, **232 JOINT_DECLARED_SPECIFIC + 1 REVIEW** (`UP_TIE–SUPM3R`, pen_z 1,43 mm, lý do AABB xoay bảo thủ, đoạn thật hở 2,5 mm — ghi giữ, không xóa: đúng).
- Cải thiện thật so v2 (pha nâng, capsule cáp theo pha, routing sửa), nhưng 99,6% dòng vẫn là khai báo khớp; sweep là sàng lọc AABB/capsule, không thay CAD/STEP/lắp thật. Lỗ/khe (SHELL1 grommet, bracket chẻ khe) chỉ khai báo — CAD thật phải xác nhận trước in.

## 4. Mass offset / caster

- QA tính lại khớp: model 307 chi tiết **2.414,73 g FAIL 2.400 g** (kèm bóng 2.436,33), CG −4,61/140,35/−25,82, caster **28,14%** — chỉ cách ngưỡng 28% khoảng **0,22 mm CGz**, cực mỏng.
- Offset tầng 1 phía sau −38,9 g (QA cộng lại đúng từng mục) → **2.375,83 g**, CGz −25,02, caster **28,65%** khay 0 / ~28,78% khay 8 (bóng z=−2); kèm bóng 2.397,43 g biên 2,57 g. PASS giấy **chỉ khi** 6 mục offset đạt coupon độ cứng từng mục.
- Toàn bộ offset 106,6 g → 2.308,13 g nhưng caster tụt **28,05%** — không áp tầng 2 trước cân bốn điểm: đúng cảnh báo trong báo cáo.
- 148/307 chi tiết provisional, 781,0 g (32,3%) — khối lượng chưa chắc chắn lớn; cân bốn điểm khay 0/8 BLOCKED. C07 provisional=True đã sửa nhất quán.

## 5. Chiến thuật duỗi trước cờ

- PASS-SO kế hoạch: duỗi+khóa khi lái tới núi cuối vòng 2, cờ ≤115/móc ≤133 cạnh tranh, chưa duỗi → cứu hộ 139 s; không ghi 11,97 s không tải là thời gian thật.
- BLOCKED: lái creep cột vươn (va chạm/bao hình di chuyển chờ Luật V4), tốc độ duỗi/nâng có tải và chọn tỉ số M4.

## 6. Control sync

- PASS-SO tài liệu: trình tự DEPLOY_MAST→LOCK_EXTENDED→HOOK_CAPTURE→PRELOAD→LIFT_RELEASE→LIFT→TOP_HOLD→LOWER→UNLOAD_UNHOOK→RETRACT, góc S5 −40/−25/0/+25/+50, TRAVERSE khóa cứng, recovery neutral ≥300 ms + Start, cấm bắt móc chiều dài dở/nhả chốt khi cáp chưa đỡ.
- **FAIL logic:** `control_logic.mjs` chưa patch trạng thái duỗi cột/guard chốt-latch (LOGIC-PATCH.md ghi rõ) — merge phải patch + chạy lại test, chưa chạy = chưa PASS logic. fb chốt/latch xanh chưa có cảm biến/quan sát hợp lệ — không tự khẳng định.

## PASS / FAIL / BLOCKED

**PASS-SO:** hình học/hành trình chốt 6,0 mm trên giấy; pitch 2:1 một lớp + fleet 0°; sweep 5 pha còn 1 REVIEW có lý do; offset tầng 1 PASS giấy; chiến thuật duỗi sớm; tài liệu điều khiển đồng bộ; trần 4TT/5servo; TRAVERSE khóa cứng.

**FAIL (sửa trước merge/16:05):**
1. Mass model 2.414,73 g > 2.400 g khi chưa đạt offset tầng 1 (ghi mass mục tiêu, không ghi như đã có).
2. Biên hành trình chốt LIFT_RELEASE chỉ dư 0,23 mm sau hao Bowden giả định — tăng góc/tang.
3. Logic điều khiển chưa patch/test DEPLOY_MAST/guard; note PIN stale ≥8 mm.
4. TRAVERSE/Nước; gói in/lắp climb-v3 chưa STL/STEP/coupon.

**BLOCKED:** Luật V4/bao xuất phát-mở-di chuyển cột vươn/xà Đất; lực Bowden/cam/latch/backdrive S5; doubler/overlap 60 mm coupon; spooling/neo cáp; đường cong TT chọn tỉ số; cân mass/CG/caster bốn điểm; fixture cột–tời–móc; trận tập.

**Một việc gỡ chặn:** fixture cột–tời–móc đo hành trình/lực nhả chốt hai bên, lực duỗi, tốc độ/dòng M4 hai tỉ số, giữ tải mất điện; song song coupon offset tầng 1 + cân bốn điểm.
