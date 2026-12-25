# ThingBot HG-1 — Báo cáo điều khiển/PS2 đợt 2 sprint 5 giờ

**Thời điểm:** 25/12/2026, sprint hạn 16:05.  
**Phạm vi:** chốt sơ đồ chấp hành/nút bấm/recovery, macro S3, cờ S2/S4, creep/phanh, ngân sách đồng thời TT/servo, R2 chống kẹt, mất PS2 giữa macro/leo.  
**Nhãn:** PARTIAL/DRAFT — SIM_UNCALIBRATED. Không ghi đè release partial-10, không tự duyệt, không khẳng định hợp lệ thi/READY_TO_PRINT/READY_TO_COMPETE.  
**Vị trí:** `hidden_files/sprint-5h-25-12-2026/control-v2/` trên máy Mỹ, chưa Drive, một bộ staging hiện hành cho toàn xe phần điều khiển.

## 1. Kết luận

- **PASS-SO:** lớp logic điều khiển mới trong staging khóa được các tổ hợp nguy hiểm đã nêu ở báo cáo điện/điều khiển đợt 1: macro S3 khóa lái/R1/R2/S1/cờ, R2 dừng–dwell–đảo–cooldown/lockout, cờ theo trình tự, một servo di chuyển tại một thời điểm, M3 tạm dừng khi servo chạy, creep/phanh căn chỉnh, leo deadman △/× với S5 cam settle trước M4, abort chỉ trước khi treo tải, recovery mất PS2 về đúng trạng thái cũ sau neutral + Start, đồng hồ trận vẫn chạy khi mất link.
- **FAIL cơ cấu:** climb-v2 đã có kiến trúc vươn cột/nhả chốt/chốt móc trên giấy nhưng QA bắt FAIL hành trình chốt PIN, pitch radius/fleet cáp, sweep và mass mục tiêu; TRAVERSE vẫn không có truyền động dọc xà. Gán nút cho các chuyển động này mà không có cơ cấu sẽ là điều khiển giả. Logic mới vì vậy khóa TRAVERSE cứng và đặt guard cơ cấu cho DEPLOY/LATCH/LIFT.
- **BLOCKED:** Luật V4/bao hình/trạng thái xuất phát, pinmap/pulse/duty map, rail/dòng/sụt áp/reset/nhiệt ThingBot, góc và thời gian servo thật, hành vi receiver PS2 khi mất sóng, cảm biến xác nhận móc/cóc/cột, bench toàn bộ cụm và trận thật.

Một việc gỡ chặn ưu tiên nhất: cơ khí chốt và chứng minh giao diện **vươn cột → chốt cột → nhả chốt khi nâng → móc ngồi/chốt móc → cam cóc/phanh 3 nấc** trên fixture; song song hỏi BTC bao hình/trạng thái xuất phát. Chưa có giao diện này thì firmware không thể lái trọn DEPLOY→LIFT dù logic đã khóa.

## 2. Bằng chứng đã đọc

- Báo cáo đợt 1 `electrical-control/BAO-CAO-DIEN-DIEU-KHIEN-CHIEN-THUAT.md`, bảng tải mode và bảng bench kèm theo.
- Release partial-10: `CONTROL/ps2_mapping.md`, `CONTROL/state_machine.md`, `CONTROL/firmware/ps2_control_pseudocode.txt`, `SIM/tests/run_tests.mjs`, `VIEW/viewer/sim.js`, `VIEW/viewer/model.json`.
- Model partial-10 xác nhận: cột lồng C01/C02, chốt lò xo PINL/PINR hai vị trí + chỉ thị INDL/INDR, móc saddle C05/chốt C07/con lăn C06, S5 cam S5CAM + link tới cóc PAW1/ratchet RATCH1 và phanh BRK1/BRKARM/BRKLINK, tời M4 16:96 + puly động GPUL1/neo ANCH1. Không thấy actuator/lò xo vươn cột, liên kết nhả PINL/PINR, liên kết đóng C07, hay truyền động dọc xà.
- Số hiện hành dùng trong logic: trần tiến thiết kế 0,28 m/s, lùi 0,18 m/s; điểm dừng S1 cam/R1 116 mm, R2 174 mm, R3 181 mm; M3 partial-11 48:20 băng giấy 0,226 m/s (đạt mục tiêu giấy, bench tải BLOCKED). Logic nút v2 không đổi theo tỉ số; R1 vẫn lệnh thu đầy, trần duty thật chờ bench dòng/kẹt.

