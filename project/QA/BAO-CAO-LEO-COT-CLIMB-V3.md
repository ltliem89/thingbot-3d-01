# ThingBot HG-1 — climb-v3 fix QA climb-v2

**Nhãn:** PARTIAL/DRAFT — SIM_UNCALIBRATED. Không ghi đè staging/release, chưa Drive, không tự duyệt, không khẳng định hợp lệ thi/READY_TO_PRINT/READY_TO_COMPETE.
**Đầu vào:** `qa-climb/QA-DOC-LAP-CLIMB-V2.md` (6 FAIL), `climb-v2/` (300 chi tiết), `control-v2/`.
**Đầu ra:** `model_climb_v3.json` (307 chi tiết), `delta_climb_v3.csv`, `sweep_climb_v3.csv`, `verification_climb_v3.json`, `mass_offsets.csv`, `control-sync/`, script tái lập `build_climb_v3.py`.

## Kết luận

4 FAIL cứng của QA đã sửa trên giấy/model: hành trình chốt, pitch radius cáp + fleet angle, sweep thật theo pha, mass tách mục tiêu. Cửa sổ cờ→móc có chiến thuật duỗi sớm + mốc cứu hộ; control-v2 đã đồng bộ bản trong `control-sync/` (merge phải thay bản cũ, không để hai bản mâu thuẫn). **Chưa đạt merge hoàn chỉnh**: mass model 2.414,73 g FAIL 2.400 g nếu chưa đạt offset phía sau; caster biên mỏng; bench/fixture/Luật V4/xà vẫn BLOCKED; TRAVERSE/Nước FAIL khóa cứng, leo Đất.

## 1. Chốt PIN ngắn một thành (sửa FAIL 1)

- Ống dưới x=34,5..49,5; ống trên x=36..48 (thành 0,8). Chốt mới Ø6 dài 20, tâm x=±56, đầu chốt khi khóa x=46,0: xuyên thành ngoài ống dưới + thành ngoài ống trên, nhô 1,2 mm vào lòng ống trên. Boss dẫn hướng ngoài `PIN_BOSS_L/R` x=50..66 + tấm doubler tán vào ống dưới; lỗ ống trên tại local y=35 (duỗi) và y=295 (thu) tính từ đáy ống trên; doubler trong ống trên BLOCKED coupon.
- Hành trình nhả thiết kế **6,0 mm**: đầu chốt x=52,0, hở mặt ngoài ống trên (48) **4,0 mm**. Không còn cần 23 mm.
- Tang kéo chốt S5 pitch **r20**: kéo thô −25° = 8,73 mm, −40° = 13,96 mm. Trừ hao Bowden cho phép 1,5 mm → ròng LIFT_RELEASE **7,23 mm ≥ 6,0 + 1,0 biên**. Lò xo nối tiếp ở yoke hấp thụ kéo thừa, hard-stop tại 6,0 mm; lò xo chốt tự đóng.
- Một Bowden trái + cáp đồng bộ ngang đỉnh `BOWDEN_SYNC` z=−148 kéo cả hai yoke (bỏ Bowden phải cũ xuyên M3). Ma sát lệch hai bên BLOCKED bench.
- Góc S5: **−40° DEPLOY/RETRACT, −25° LIFT_RELEASE, 0° HOLD, +25° LIFT, +50° LOWER**. Profile cam cóc/phanh tại 5 góc + lực Bowden/hysteresis + backdrive mất điện: BLOCKED bench.
- Chốt chỉ khóa vị trí cột; tải nâng đi qua cáp, không qua chốt (nhả chốt trước nâng). Kiểm coupon: lực nhả, snap vào lỗ, chỉ thị đỏ/xanh không giả, 150 N/cột thử phá hủy mẫu.

## 2. Pitch radius cáp + fleet angle (sửa FAIL 2)

