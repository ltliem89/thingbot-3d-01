# ThingBot HG-1 — climb-v3.1 fix QA climb-v3

**Nhãn:** PARTIAL/DRAFT — SIM_UNCALIBRATED. Trên máy Mỹ, chưa Drive, không ghi đè staging/release, không tự duyệt, không khẳng định hợp lệ thi/READY_TO_PRINT/READY_TO_COMPETE.
**Đầu vào:** `qa-climb-v3/` (FAIL biên chốt 0,23 mm, logic chưa patch, note PIN stale), `climb-v3/`, `control-v2/`.
**Đầu ra:** `model_climb_v31.json` (307 chi tiết, chỉ sửa note), `delta_climb_v31.csv`, `verification_climb_v31.json`, `CONTROL/control_logic.mjs` đã patch, `tests/` (logic 18/18, SIM baseline 52/52), script tái lập `build_climb_v31.py`.

## 1. Biên hành trình chốt — chọn LIFT_RELEASE −35°, giữ tang r20

| Phương án | Kéo thô | Ròng (−1,5 hao Bowden) | Biên trên yêu cầu 7,0 | Hao Bowden chịu được | Lực S5 tổng @4,8 V |
|---|---:|---:|---:|---:|---:|
| v3 r20 −25° | 8,73 | 7,23 | **0,23** | 1,73 | 46,1 N |
| r20 −30° | 10,47 | 8,97 | 1,97 | 3,47 | 46,1 N |
| **Chọn r20 −35°** | **12,22** | **10,72** | **3,72** | **5,22** | **46,1 N** |
| r22 −25° | 9,60 | 8,10 | 1,10 | 2,60 | 41,9 N |
| r22 −30° | 11,52 | 10,02 | 3,02 | 4,52 | 49,0 N @6 V / 41,9 @4,8 V |

- Chọn −35° vì biên lớn nhất trong các phương án xét, **giữ nguyên lực S5** (tang r22 cắt lực 46,1→41,9 N, −9%), không đổi bao hình/khối lượng/CAD. Tổng hành trình S5 −40..+50 = 90°, trong tầm MG996R.
- Kéo thừa qua hard-stop 6,0 mm là **4,72 mm** ròng: phải hấp thụ bằng **lost-motion slot ≥5 mm + lò xo nối tiếp nhẹ** ở yoke (TARGET ghi trong note PIN_YOKE_L/R), không dồn lực vào hard-stop chốt. Bench BLOCKED.
- Rủi ro mới ghi rõ: detent DEPLOY −40° và LIFT_RELEASE −35° chỉ cách 5°; profile cam phải chuyển trạng thái cóc/phanh (DEPLOY: chốt rút; LIFT_RELEASE: cóc vào, phanh ra) trong vùng −40..−35 và cóc phải vào lại **trước** detent −35°. Fixture cam BLOCKED — nếu profile 5° không chế tạo/bench đạt, dự phòng r20 −30° (biên 1,97, vùng chuyển 10°) hoặc r22 −30° (biên 3,02, lực 41,9 N).
- Lực: 46,1 N @4,8 V / 53,9 N @6,0 V là tổng cho **cả hai chốt + cam cóc/phanh**; phân bổ lực lò xo chốt/ma sát Bowden/cam chưa có số → BLOCKED bench, không PASS lực.
- Note stale ">=8mm" đã xóa khỏi PINL/PINR/PIN_YOKE_L/R (kiểm grep = 0), thay bằng hành trình 6,0 mm + số kéo v3.1; note S5_PINDRUM cập nhật detent −35°.

## 2. Patch control logic climb-v3.1

`CONTROL/control_logic.mjs` (bản sao từ control-v2, không ghi đè bản gốc):