## 3. Nút bấm cuối và lý do

Giữ các nút học sinh đã quen: cần trái lái, R1 thu, R2 chống kẹt, D-pad Lên/Xuống S1, ○ một bóng, L1/L2 tay cờ, □ kẹp, △/× tời, Select chuyển bước, Start arm. Chỉ bổ sung hai nút chưa dùng:

- **L3 giữ = creep** căn rãnh/lỗ cờ/xà, trần 0,08 m/s và quay 0,35 rad/s.
- **R3 giữ = phanh/dừng căn chỉnh**; thả phanh khi cần còn lệch thì phải đưa cần về neutral mới chạy lại, tránh xe vọt.

Bỏ Pause khỏi bản thi: Pause giữa trận dễ bấm nhầm và không có nút trống an toàn; dừng khẩn đã có R3, mất link và công tắc nguồn. D-pad Trái/Phải không còn điều S5 tự do trong DEPLOY/LATCH: Trái ép cam HOLD, Phải chỉ xin cam LOWER khi đường hạ đã xác nhận; thao tác thường dùng △/× để firmware tự chạy trình tự cam.

## 4. DEPLOY → LATCH → LIFT → TRAVERSE → hạ → abort

### 4.1. CLIMB_PREP và DEPLOY_ALIGN

Select từ RUN chỉ khi xe dừng, R1 tắt, S1 stow và settle, S3 đóng, cờ stow, không servo đang chạy. Trong CLIMB_PREP/DEPLOY_ALIGN chỉ cho M1/M2 creep và phanh R3 để căn xà; M3, S1–S4 khóa, S5 cam HOLD.

Đường vận hành duy nhất khớp cơ cấu hiện có là cột đã vươn và chốt trước trận, lái creep đặt móc lên xà. Điều này còn BLOCKED vì chưa biết luật bao hình/trạng thái xuất phát có cho phép cột mở sẵn hay không. Nếu luật bắt đầu ở bao gập, đây là FAIL cơ cấu: cần thêm nguồn vươn cột thụ động/được phép và chốt cuối hành trình, rồi bench 100 chu trình duỗi/thu, chốt ăn, lệch đỉnh và kẹt guide.

### 4.2. LATCH

Select vào LATCH chỉ khi cột đã vươn và lái xác nhận móc saddle ngồi đúng xà bằng mắt. △ trong LATCH chỉ căng dây ngắn, có trần thời gian provisional, không nâng. Chuyển LIFT chỉ khi đồng thời: móc đúng, chốt cột đã nhả, cóc đóng.

Điểm vật lý quyết định: puly động GPUL1 trên cột + neo/drum trên khung chỉ nâng khung khi cột trên trượt tương đối với khung. Nếu PINL/PINR còn khóa cứng chiều dài cột, quay tời chỉ tăng căng dây/stall, không tạo hành trình nâng. Partial-10 chưa có liên kết PS2 nhả hai chốt này và chưa có liên kết đóng chốt móc C07; hai giao diện này phải được cơ khí bổ sung/chứng minh, không thể sửa bằng firmware.

### 4.3. LIFT, HOLD, LOWER

Cam S5 được chốt ba nấc logic, cơ khí phải chứng minh đúng thứ tự:

| Nấc cam | Cóc ratchet | Phanh tang | Dùng khi |
|---|---|---|---|
| HOLD | Đóng | Đóng | Mặc định, nhả nút, mất PS2/điện |
| LIFT | Đóng | Nhả | △ nâng |
| LOWER | Nhấc | Kiểm soát | × hạ có kiểm soát |

△ giữ: firmware xin cam LIFT, chờ settle, rồi mới cấp M4. Nhả △: M4 zero trước, cam về HOLD. × giữ chỉ khi đường hạ/landing đã xác nhận: cam LOWER settle rồi M4 đảo; nhả × về HOLD. Chạm đất/support xác nhận mới về LATCH và cho abort. Select giữ khi đang treo bị từ chối; abort duy nhất là hạ có kiểm soát.

### 4.4. TRAVERSE

