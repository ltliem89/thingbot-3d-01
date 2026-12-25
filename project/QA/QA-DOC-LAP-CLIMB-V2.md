# QA độc lập climb-v2 — ThingBot HG-1 sprint đợt 5

**Nhãn giữ:** PARTIAL/DRAFT — SIM_UNCALIBRATED. QA tự tính lại từ `climb-v2/model_climb_v2.json`, `delta_climb_v2.csv`, `build_climb_v2.py`, `sweep_climb_v2.csv`; không tin số trong báo cáo climb. Script tái lập: `qa_climb_recalc.py` cùng thư mục.

## Kết luận

**CHƯA ĐẠT để merge như một bản hiện hành hoàn chỉnh.** Kiến trúc dual-spool quấn ngược đúng về nguyên lý đồng bộ lý tưởng và không thêm actuator, nhưng có **4 FAIL cứng phải sửa trước merge** (hành trình chốt PIN, định nghĩa bán kính cáp, sweep không hợp lệ, khối lượng phụ thuộc mục tiêu giảm chưa chứng minh) và các BLOCKED bench/luật/xà. TRAVERSE/Nước FAIL/khóa cứng là đúng.

## 1. Đồng bộ cáp dual-spool

- **PASS-SO lý tưởng:** duỗi +260 mm → cáp nâng 2:1 trả 520 mm, tang vươn cuốn 260 mm; nâng khung 80 mm → cáp nâng cuốn 160 mm, đoạn cáp vươn guide→tie dài thêm đúng 80 mm (85→165 mm). Tỉ lệ bán kính 2:1 cho đồng bộ chính xác trên giấy, không cần clutch.
- **FAIL định nghĩa bán kính:** báo cáo ghi tang nâng "core D30 r15" và tang vươn "rãnh r7,5". Nếu đó là bán kính đáy rãnh/lõi, bán kính tâm cáp = r + r_cáp. Với cáp Ø1,5 cả hai: tỉ lệ = 15,75/8,25 = **1,909**, không phải 2. Duỗi 260 mm thì cáp nâng chỉ trả **496,4 mm**, lệch **−23,6 mm**. Hệ là vòng kín (cáp nâng + cáp vươn + cột/móc) nên lệch này thành căng-chống nhau hoặc chùng, không tự triệt tiêu. **Sửa trước merge:** chốt bán kính *tâm cáp* (pitch radius) đúng 15,0/7,5 mm, đường kính cáp hai nhánh, đáy rãnh = pitch − r_cáp, một lớp cáp, và thêm phần tử đàn hồi/chỉnh neo để hấp thụ sai số chế tạo + giãn cáp.
- **BLOCKED spooling:** tang vươn cần 5,52 vòng, rộng cáp Ø1,5 chiếm 8,28/10 mm — vừa một lớp trên giấy nhưng mép flange/dung sai chưa có. Tang nâng trả 520 mm = 5,52 vòng; đường kính cáp nâng, số vòng dự trữ, một lớp hay nhiều lớp chưa chốt — nhiều lớp làm bán kính hiệu dụng đổi và phá đồng bộ.
- **FAIL căn chỉnh:** tang vươn tâm x=−24, puly dẫn x=0, khoảng dọc 300 mm → góc fleet **4,57°**, quá lớn cho tang có rãnh (cáp sẽ leo flange/mòn/chéo). DEP_CABLE2 là envelope chéo chưa có tiếp tuyến thật. Sửa: đưa puly dẫn/tang về cùng mặt phẳng cáp hoặc thêm puly đổi hướng có tính toán.

## 2. Mô-men M4: 24:72 vs 20:80 vs 6:1

QA tính lại (W = 23,27 N, lực căng tang = W/2, η đai 0,9): khớp báo cáo climb.

| Tỉ số | Tốc độ không tải | Duỗi 260 | Nâng 80 | Mô-men TT yêu cầu | Nếu 1,0 kg·cm là stall: tốc độ nâng có tải* |
|---|---:|---:|---:|---:|---:|
| 24:72 (3:1) | 21,73 mm/s | 11,97 s | 3,68 s | 0,659 kg·cm | ~7,41 mm/s → nâng 80 mm ~10,8 s |
| 20:80 (4:1) | 16,30 mm/s | 15,95 s | 4,91 s | 0,494 kg·cm | ~8,24 mm/s → ~9,7 s |
| 16:96 (6:1) | 10,86 mm/s | 23,93 s | 7,36 s | 0,329 kg·cm | ~7,28 mm/s → ~11,0 s |

\* Mô hình DC tuyến tính tốc độ ∝ (1 − mô-men/stall), chỉ để cảnh báo độ nhạy, không phải số đo.

