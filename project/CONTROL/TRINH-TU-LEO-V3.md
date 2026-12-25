# Trình tự điều khiển leo climb-v3 (đồng bộ control-v2)

Nhãn PARTIAL/DRAFT — SIM_UNCALIBRATED. Thay trình tự climb-v2/control-v2 cũ khi merge; không để hai bản mâu thuẫn.
Nút: Select xác nhận bước, △ duỗi/căng/nâng, × thu/hạ, L3 creep, R3 phanh/dừng, D-pad Trái HOLD, D-pad Phải guard hạ, Start recovery sau neutral ≥300 ms.

| Trạng thái | S5 cam | M4 | Guard ra |
|---|---:|---|---|
| SAFE_TRANSPORT | 0° HOLD | Khóa | Chốt home xanh hai bên, latch đóng, cáp đúng rãnh |
| ALIGN | 0° HOLD | Khóa, lái creep | Trong vùng bắt xà dự kiến; kế hoạch cạnh tranh duỗi trước cờ khi lái tới núi |
| DEPLOY_MAST | −40° (chốt rút 6 mm) | Quay ngược duỗi, cuối creep | Hành trình 260 mm, hard-stop; cấm bắt móc ở chiều dài dở |
| LOCK_EXTENDED | 0° HOLD | Khóa | PINL/R xanh, kéo thử không tụt >1 mm |
| HOOK_CAPTURE | 0° HOLD | Khóa, lái creep | C07/C07R xanh, móc ngồi đáy họng |
| PRELOAD | 0° HOLD | Quay thuận căng nhẹ giới hạn | Cáp căng, móc không trượt, bánh còn chịu tải |
| LIFT_RELEASE | −25° (kéo ròng ≥7,23 mm) | Quay thuận nâng | Khung dịch chuyển, lỗ chốt đã lệch đầu chốt |
| LIFT | +25° | Quay thuận nâng | Đạt cao độ, nhả △ về HOLD |
| TOP_HOLD | 0° HOLD | Khóa | Cóc/phanh/latch giữ; TRAVERSE khóa cứng |
| LOWER | +50° | Quay ngược hạ có drag | Bánh chạm đất, tải về bánh |
| UNLOAD_UNHOOK | 0° HOLD | Xả căng giới hạn | Chốt duỗi xanh lại, móc rời xà đường không tải |
| RETRACT | −40° | Quay thuận thu cột | Chốt home xanh |
| RESET_SAFE | 0° HOLD | Khóa | Kiểm cáp/chốt/latch, traverse khóa |

Abort trước treo: HOLD → xả căng → rời móc nếu đã bắt → RETRACT → SAFE. Bánh rời đất: chỉ HOLD hoặc LOWER có kiểm soát.
Mất PS2/điện: M4 neutral; cóc/phanh/latch lò xo giữ; chốt đang rút dở thì cấm bắt móc, recovery chỉ duỗi tiếp tới khóa hoặc thu home ở creep. Recovery neutral ≥300 ms + Start, kiểm cờ chốt/latch, không tự nhảy bước.
Cấm: nhả chốt khi cáp chưa đỡ cột; preload khi latch chưa xanh; nâng khi chốt chưa rút hết; thu cột khi móc còn xà/cáp căng; mở TRAVERSE/Nước; duỗi sau cờ trong kế hoạch cạnh tranh (chuyển mốc cứu hộ 139 s).