`traverseEnabled=false`. Con lăn móc C06 thụ động không phải truyền động dọc xà; SIM traverse 500 mm chỉ là kinematics provisional/assisted. Select trong LIFT trả khóa TRAVERSE, kế hoạch chính giữ leo Đất, cấm Nước tới khi có cơ cấu dọc xà, khóa chống tuột, bench lặp lại và cổng chiến thuật đạt.

## 5. Macro S3, R2, cờ, creep/phanh

### S3 đúng một bóng

Entry guard: RUN, xe dừng hẳn, cần/nút khác neutral, R1/R2 tắt, S1 ở preset R1/R2/R3 và đã settle, S3 đóng, khay còn bóng theo đếm của lái, token servo trống, nút ○ đã nhả từ chu trình trước. Trong macro khóa lái, R1, R2, đổi preset S1 và cờ; M3 zero. Một cạnh nhấn là một chu trình mở–đóng–lockout; giữ ○ không lặp. Thời gian mở/đóng trong code là provisional, phải bench pocket/bóng thật đạt đúng một bóng ≥95/100, không double-feed dây chuyền.

### R2 chống kẹt

R2 chỉ nhận khi R1 đã nhả và xe dừng hoặc đang creep. Trình tự bắt buộc: M3 về zero → dwell → đảo tối đa 250 ms → zero → cooldown; tối đa 3 xung trong cửa sổ 10 s rồi lockout. Giữ R2 không kéo dài xung. Duty đảo, dwell và cooldown trong code là provisional; bench dòng/nhiệt/kẹt mới được chốt.

### Cờ S2/S4

Trình tự khóa: STOW_CLAMPED → L1 nâng → INSERT_READY → □ mở → L2 thu → STOW_OPEN → □ kẹp lại. □ bị từ chối mở giữa hành trình; L1 chỉ khi đang kẹp, L2 chỉ sau khi đã nhả cờ. S4/S2 tuần tự theo token servo, M3 tắt trong lúc servo cờ chạy, lái chỉ profile căn chỉnh/creep. Góc INSERT_READY trong test là feedback giả lập; bench phải hiệu chuẩn góc tay, lực kẹp, độ lắc và thời gian cắm.

### Creep/phanh

Profile lái: normal 0,28/0,18 m/s; collect khi R1 0,18/0,12; align khi S1 mở hoặc cờ đang thao tác 0,10/0,08; creep L3 0,08/0,08. Các trần này là mục tiêu điều khiển để bench thu/căn chỉnh hiệu chỉnh, không phải tốc độ thật đã đo. R3 phanh cắt lệnh lái và M3; yêu cầu neutral rearm sau phanh nếu cần còn lệch.

## 6. Ngân sách đồng thời TT/servo

| Mode | Được chạy đồng thời | Khóa |
|---|---|---|
| Lái trống | M1+M2, servo giữ | Servo di chuyển phải lấy token |
| Thu | M1+M2+M3, servo giữ | Servo di chuyển → M3 dừng, lái align |
| S1 preset | M1+M2 align + S1 | M3 dừng; macro/cờ chờ token |
| Macro S3 | S3 | Lái/R1/R2/S1/cờ khóa, xe dừng |
| Cờ | M1+M2 creep/align + S4 hoặc S2 | M3 dừng; S1 chờ token |
| Căn xà | M1+M2 creep | M3/S1–S5 khóa, cam HOLD |
| Nâng/hạ | S5 settle xong mới M4 | M1–M3 zero; không khởi động cùng tick |
| Failsafe | Lệnh S3 đóng/cam HOLD khi còn điện | 4 TT neutral, macro/R2 hủy |

Logic không đưa tổng ampere hay duty cap cuối vì rail/cổng ThingBot chưa công bố/đo. Bench phải điền trần duty từng mode theo dòng tổng, sụt áp, reset, nhiệt và độ trễ receiver; khóa tổ hợp trên chỉ giảm đỉnh đồng thời, không cứu trường hợp một MG996R hoặc M4 đơn lẻ làm sụp rail.

## 7. Mất PS2 giữa macro/leo và recovery