- Chốt **bán kính tâm cáp**: tang nâng pitch r15,0 (cáp Ø2,0, đáy rãnh D28, rộng 22); tang vươn pitch r7,5 (cáp Ø1,5, đáy rãnh D13,5, rộng 14). Tỉ lệ đúng 2:1, lệch đồng bộ lý tưởng 0 (trước: −23,6 mm/duỗi nếu hiểu đáy rãnh).
- Một lớp cáp: trả/cuốn 5,52 vòng; bước cáp nâng 2,2 mm → 12,1 mm + 2 vòng dự trữ 4,4 = 16,5 < 22; vươn bước 1,7 → 9,4 < 14. Nhiều lớp bị cấm trong thiết kế; spooling thật BLOCKED bench.
- Xếp lại trục tang: tang nâng tâm x=5, bích x=−7,5, tang vươn tâm x=−16; puly dẫn dời x=−16 cùng mặt phẳng cáp → **fleet angle 0°** (trước 4,57°). Má phanh dời lên bích tang nâng, hết chồng tang vươn.
- Neo cáp vươn `DEP_ANCHOR`: chỉnh dài ±6 mm + lò xo nối tiếp k≈2 N/mm, preload mục tiêu 5 N, hấp thụ sai số pitch/giãn cáp. Số là TARGET, bench quyết.
- Ống cột rút ngắn: dưới 380→360 (đỉnh y400), trên 380→340 (đáy y80 thu / y340 duỗi, đỉnh 420/680); overlap khi duỗi **60 mm**, collar dẫn y395, chốt y375. Độ cứng/mài mòn overlap 60 BLOCKED coupon. Thanh nối cột trên y76 (duỗi 336) hở đỉnh M3 khi nâng +80; cầu nối z=−148 + stub hở ống dưới 2,5 mm.

## 3. Sweep thật theo pha (sửa FAIL 3)

- 5 pha: `stowed_locked`, `deploy_mid_pin_out` (dy130, chốt rút 6), `extended_locked` (dy260), `lift_frame_plus80_pin_out` (khung +80, chốt rút), `lowered_extended_locked`.
- Chi tiết focus leo đối chiếu mọi chi tiết, AABB có xoay (bảo thủ), **không tự khai báo theo tên**: chỉ cặp khớp cụ thể trong bảng JOINTS kèm lý do mới là `JOINT_DECLARED_SPECIFIC`.
- Cáp/Bowden kiểm capsule (đoạn thẳng + bán kính) theo từng pha, không envelope đứng yên. Cáp vươn qua khe SHELL1 x=−16 z=−124 có grommet (khai báo cụ thể, AABB không thấy lỗ). Routing sửa theo sweep: Bowden trái z=−148 sau mép vỏ, cáp đồng bộ z=−148, bracket puly dẫn chẻ khe cáp, SUPM3R dời x=−28, khe cáp trên vỏ, cầu nối cột trên z=−148.
- Kết quả: 233 dòng, **1 REVIEW**: `UP_TIE–SUPM3R` pha duỗi giữa, pen_z 1,43 mm do AABB xoay bảo thủ; đoạn thật SUPM3R đỉnh z=−142,5 hở cầu nối z=−145 là 2,5 mm. Ghi REVIEW, không xóa; CAD thật phải xác nhận.
- Giới hạn: AABB/capsule sàng lọc, không thay CAD/STEP/lắp thật; lỗ/khe chỉ khai báo cụ thể.

## 4. Mass tách mục tiêu + offset đích danh (sửa FAIL 4)

- Model mass **2.414,73 g** (307 chi tiết) — đã khôi phục mass trước mục tiêu của F01/SHELL1/A08/C05/C06/WP2, chỉ tính giảm theo hình học (rút ống cột) và cộng chi tiết v3. **FAIL 2.400 g** ở trạng thái này; kèm 8 bóng 2,7 g = 2.436,33 g.
- Tầng 1 offset phía sau (F01 −10,4; SHELL1 −4,4; A08 −5,1; C05 −4; C06L/R −10; WP2 −5 = **−38,9 g**): **2.375,83 g**, kèm bóng **2.397,43 g** — PASS giấy cả hai định nghĩa cân, biên bóng chỉ 2,57 g. Mỗi mục có method + coupon gate trong `mass_offsets.csv`.
- Tầng 2 offset thêm (trục rỗng D5×0,8, lõi con lăn, cửa sổ tấm hông/tay cờ/chân cột, lỗ giảm ratchet = tổng offset 106,6 g): 2.308,13 g nếu đạt hết — chỉ dùng khi caster còn trong 29±1% sau cân bốn điểm.
- CG model −4,61/140,35/−25,82; caster ước **28,14%** khay 0 — biên dưới mỏng (0,14 điểm %). Đã bù dịch TB2 +20 z, receiver +10 z (khe dây BLOCKED). Offset tầng 1 phía sau nâng caster ước lên khoảng 28,6%; offset tầng 2 phía trước kéo caster xuống ~28,05% nên **không áp tầng 2 trước khi cân thật**. Cân bốn điểm khay 0/8 BLOCKED.
- C07 `provisional=True` đã sửa nhất quán.

