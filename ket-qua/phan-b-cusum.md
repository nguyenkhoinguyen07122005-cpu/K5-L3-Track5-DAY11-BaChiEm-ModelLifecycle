# Phần B · 3. CUSUM trên chuỗi đề xuất duyệt

Chuỗi: 4800 quyết định xếp theo mã. Mốc p0 = tỷ lệ duyệt T1–T2 = 0.593 (giai đoạn I, coi là ổn định).
z_i = (x_i − p0)/0.491. S⁺ = max(0, S⁺ + z − k), S⁻ = max(0, S⁻ − z − k); báo khi S > h. k = 0.5, h = 5.0; đặt lại về 0 sau mỗi báo.

| Lần báo | Phía | Mã quyết định | Tháng | Ước lượng điểm bắt đầu (lần cuối S = 0) | Tháng bắt đầu |
|---|---|---|---|---|---|
| 1 | giảm | Q01503 | T2 | Q01494 | T2 |
| 2 | giảm | Q01651 | T3 | Q01644 | T3 |
| 3 | tăng | Q02421 | T4 | Q02406 | T4 |
| 4 | giảm | Q03213 | T5 | Q03204 | T5 |
| 5 | giảm | Q04116 | T6 | Q04107 | T6 |

Tổng số lần báo (kể cả báo lặp sau khi đặt lại): 34. Bảng chỉ giữ lần báo đầu tiên của mỗi (phía, tháng).
Lưu ý: CUSUM chỉ nói chuỗi đã đổi và đổi khoảng từ đâu; nó không nói vì sao. Phải nối với nhật ký thay đổi và cột nguong.