- Trạng thái leo đầy đủ: CLIMB_PREP → **DEPLOY_MAST** (S5 −40° settle rồi △ M4 quay ngược duỗi) → **LOCK_EXTENDED** (hành trình ≥260 mm) → **HOOK_CAPTURE** (creep, cần PINL/R xanh) → **PRELOAD** (cần latch C07/C07R xanh, △ căng giới hạn thời gian) → **LIFT_RELEASE** (S5 **−35°**, M4 nâng chỉ khi cam settle **và** `pinLeftRetracted && pinRightRetracted` xác nhận; tự sang LIFT khi liftMm ≥5) → LIFT (+25°) → **TOP_HOLD** (Select + `topHoldConfirmed`, TRAVERSE khóa cứng) → LOWER (+50°, cần lowerPathConfirmed) → **UNLOAD_UNHOOK** (chạm đất; Select cần chốt xanh lại + `hookUnloadedConfirmed`) → **RETRACT** (S5 −40°, × M4 quay thuận thu; Select về RUN khi travel ≤0 + chốt home xanh).
- fb mới: `pinLeftGreen/pinRightGreen`, `latchLeftGreen/latchRightGreen`, `mastTravelMm`, `cablePreloadOk`, `pinLeftRetracted/pinRightRetracted`, `topHoldConfirmed`, `hookUnloadedConfirmed` — undefined = chưa xác nhận = guard từ chối; logic không tự khẳng định xanh khi chưa có cảm biến/quan sát hợp lệ.
- Abort giữ Select ≥0,8 s trước khi treo tải: về **RETRACT** nếu cột đang duỗi (không về RUN với cột vươn), về RUN nếu cột đã thu; đang treo (LIFT_RELEASE/LIFT/TOP_HOLD/LOWER) abort bị từ chối, chỉ hạ có kiểm soát.
- Mất PS2/điện: giữ nguyên recovery neutral ≥300 ms + Start, cam về HOLD, không tự chạy lại; resume đúng trạng thái cũ, M4 chỉ chạy sau cam settle lại.
- `out.servo.S5CamAngleDeg` xuất góc detent −40/−35/0/+25/+50; pulse map BLOCKED bench.
- Bỏ trạng thái cũ DEPLOY_ALIGN/LATCH (giả định cột vươn trước trận) — thay đổi giao diện trạng thái, merge phải cập nhật tài liệu/test liên quan.

## 3. Kiểm chứng đã chạy

```text
node tests/control_logic.test.mjs   -> TOTAL pass=18 fail=0  (tests/control-logic.log)
node SIM/tests/run_tests.mjs       -> TOTAL pass=52 fail=0  (tests/sim.log)
python3 build_climb_v31.py         -> verification_climb_v31.json, stale >=8mm = 0
```

Test logic gồm 13 test control-v2 còn áp dụng + CTRLV31-08 (chuỗi leo + guard chốt/latch/preload/retracted), 11 (hạ→UNLOAD_UNHOOK), 16 (TOP_HOLD→LOWER→RETRACT→RUN, TRAVERSE khóa), 17 (abort→RETRACT), 18 (góc S5). SIM 52/52 chạy trên model baseline partial-10 đi kèm (`VIEW/`, `QA/` là bản sao baseline để tái lập, không phải model climb-v3.1) — chỉ chứng minh không phá baseline, không phải bằng chứng climb.

## PASS / FAIL / BLOCKED

**PASS-SO:** biên hành trình chốt 3,72 mm trên giấy (hao Bowden chịu được 5,22 mm); lực S5 giữ nguyên 46,1 N @4,8 V; note stale đã xóa; logic leo đầy đủ trạng thái/guard + test 18/18; TRAVERSE/Nước khóa cứng; trần 4TT/5servo không đổi; khối lượng/bao hình không đổi so v3.

**FAIL:** mass model 2.414,73 g > 2.400 g khi chưa đạt offset tầng 1 (không đổi ở v3.1); TRAVERSE/Nước; chưa STL/STEP/coupon climb-v3.1.

**BLOCKED:** profile cam vùng chuyển −40..−35° và lực Bowden/cam/latch/backdrive S5; lost-motion slot/lò xo yoke; cảm biến/quan sát fb chốt-latch hợp lệ; pulse map S5; Luật V4/bao/xà; cân bốn điểm; fixture cột–tời–móc; trận tập.

**Một việc gỡ chặn:** fixture cột–tời–móc đo hành trình/lực nhả chốt hai bên ở detent −35°, profile cam −40..−35°, lực duỗi, tốc độ/dòng M4 hai tỉ số, giữ tải mất điện; song song coupon offset tầng 1 + cân bốn điểm.
