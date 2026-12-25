# Logic patch còn thiếu khi merge climb-v3

`control-v2/staging/CONTROL/control_logic.mjs` chưa đồng bộ climb-v3. Khi merge phải:
1. Thêm trạng thái DEPLOY_MAST, LOCK_EXTENDED, HOOK_CAPTURE, PRELOAD, LIFT_RELEASE, TOP_HOLD, UNLOAD_UNHOOK, RETRACT theo `TRINH-TU-LEO-V3.md`; bỏ giả định cột vươn trước trận.
2. fb mới: `pinLeftGreen`, `pinRightGreen`, `latchLeftGreen`, `latchRightGreen`, `mastTravelMm`, `cablePreloadOk` — chỉ từ quan sát/cảm biến hợp lệ, không tự khẳng định khi chưa có cảm biến.
3. Guard: DEPLOY_MAST chỉ khi S5=−40° settle; LOCK_EXTENDED cần hai chốt xanh; PRELOAD cần hai latch xanh; LIFT cần chốt rút xác nhận; TRAVERSE luôn DENIED.
4. Góc S5 cam detent: DEPLOY −40, LIFT_RELEASE −25, HOLD 0, LIFT +25, LOWER +50 (pulse hiệu chuẩn bench BLOCKED).
5. Chạy lại control logic test + SIM test, ghi log; chưa chạy = chưa PASS logic.
