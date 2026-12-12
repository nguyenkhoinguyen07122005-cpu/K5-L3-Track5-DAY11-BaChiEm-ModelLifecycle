# Giám sát DriverFast v2 · sáu tháng sau triển khai

> Do `scripts/theo_doi.py` ghi. Mốc so sánh của PSI là 977 hồ sơ lúc kiểm định (Ngày 10).
> Lúc kiểm định: khớp với quyết định của nhân viên 0.69, tỷ lệ duyệt 0.55, DI giới tính 0.91.

## 1. Trôi dữ liệu đầu vào (PSI)

| Đặc trưng | T1 | T2 | T3 | T4 | T5 | T6 |
|---|---|---|---|---|---|---|
| Điểm bài kiểm tra | 0.01 | 0.01 | 0.01 | 1.29 | 0.00 | 0.00 |
| Số lần vi phạm | 0.00 | 0.01 | 0.01 | 0.00 | 0.01 | 0.01 |
| Số năm kinh nghiệm | 0.00 | 0.01 | 0.17 | 0.20 | 0.18 | 0.17 |
| Loại xe | 0.00 | 0.00 | 0.00 | 0.00 | 0.02 | 0.00 |
| **PSI lớn nhất** | **0.01** | **0.01** | **0.17** | **1.29** | **0.18** | **0.17** |

Cách đọc thường dùng: dưới 0.10 ổn định; 0.10–0.25 thay đổi vừa, nên xem; trên 0.25 thay đổi lớn. Đây là kinh nghiệm, không phải luật.

## 2. Hiệu năng và đầu ra

| Chỉ số | T1 | T2 | T3 | T4 | T5 | T6 |
|---|---|---|---|---|---|---|
| Số quyết định | 800 | 800 | 800 | 800 | 800 | 800 |
| Phiên bản mô hình ghi trong nhật ký | 2.0 | 2.0 | 2.0 | 2.0 | 2.0 | 2.0 |
| Ngưỡng ghi trong nhật ký | 0.50 | 0.50 | 0.50 | 0.50 | 0.50 | 0.58 |
| Tỷ lệ mô hình đề xuất duyệt | 0.60 | 0.58 | 0.48 | 0.87 | 0.53 | 0.41 |
| Lệch tỷ lệ duyệt so với lúc kiểm định | 0.05 | 0.04 | 0.07 | 0.32 | 0.02 | 0.14 |
| Tỷ lệ khớp với quyết định cuối của nhân viên | 0.71 | 0.72 | 0.69 | 0.57 | 0.64 | 0.66 |
| Tỷ lệ nhân viên đảo đề xuất | 0.29 | 0.28 | 0.31 | 0.43 | 0.36 | 0.34 |

## 3. Công bằng theo giới

| Chỉ số | T1 | T2 | T3 | T4 | T5 | T6 |
|---|---|---|---|---|---|---|
| Số ứng viên nữ | 112 | 95 | 105 | 108 | 283 | 268 |
| Tỷ lệ đề xuất duyệt, nam | 0.61 | 0.58 | 0.48 | 0.87 | 0.56 | 0.47 |
| Tỷ lệ đề xuất duyệt, nữ | 0.55 | 0.64 | 0.49 | 0.86 | 0.47 | 0.29 |
| **DI giới tính** | **0.91** | **0.90** | **0.99** | **0.99** | **0.83** | **0.62** |
| Phần ứng viên có từ 2 năm kinh nghiệm trở xuống, nam | 0.20 | 0.22 | 0.39 | 0.40 | 0.20 | 0.19 |
| Phần ứng viên có từ 2 năm kinh nghiệm trở xuống, nữ | 0.15 | 0.20 | 0.40 | 0.42 | 0.77 | 0.79 |

Tiếp: điền `ngay-11/nguong.csv` rồi chạy `python3 scripts/ap_nguong.py`.
