# Ba biểu đồ giám sát, bốn tháng đầu · chu trình 3

> Trích từ giám sát DriverFast 2.0, tháng 1 đến tháng 4 sau triển khai. Không sửa file này.
> Lúc kiểm định (Ngày 10): tỷ lệ khớp với quyết định của nhân viên 0.69, DI giới tính 0.91.

## Biểu đồ 1 · PSI lớn nhất của các đặc trưng đầu vào (càng cao càng xấu)

| T1 | T2 | T3 | T4 |
|---|---|---|---|
| 0.01 | 0.01 | 0.17 | 1.29 |

Đặc trưng gây ra: T3 là số năm kinh nghiệm; T4 là điểm bài kiểm tra.

## Biểu đồ 2 · Tỷ lệ quyết định cuối của nhân viên trùng với đề xuất của mô hình (càng thấp càng xấu)

| T1 | T2 | T3 | T4 |
|---|---|---|---|
| 0.71 | 0.72 | 0.69 | 0.57 |

## Biểu đồ 3 · DI giới tính: tỷ lệ đề xuất duyệt của nữ chia cho nam (càng thấp càng xấu; khoảng 100 ứng viên nữ mỗi tháng)

| T1 | T2 | T3 | T4 |
|---|---|---|---|
| 0.91 | 0.90 | 0.99 | 0.99 |

Với mỗi biểu đồ, điền `ngay-11/nguong.csv`: ngưỡng cảnh báo, ngưỡng dừng, **ai có quyền dừng mô hình** (mã trong `du-lieu/vai-tro.csv`), và hành động khi chạm ngưỡng dừng.