- **PASS-SO số học** mô-men/tốc độ không tải; đai GT2 24:72 tâm 55 mm: đai tính 210,2 mm, góc ôm puly nhỏ 147,7°, ~9,85 răng ăn khớp — đạt. 20:80 cùng tâm 55: đai 216,6 mm, ôm 139,4°, 7,74 răng — cần đổi đai khi chuyển dự phòng, ghi rõ trong BOM.
- **BLOCKED quyết định tỉ số:** 83 rpm và 1,0 kg·cm chưa rõ không tải/stall/rated, chưa đường cong mô-men–tốc độ–dòng của TT thật ở áp pin thấp. Nếu 1,0 là stall, lợi thế tốc độ của 24:72 biến mất khi nâng và dòng/nhiệt xấu nhất. **Không chốt 24:72 trước bench TT**; ghi cả hai phương án + đai tương ứng.
- Lực căng cáp vươn: mô-men TT khi duỗi ở lực đỉnh cổng 20 N là 0,567 kg·cm (3:1) — cùng cỡ nâng xe. Ma sát cột là biến quyết định, chưa đo.

## 3. Cửa sổ cờ→móc 18 s (115→133 s)

- **FAIL/BLOCKED cạnh tranh:** duỗi không tải đã 11,97 s, còn ~6 s cho khóa chốt + căn chỉnh + bắt móc + preload, chưa kể tốc độ có tải/creep cuối hành trình. 20:80 duỗi 15,95 s không tải — không kịp cửa sổ 18 s nếu bắt đầu duỗi sau cờ. Cứu hộ móc 139 s (24 s) khả thi hơn trên giấy.
- **Sửa trước merge:** chốt chiến thuật thời điểm duỗi (trước cờ khi lái tới núi? trong vòng 2?) kèm rủi ro bao hình/va chạm khi lái cột vươn, hoặc ghi rõ mốc hook cạnh tranh BLOCKED và kế hoạch chính là cứu hộ. Không ghi 11,97 s như thời gian duỗi thật.

## 4. Trình tự S5 cam / Bowden / chốt PIN

- **FAIL hành trình chốt:** PINL/R mô hình dài 34 mm, tâm x=±42, đầu chốt tới x=±25; ống cột trên C02 x=±(36..48). Để đầu chốt rút khỏi ống trên cần hành trình **≥23 mm**, không phải ≥8 mm như báo cáo. Tang S5 r15 quay 50° chỉ kéo cung **13,09 mm**; ở LIFT_RELEASE −25° chỉ **6,54 mm** — thiếu ngay cả so với con số 8 mm tự khai. **Sửa trước merge:** thiết kế lại chốt ngắn ăn một thành/detent, hoặc đòn bẩy ≥2:1, và bảng hành trình từng góc cam ≥ hành trình nhả + 1 mm.
- **BLOCKED cam đa chức năng:** chưa profile cam cho cóc/phanh/chốt tại 5 góc −50/−25/0/+25/+50°, chưa lực Bowden/hysteresis, routing Bowden envelope chồng M3 (xem mục 6). MG996R span 100° khả thi trên giấy, pulse/góc thật BLOCKED.
- Trình tự trạng thái (duỗi khi chốt kéo → khóa → bắt móc → preload → nhả chốt → nâng → hạ → chốt vào lại → thu) **PASS-SO logic**, gồm cấm lỗ trung gian và cấm bắt móc ở chiều dài dở.

## 5. Latch C07

- **BLOCKED hình học:** ngón latch 6×14×36 tại x=±24 nằm sát mặt trong con lăn C06 (x=27..43); chưa trục quay, lò xo, họng móc, tiết diện xà, liên kết chỉ thị đỏ/xanh trong mô hình — LOCKRETL/R chỉ là khối 4×10×10 tại x=±32 chồng vùng con lăn. Tuyên bố "tự khóa dưới tải" và "cờ xanh = đã đóng" chưa có cơ cấu chứng minh; nguy cơ cờ xanh giả chưa loại trừ.
- C07 còn `provisional=False` trong khi C07R `True` — sửa nhãn nhất quán.
- PASS-SO nguyên lý: latch thụ động, không servo giữ tải, cấm preload khi chưa xanh.

## 6. Envelope / sweep

- **PASS-SO bao chi tiết mới:** x tối đa 117 mm (<145), z thấp nhất −152 mm, y thu gọn ≤427 mm (chi tiết mới), y vươn ≤687 mm — không vượt bao đã biết. Hợp lệ bao mở/xuất phát vẫn BLOCKED BTC.
- **FAIL sweep không hợp lệ, "0 REVIEW" là giả tạo:**
  1. Lỗi liệt kê cặp: chỉ xét `q.id > p.id` theo thứ tự chữ, nên cặp mà chi tiết focus có id lớn hơn bị bỏ sót (ví dụ PIN_YOKE_L–PINL không xuất hiện).
  2. Envelope cáp/Bowden đứng yên theo dy (DEP_CABLE không `anim=mast`), 64 dòng giống hệt nhau ở cả 4 độ vươn — không kiểm được cáp khi cột vươn/nâng.
  3. Tự động phân loại mọi chồng lấn có tên CABLE/BOWDEN là "khớp khai báo": BOWDEN_R chồng **M3** (pen_y 22 mm), DEP_CABLE2 chồng SHELL1/PAD5/FANCHBR — đây là routing xuyên chi tiết, phải REVIEW.
  4. Không có tư thế nâng khung +80 mm, bỏ qua rotation.
  **Sửa trước merge:** sweep lại đúng cặp, envelope cáp theo từng pha, không tự khai báo, gồm pha nâng.

