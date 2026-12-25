# Control v2 staging

- `control_logic.mjs`: deterministic PS2 logic prototype for sprint 25/12/2026.
- `ps2_mapping.md`, `state_machine.md`: read-only copies of partial-10 release docs for comparison; they are not the v2 final mapping.
- Final v2 mapping/state/recovery: `../../SO-DO-DIEU-KHIEN-1-TRANG.md` and `../../BAO-CAO-DIEU-KHIEN-PS2.md`.
- Tests: `../../tests/control_logic.test.mjs` (15/15 at creation) plus copied baseline SIM tests (52/52).
- Label: PARTIAL/DRAFT — SIM_UNCALIBRATED. No GPIO/pulse/duty/current value is proven here.
- TRAVERSE is locked out (`traverseEnabled=false`) until a real traverse drive/clutch passes bench.


## Cập nhật partial-12 climb-v2 (đợt 5)
Chuỗi leo khóa: DEPLOY_ALIGN (S5 cam −50°, M4 quay ngược duỗi cột 260 mm) → LOCK_EXTENDED (cam 0° HOLD, PINL/R xanh) → LATCH/HOOK_CAPTURE (C07/C07R xanh) → PRELOAD → LIFT_RELEASE (cam −25° kéo chốt) → LIFT (cam +25°, △ M4 nâng) → TOP_HOLD (cam 0°) → LOWER (cam +50°, × hạ) → UNLOAD_UNHOOK → RETRACT (cam −50°) → SAFE. Chi tiết `TRINH-TU-DIEU-KHIEN-LEO-V2.md`. TRAVERSE/Nước khóa cứng, leo Đất. Mất PS2/điện: M4 neutral, cóc/phanh/chốt/latch lò xo giữ; recovery neutral ≥300 ms + Start, không tự nhảy bước.


## Cập nhật partial-13 climb-v3 (đợt 6)
Chuỗi leo: SAFE_TRANSPORT → ALIGN → DEPLOY_MAST (S5 −40°) → LOCK_EXTENDED (S5 0°, hai chốt xanh) → HOOK_CAPTURE (hai latch xanh) → PRELOAD → LIFT_RELEASE (S5 −35°) → LIFT (S5 +25°) → TOP_HOLD (S5 0°) → LOWER (S5 +50°) → UNLOAD_UNHOOK → RETRACT (S5 −40°) → SAFE. Chi tiết `TRINH-TU-LEO-V3.md`, sơ đồ `SO-DO-DIEU-KHIEN-1-TRANG.md`. TRAVERSE/Nước khóa cứng leo Đất. Logic patch: xem `LOGIC-PATCH-CLIMB-V3.md`.
