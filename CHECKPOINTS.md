# Các chặng và điểm tự kiểm · Ngày 11

Mỗi chặng có một điểm kiểm tra. Chưa qua điểm kiểm tra thì gọi giảng viên trước khi sang chặng sau; hết giờ thì vẫn chữa theo đáp án.

| Giờ | Chặng | Ra được | Điểm kiểm tra |
|---|---|---|---|
| 0:10–0:30 | Chu trình 1 · Cổng và bằng chứng | `ngay-11/cong-phe-duyet.csv`: G1–G5 có bằng chứng, người ký, lý do | `python3 scripts/kiem_cong.py` không còn `✗`; nhóm nói được vì sao người kiểm định không phê duyệt |
| 0:30–0:50 | Chu trình 2 · Tái hiện | `ngay-11/tai-hien.csv`: V1–V8 | `python3 scripts/kiem_tai_hien.py` không còn `✗`; nhóm nói được vì sao mô hình hôm nay không dùng được |
| 0:50–1:10 | Chu trình 3 · Ngưỡng | `ngay-11/nguong.csv`: ba dòng đầu | `python3 scripts/kiem_nguong.py` không còn `✗`; mỗi ngưỡng dừng có người được dừng |
| 1:20–1:30 | Lab 11 · Bước 1 · Sổ đăng ký | `ket-qua/so-mo-hinh.json`, mục 1 | `python3 scripts/dang_ky.py xem`: 2.0 ở VAN_HANH, lịch sử có một lần bị từ chối |
| 1:30–1:38 | Lab 11 · Bước 2 · Giám sát | `ket-qua/theo-doi.md`, `ket-qua/canh-bao.md`, dòng thứ tư của `nguong.csv` | Bảng cảnh báo in ra đủ bốn chỉ số, sáu tháng |
| 1:38–1:50 | Lab 11 · Bước 3 · Nhật ký giám sát | `ngay-11/nhat-ky-giam-sat.csv`, mục 2 | Mức của từng tháng khớp `ket-qua/canh-bao.md`; tháng chạm ngưỡng dừng có người dừng |
| 1:50–1:58 | Lab 11 · Bước 4 · Tháng 6 | mục 3 | Nhóm nói được ngưỡng nào đã dùng, ngưỡng nào được duyệt, bao nhiêu hồ sơ bị ảnh hưởng |
| 1:58–2:06 | Lab 11 · Bước 5 · Con người, đề xuất | mục 4, mục 5 | Có tên người được dừng và thời hạn bằng số |
| 2:06–2:10 | Lab 11 · Bước 6 · Ghi chép | `ngay-11/lab-11.md` | `python3 -m labkit` in `Sẵn sàng nộp` |
| 2:10–2:45 | Capstone | `capstone/khung-ai/ma-tran-kiem-soat.csv`, mục “Vòng đời mô hình” trong Charter | `python3 -m labkit --capstone` in `Sẵn sàng nộp cả phần capstone` |
