# Phần B · 4. DI giới tính nhiễu đến đâu?

Khoảng tin cậy 95% bootstrap theo phân tầng giới (2000 lần, hạt giống 11).

| Tháng | n nữ | DI | KTC 95% | KTC chứa 0.80? |
|---|---:|---:|---|---|
| T1 | 112 | 0.91 | [0.75, 0.99] | có |
| T2 | 95 | 0.90 | [0.78, 0.99] | có |
| T3 | 105 | 0.99 | [0.79, 1.00] | có |
| T4 | 108 | 0.99 | [0.91, 1.00] | không |
| T5 | 283 | 0.83 | [0.71, 0.96] | có |
| T6 | 268 | 0.62 | [0.50, 0.75] | không |

## Cỡ mẫu nữ cần để phát hiện DI giảm (một phía, α = 0.05, lực 0.80, p_nam = 0.59 lấy từ T1–T2)

| DI thật | p_nữ | n nữ cần | ≈ số tháng gộp (≈100 nữ/tháng) |
|---:|---:|---:|---:|
| 0.85 | 0.504 | 1217 | 13 |
| 0.80 | 0.474 | 362 | 4 |
| 0.75 | 0.445 | 171 | 2 |
| 0.70 | 0.415 | 99 | 1 |

H0: DI = 0.91 (mức lúc kiểm định). Công thức xấp xỉ chuẩn cho một tỷ lệ so với giá trị cho trước;
bỏ qua nhiễu của p_nam, nên con số là cận dưới.
