# HG-1 W08 final logic package (provisional, not bench PASS)

## Files / hashes
- w08_firmware_skeleton.py sha256 54755ebee594bd512ab79fcb9a0223a48e27b44bb585cbcd95cbb78826a4be56
- test_w08_firmware_skeleton.py sha256 17acdc293049b81ef85edf0244eb5d20138f9646084888097d863384d6069734
- w08_evidence_qa.json sha256 56db610176e14495ad521772222d738e309fb0a20dca2fa4dc00ec631df4c366
- Test rerun: 34/34 PASS

## PS2 mapping provisional (real IDs BLOCKED)
leftY throttle -> M1/M2; rightX yaw -> M1/M2; Start edge ARM; Stop STOP; creep toggle cap 0.15; collect macro M3+S1; discharge S3; flag grip S2; flag arm S4; climb two-step S5 then M4+S5.
Deadband 0.08, hysteresis 0.02, ramp up 2.0/s, down 3.0/s.

## Failsafe
Neutral >=300ms + Start edge mới ARM. Packet age >150ms STOP latch M1-M4=0, S5 hold. No auto-resume. Only nuoc=PASS allows Dat; FAIL/UNKNOWN/STALE/OUT_OF_RANGE -> NUOC_LOCKS_DAT.

## Port / flash guide
1. Con6 cấp board, pins M1-M4/S1-S5/PS2/sensor, rails, neutral PWM/min/max/hold, brownout/watchdog.
2. Port W08.step() vào loop firmware; thay mapping provisional bằng PS2 IDs thật; khóa config/mapping/deadband hash.
3. Build, ghi commit/build hash; nạp board khi robot kê cao, tháo tải nguy hiểm, công tắc nguồn sẵn sàng.
4. Bench: neutral299/300, packet149/150/151, mất PS2, Nước states, creep/ramp, reset/brownout; mỗi mục x10 an toàn, raw log+video+hash.
5. QA ký tiêu chí trước bench; 1 FAIL an toàn = FAIL phiếu.

## BLOCKED
Board/pins/PWM/sensor/firmware hash/bench raw/QA attestation/coupon-Luat V4. Logic PASS is not bench/firmware PASS. P17-D PARTIAL/DRAFT SIM_UNCALIBRATED, Nuoc FAIL locks Dat.