- Timeout link >150 ms, mục tiêu dừng ≤200 ms: neutral 4 TT, hủy macro/R2, lệnh S3 đóng, cam HOLD, không thả bóng/cờ/tải. Nếu mất điện, S3 lò xo đóng và cóc/phanh/kẹp giữ thụ động là yêu cầu cơ khí phải bench.
- Firmware giữ trạng thái trước mất link trong RECOVERY_HOLD; đồng hồ 180 s vẫn chạy. Có link lại không tự chạy: neutral ≥300 ms + Start, tick arm không chuyển động, sau đó cần lệnh deadman mới.
- Mất link giữa macro: macro bị hủy, S3 đóng, recovery về RUN với lockout; số bóng đã qua cổng là không chắc chắn, lái phải đếm lại bằng mắt trước lần ○ tiếp theo.
- Mất link khi treo: cam HOLD, M4 zero, recovery về LIFT/LOWER ở trạng thái giữ; △/× phải bấm mới và cam settle lại trước M4.
- Mất điện rồi cấp lại: BOOT_NEUTRAL, không tự resume treo tải vì chưa có cảm biến/lưu trạng thái tin cậy; chỉ recovery có giám sát sau khi xác nhận móc/cóc/cột bằng mắt.
- Hết 180 s trong mọi trạng thái kể cả recovery: END_HOLD, cắt TT, giữ khóa cơ 5 s.

## 8. Code staging và kiểm chứng độc lập

Đã tạo lớp logic thuần `staging/CONTROL/control_logic.mjs`, không sửa release. Baseline SIM được sao chép tối thiểu vào staging và chạy lại nguyên trạng.

```text
node tests/control_logic.test.mjs
TOTAL pass=15 fail=0

cd staging && node SIM/tests/run_tests.mjs
TOTAL pass=52 fail=0
```

15 test mới bao phủ arm/neutral, creep/phanh rearm, collect + token servo, macro khóa toàn xe và không lặp khi giữ, macro bị từ chối khi đang chạy/S1 chưa settle, R2 dwell/pulse/cooldown, trình tự cờ, deploy creep/abort/latch guard, M4 chỉ sau cam settle, hạ bị khóa khi chưa xác nhận đường hạ, TRAVERSE khóa cứng, hạ chạm đất về LATCH, mất PS2 giữa macro, mất PS2 khi treo, abort bị từ chối khi treo, đồng hồ chạy trong recovery và END_HOLD.

Đây là PASS logic số, không phải PASS phần cứng. Code chưa nối GPIO/pulse/duty thật và chưa thay thế firmware ThingBot.

## 9. PASS / FAIL / BLOCKED

### PASS-SO

- Sơ đồ nút cuối, trạng thái leo/hạ/abort, interlock macro/R2/cờ, token servo, ngân sách tổ hợp đồng thời, creep/phanh, recovery mất PS2 và END_HOLD trong logic staging.
- Test logic mới 15/15 và baseline SIM 52/52 trên bản sao staging.

### FAIL

- Vươn cột trong trận: chưa có actuator/lò xo/nguồn chuyển động trong partial-10.
- Nhả chốt cột PINL/PINR trước nâng: chưa có liên kết điều khiển.
- Đóng/xác nhận chốt móc C07: chưa có liên kết/cảm biến.
- TRAVERSE/Nước: chưa có truyền động dọc xà; đã khóa cứng trong logic.
- M3 partial-11 giấy 0,226 m/s nhưng mô-men TT yêu cầu +33,3%; bench tải/dòng/kẹt BLOCKED nên chưa khẳng định công suất thu/thả.

### BLOCKED

- Luật V4, bao hình/trạng thái xuất phát, mốc 10 s/180 s, cảm biến và thay pin.
- Pinmap/pulse/duty map, rail/dòng/sụt áp/reset/nhiệt, receiver latency/behavior.
- Góc/thời gian S1–S5, cam cóc/phanh ba nấc, lực kẹp cờ, pocket S3, tời tải thật, caster/CG thật.
- Nguyên mẫu, bench cụm, 10 lượt thăm dò, khối xác nhận 20 lượt và trận tập.

**Một việc gỡ chặn:** cơ khí chứng minh trên fixture chuỗi vươn cột–chốt cột–nhả chốt–móc/chốt móc–cam cóc/phanh, đồng thời chốt BTC bao hình xuất phát; sau đó bench điện/PS2 theo bảng kiểm kèm theo trên đúng kit thật.