## 5. Chiến thuật cửa sổ cờ→móc (sửa FAIL 5)

- Không duỗi cột sau cờ trong kế hoạch cạnh tranh: **duỗi + khóa chốt trong lúc lái tới núi ở cuối vòng 2** (sau thả bóng vòng 2, trước cờ), lái creep cột vươn đoạn ngắn, rủi ro va chạm/bao hình ghi rõ và BLOCKED luật bao mở khi di chuyển.
- Mốc cạnh tranh: cờ ≤115 s với cột đã duỗi/khóa, bắt móc + preload + nhả chốt + nâng trong 115→133 s. Duỗi không tải 11,97 s (24:72) nằm ngoài cửa sổ; tốc độ có tải chưa đo nên mốc 133 vẫn BLOCKED bench.
- Nếu chưa duỗi khi tới cờ: chuyển mốc cứu hộ móc ≤139 s, duỗi tại chỗ; 20:80 dự phòng duỗi không tải 15,95 s chỉ hợp cứu hộ. Không ghi 11,97 s là thời gian thật.
- Chọn 24:72 vs 20:80 (đai 210,2 vs 216,6 mm, tâm 55) BLOCKED đường cong TT mô-men–tốc độ–dòng ở pin thấp.

## 6. Đồng bộ điều khiển (sửa FAIL 6)

- `control-sync/SO-DO-DIEU-KHIEN-1-TRANG-V3.md` + `TRINH-TU-LEO-V3.md`: trạng thái SAFE_TRANSPORT → ALIGN → DEPLOY_MAST → LOCK_EXTENDED → HOOK_CAPTURE → PRELOAD → LIFT_RELEASE → LIFT → TOP_HOLD → LOWER → UNLOAD_UNHOOK → RETRACT; góc S5 −40/−25/0/+25/+50; TRAVERSE khóa cứng; mất PS2/điện recovery neutral ≥300 ms + Start, không tự nhảy bước.
- Logic `control_logic.mjs` hiện tại chưa có DEPLOY_MAST/guard chốt: `control-sync/LOGIC-PATCH.md` ghi fb/guard phải thêm và test phải chạy lại khi merge. Chưa sửa logic trong gói này — ghi rõ, không giả định đã có.

## PASS / FAIL / BLOCKED

**PASS-SO:** hành trình chốt 6,0 mm với kéo ròng 7,23 mm; pitch radius 15/7,5 tỉ lệ 2:1 một lớp; fleet 0°; sweep 5 pha capsule còn 1 REVIEW bảo thủ có lý do; mass tầng 1 offset PASS giấy; chiến thuật duỗi sớm; tài liệu điều khiển đồng bộ; trần 4TT/5servo; TRAVERSE khóa cứng.

**FAIL:** mass model chưa offset 2.414,73 g > 2.400 g; TRAVERSE/Nước; gói in/lắp climb-v3 chưa STL/STEP/coupon; logic điều khiển chưa patch/test trạng thái duỗi cột.

**BLOCKED:** Luật V4/bao xuất phát-mở-di chuyển cột vươn/xà Đất; đường cong TT và chọn tỉ số; ma sát cột/lực Bowden/latch/profile cam/backdrive S5; cân mass/CG/caster bốn điểm; coupon chốt/overlap/cáp; fixture bench duỗi→chốt→móc→nhả→nâng→mất điện→hạ→thu; trận tập.

**Một việc gỡ chặn:** fixture cột–tời–móc đo lực duỗi, hành trình/lực nhả chốt hai bên, tốc độ/dòng M4 hai tỉ số, giữ tải mất điện; song song coupon offset tầng 1 + cân bốn điểm.