## 7. Mass / CG / caster 300 chi tiết

QA tính lại khớp: **300 chi tiết**, mass **2.372,25 g**, CG **−4,62/138,29/−25,18 mm**, caster khay 0 **28,55%**.

- **FAIL phụ thuộc mục tiêu giảm khối lượng:** tổng giảm mục tiêu trong delta là **48,9 g** (F01 −10,4; SHELL1 −4,4; A08 −5,1; C05 −4; C06L/R −10; WP2 −5; DR1 −6; C07 −6; trừ LOCKRET +1). Không đạt các mục tiêu này mass = **2.421,15 g**, vượt 2.400 g ngay cả không tính bóng. Chỉ riêng F01/SHELL1/A08 không đạt: 2.392,15 g, tính 8 bóng 2.413,75 g. Merge phải ghi mass là **mục tiêu**, kèm danh sách giảm đích danh + coupon độ cứng, không ghi như khối lượng candidate đã có.
- Caster biên dưới mỏng: CGz chỉ cách ngưỡng 28% **0,86 mm**. Khay 8 (8×2,7 g): caster 28,47% (bóng z=−40) đến 28,93% (z=+40), 28,68% tại z=−2 — trong 29±1% trên giấy, chưa cân bốn điểm: BLOCKED thật.
- Dịch TB2 +10 mm/RX1 +5 mm bù caster: khe dây/đầu nối chưa kiểm — BLOCKED.
- 129/300 chi tiết provisional, 457,6 g (19,3%) — khối lượng chưa chắc chắn lớn.
- Trần actuator PASS-SO: vẫn M1–M4 TT, S1–S5 servo, không thêm actuator.

## 8. Mất điện / mất PS2

- **BLOCKED/FAIL khẳng định:** "lò xo về khóa" chưa chứng minh cho S5 cam: khi mất điện/mất tín hiệu, servo MG996R có bị lực lò xo cóc/phanh + Bowden kéo ngược cam qua hộp số hay không chưa đo; hành vi receiver khi mất PS2 (giữ pulse/neutral) chưa bench. Đang duỗi dở mà chốt đang kéo ra: mất điện có thể để cột không khóa — trình tự cấm bắt móc dở là đúng nhưng trạng thái giữ cột bằng hai cáp phụ thuộc đồng bộ cáp mục 1.
- PASS-SO logic recovery: neutral ≥300 ms + Start, không tự nhảy bước, đang treo chỉ HOLD/LOWER.

## 9. Đồng bộ điều khiển

- **FAIL chưa đồng bộ:** control-v2 vẫn ghi DEPLOY_ALIGN là "cột đã vươn trước trận", FAIL vươn cột/nhả chốt/chốt móc. Merge climb-v2 phải cập nhật sơ đồ nút/trạng thái/logic/test theo trình tự climb-v2 (gồm góc S5 sau khi sửa hành trình chốt) và chạy lại test, không để hai tài liệu mâu thuẫn trong một bản.

## PASS / FAIL / BLOCKED

**PASS-SO:** nguyên lý đồng bộ cáp lý tưởng; số học mô-men/tốc độ không tải/đai; trình tự trạng thái leo; latch thụ động không servo giữ tải; bao chi tiết mới trong giới hạn đã biết; mass/CG/caster tính lại khớp (với mục tiêu giảm); trần 4TT/5servo; TRAVERSE khóa cứng.

**FAIL (sửa trước merge/16:05):**
1. Hành trình nhả chốt: cần ≥23 mm theo mô hình, S5 chỉ kéo 6,54 mm @−25° / 13,09 mm @−50°.
2. Bán kính cáp chưa chốt pitch radius: lệch đồng bộ tới 23,6 mm/duỗi; fleet angle 4,57°.
3. Sweep 0 REVIEW không hợp lệ (lỗi cặp, envelope tĩnh, tự khai báo chồng lấn, thiếu pha nâng).
4. Mass 2.372,25 g phụ thuộc 48,9 g mục tiêu giảm; không đạt là 2.421,15 g FAIL 2.400 g.
5. Cửa sổ cờ→móc 18 s chưa có chiến thuật thời điểm duỗi; tốc độ duỗi/nâng là không tải.
6. Control-v2 chưa cập nhật trình tự climb-v2; nhãn provisional C07 sai.

**BLOCKED:** Luật V4/bao xuất phát-mở/xà Đất; đường cong TT mô-men–tốc độ–dòng và chọn 24:72 vs 20:80; ma sát cột/lực Bowden/latch; profile cam S5; cân mass/CG/caster bốn điểm; coupon/fixture/bench treo–hạ–mất điện; STL/STEP climb-v2.

**Một việc gỡ chặn ưu tiên:** sửa thiết kế chốt + pitch radius cáp trên giấy, rồi fixture cột–tời–móc đo lực duỗi, hành trình nhả chốt, tốc độ/dòng M4 hai tỉ số và giữ tải mất điện. Trước fixture này không merge climb-v2 thành bản hiện hành hoàn chỉnh, không gọi sẵn sàng in/thi.
