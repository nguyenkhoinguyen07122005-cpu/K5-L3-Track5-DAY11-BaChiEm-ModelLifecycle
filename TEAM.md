# TEAM · Track 5 · Day 11

- **Tên nhóm** BaChiEm
- **Lớp** L3
- **Nhóm đọc chéo ma trận kiểm soát của chúng tôi**

## Thành viên

Trên fork công khai, dùng tên GitHub và để trống họ tên, MSSV. Ghi phần việc ở Lab 11 và capstone vào cột Phân công.

| STT | Tên GitHub | Họ và tên | MSSV | Phân công |
|---:|---|---|---|---|
| 1 | @nguyenkhoinguyen07122005-cpu | Nguyễn Khôi Nguyên | 2A202603453 | Mạch 1: ba chu trình (`cong-phe-duyet.csv`, `tai-hien.csv`, ba dòng đầu `nguong.csv`); mạch 2: Lab 11 Phần B (`lab-11-phan-b/tra-loi.md`, `ket-qua/phan-b-*`); chép Charter từ Ngày 10 |
| 2 | @ngocsangnguyen | Nguyễn Ngọc Sang | 2A202603444 | Mạch 3: Lab 11 Phần A bước 1–6 (`ket-qua/`, dòng 4 `nguong.csv`, `nhat-ky-giam-sat.csv`, `bao-cao-vong-doi.md` mục 1–5, `lab-11.md`) |
| 3 | @daothithuphuong-1801 | Đào Thị Thu Phương | 2A202603457 | Mạch 4: `bao-cao-vong-doi.md` mục 6 đối chiếu ca thật, `capstone/khung-ai/ma-tran-kiem-soat.csv`, mục "Vòng đời mô hình" trong Charter |

## Vai trong ba chu trình và Lab 11

Vai đổi sau mỗi chu trình: **Người gõ** (sửa file CSV, JSON, Markdown), **Người đọc** (đọc to dữ liệu, bản tóm tắt, đối chiếu số với `ket-qua/`, giữ giờ), **Người chạy** (chạy script, ghi kết quả vào `ngay-11/lab-11.md`).

| Phần | Người gõ | Người đọc | Người chạy |
|---|---|---|---|
| Chu trình 1 · Cổng và bằng chứng | @nguyenkhoinguyen07122005-cpu | @ngocsangnguyen | @daothithuphuong-1801 |
| Chu trình 2 · Tái hiện quyết định | @nguyenkhoinguyen07122005-cpu | @daothithuphuong-1801 | @ngocsangnguyen |
| Chu trình 3 · Ngưỡng | @nguyenkhoinguyen07122005-cpu | @ngocsangnguyen | @daothithuphuong-1801 |
| Lab 11 | @ngocsangnguyen | @daothithuphuong-1801 | @ngocsangnguyen |

## INDIVIDUAL

Mỗi bạn sao chép mục dưới đây và ghi một việc cụ thể mình đã làm cùng một điều mình học được.

### @nguyenkhoinguyen07122005-cpu

- Việc đã làm: Làm ba chu trình: chọn bằng chứng và người ký cho năm cổng G1–G5 (`cong-phe-duyet.csv`), xác định tám vật cần để tái hiện quyết định của chị N. (`tai-hien.csv`), đặt ngưỡng cảnh báo và dừng cho PSI, tỷ lệ khớp, DI giới tính (`nguong.csv`); làm Phần B: đăng ký trước giả thuyết và commit trước khi chạy `kiem_dinh.py`, đọc PSI dưới H0, đa kiểm định, CUSUM, lực kiểm định của DI và bắt sáu đoạn lỗi trong báo cáo giám sát thuê ngoài.
- Điều học được: Mình hiểu rằng giám sát mô hình không chỉ cần theo dõi kết quả mà còn phải ghi lại đầy đủ mọi thay đổi trong quá trình vận hành. Một thay đổi ngưỡng không được ghi nhật ký có thể khiến việc truy vết và giải thích quyết định trở nên khó khăn; p-value nhỏ cũng không đồng nghĩa với mức độ trôi lớn.

### @ngocsangnguyen

- Việc đã làm: Hoàn thành Lab 11 Phần A bước 1–6: huấn luyện v2, đăng ký phiên bản 2.0 và đưa qua các cổng, giữ lịch sử lần bị từ chối; bổ sung dòng LECH_TY_LE_DUYET, lập nhật ký giám sát sáu tháng, tái hiện T5/T6 và quyết định Q04002; hoàn thiện báo cáo mục 1–5 và ghi chép Lab. Số liệu trong báo cáo được đối chiếu với kết quả lưu tại `ket-qua/`.
- Điều học được: Cùng phiên bản và cùng trọng số chưa bảo đảm quyết định hợp lệ nếu ngưỡng vận hành khác ngưỡng được duyệt. Cần đối chiếu chỉ số giám sát với sổ đăng ký, nhật ký quyết định và nhật ký thay đổi để tìm nguyên nhân; 84 đề xuất bị đổi không đồng nghĩa 84 quyết định cuối sai, và khi so sánh ảnh hưởng theo giới phải xét cả số lượng lẫn tỷ lệ trong từng nhóm.

### @daothithuphuong-1801

- Việc đã làm:
- Điều học được:
