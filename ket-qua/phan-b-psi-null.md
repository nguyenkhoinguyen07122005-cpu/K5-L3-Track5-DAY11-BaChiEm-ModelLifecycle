# Phần B · 1. PSI khi không có trôi

H0: tháng vận hành là mẫu ngẫu nhiên n=800 rút từ cùng phân phối với 977 hồ sơ kiểm định.
Phân phối không: 2000 mẫu bootstrap (rút có hoàn lại), hạt giống 11.

| Đặc trưng | trung vị | phân vị 95 | phân vị 99 | lớn nhất |
|---|---:|---:|---:|---:|
| Điểm bài kiểm tra | 0.004 | 0.012 | 0.017 | 0.025 |
| Số lần vi phạm | 0.003 | 0.009 | 0.014 | 0.020 |
| Số năm kinh nghiệm | 0.004 | 0.012 | 0.017 | 0.029 |
| Loại xe | 0.002 | 0.008 | 0.012 | 0.022 |
| **PSI lớn nhất trong 4 đặc trưng** | 0.007 | 0.014 | 0.019 | 0.029 |

## Kiểm tra chéo: xấp xỉ χ² (Yurdakul & Naranjo 2020)

Khi H0 đúng và n lớn: PSI ≈ (1/M + 1/N)·χ²(B−1), M=977, N=800, B = số khoảng.
Ngưỡng 99% một đặc trưng dùng α=0.01; ngưỡng cho PSI lớn nhất của 4 đặc trưng dùng α=0.01/4 (Bonferroni).

Bootstrap ở trên giữ cố định tập gốc và chỉ rút lại tháng, nên hệ số đúng là 1/N; (1/M + 1/N) dành cho trường hợp cả hai đều là mẫu.

| Đặc trưng | B | χ² 99%, hệ số 1/N | χ² 99.75%, hệ số 1/N | χ² 99%, hệ số 1/M+1/N | p99 bootstrap |
|---|---:|---:|---:|---:|---:|
| Điểm bài kiểm tra | 5 | 0.017 | 0.021 | 0.030 | 0.017 |
| Số lần vi phạm | 4 | 0.014 | 0.018 | 0.026 | 0.014 |
| Số năm kinh nghiệm | 5 | 0.017 | 0.021 | 0.030 | 0.017 |
| Loại xe | 3 | 0.012 | 0.015 | 0.021 | 0.012 |

Hai cách gần nhau thì ngưỡng đáng tin. Lệch nhiều thường do: khoảng gần rỗng, sàn tỉ lệ 0.001 trong psi(),
hoặc N nhỏ khiến xấp xỉ tiệm cận chưa đúng. Khi lệch, tin bootstrap (không cần giả định tiệm cận).

## Tháng quan sát so với phân phối không

p = (số mẫu không có PSI lớn nhất ≥ quan sát + 1) / (số mẫu + 1)

| Tháng | PSI lớn nhất | đặc trưng | p bootstrap | ≥ 0.10? | ≥ 0.25? |
|---|---:|---|---:|---|---|
| T1 | 0.012 | Điểm bài kiểm tra | 0.1059 | không | không |
| T2 | 0.009 | Số năm kinh nghiệm | 0.3018 | không | không |
| T3 | 0.174 | Số năm kinh nghiệm | 0.0005 | có | không |
| T4 | 1.286 | Điểm bài kiểm tra | 0.0005 | có | có |
| T5 | 0.182 | Số năm kinh nghiệm | 0.0005 | có | không |
| T6 | 0.173 | Số năm kinh nghiệm | 0.0005 | có | không |

Ghi chú: PSI có độ chệch dương khi n nhỏ (khoảng trống chia nhỏ làm PSI > 0 ngay cả khi không trôi).
Ngưỡng 0.10/0.25 là kinh nghiệm ngành, không gắn với cỡ mẫu; phân vị 99 ở trên mới là ngưỡng cho n này.
