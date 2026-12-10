# Lab 11 · Phần C (điểm thưởng, tối đa +10): ba kỹ thuật giám sát đang dùng trong công nghiệp

Phần A, B hỏi *ai duyệt, khi nào dừng*. Phần C hỏi: **công cụ kỹ thuật nào giúp phát hiện sớm hơn, và nó im lặng ở đâu?**
Ba kỹ thuật dưới đây đều có thư viện thật đang dùng năm 2025–2026; trong lab ta viết lại bằng thư viện chuẩn Python để đọc được từng dòng.

| Kỹ thuật | Bản công nghiệp | Câu hỏi nó trả lời |
|---|---|---|
| CBPE: ước lượng hiệu năng không cần nhãn | NannyML (CBPE, M-CBPE) | Nhãn về chậm vài tháng. Trong lúc chờ, mô hình còn tốt không? |
| Dự đoán tuân thủ (conformal prediction) | MAPIE 1.x | Ca nào mô hình không đủ chắc, phải chuyển người? Bảo đảm thống kê còn giữ không? |
| Ký số mô hình + cấu hình | OpenSSF Model Signing (OMS) v1.0, Sigstore | Thứ đang chạy có đúng là thứ đã qua cổng không? |

## Cách chạy

```bash
python3 scripts/huan_luyen.py --ten v2 --cau-hinh du-lieu/driverfast-v2.txt   # nếu chưa có ket-qua/v2-mo-hinh.json
python3 scripts/nang_cao.py tat-ca
```

Kết quả ở `ket-qua/phan-c-cbpe.md`, `phan-c-conformal.md`, `phan-c-ky.md` và `ket-qua/chu-ky-van-hanh.json`. Điền `tra-loi.md`, giữ nguyên nhãn trước dấu `:`.

## 1 · CBPE (Confidence-Based Performance Estimation)

Nếu xác suất đã hiệu chỉnh tốt, một hồ sơ điểm 0,80 được duyệt thì đúng với xác suất 0,80. Cộng các xác suất đó lại là độ chính xác *kỳ vọng*, tính được ngay khi mô hình chấm điểm. NannyML nêu các giả định: xác suất hiệu chỉnh tốt, dữ liệu mới không rơi vào vùng chưa thấy, **không có trôi khái niệm**, dữ liệu tham chiếu không phải tập huấn luyện.

Việc cần làm: so cột ước lượng với cột thật. Tháng nào CBPE "báo yên" trong khi mô hình đang sai nhiều? Giả định nào bị vi phạm (đối chiếu `du-lieu/nhat-ky-thay-doi.csv`)?

## 2 · Split conformal

Hiệu chuẩn trên T1: lấy ngưỡng q̂ sao cho 90% hồ sơ T1 có nhãn đúng nằm trong tập dự đoán. Với hồ sơ mới, tập dự đoán là {DUYET}, {TU_CHOI} hoặc cả hai. Tập hai nhãn là tín hiệu "chuyển người xét", có ngay lúc ra quyết định. Bảo đảm 90% chỉ đúng khi dữ liệu mới **hoán đổi được** với dữ liệu hiệu chuẩn. Nghiên cứu 2026 cho thấy dưới trôi khái niệm thuần, độ phủ có thể rơi từ 0,90 xuống 0,40 trong khi chỉ số không cần nhãn vẫn đẹp.

Việc cần làm: tìm tháng độ phủ rơi; so độ phủ Nam/Nữ. Bảo đảm 90% là *trung bình chung*, không phải cho từng nhóm. Biến thể Mondrian (hiệu chuẩn riêng từng nhóm) sửa điều này.

## 3 · Ký số cấu hình vận hành

OMS v1.0 (OpenSSF, 4/2025) đóng gói mô hình thành một tuyên bố in-toto: danh sách đường dẫn + SHA-256 từng file, bọc trong DSSE và ký bằng Sigstore (chứng thư ngắn hạn Fulcio, ghi nhật ký minh bạch Rekor). Lab mô phỏng bằng HMAC-SHA256 và ký thêm **cấu hình vận hành** (ngưỡng 0.50 do UB_AI duyệt ở TD-01). Hệ thống chỉ nạp cấu hình có chữ ký hợp lệ.

Việc cần làm: xem tháng nào bị từ chối và bao nhiêu quyết định đã bị lật. Thử sửa `0.50` thành `0.58` trong `ket-qua/chu-ky-van-hanh.json` rồi chạy lại `ky`: điều gì xảy ra? (Nhớ xóa file và chạy lại để khôi phục.)

## Nguồn đọc thêm

- NannyML, How it works: Performance estimation. https://nannyml.readthedocs.io/en/stable/how_it_works/performance_estimation.html
- CBPE dưới trôi khái niệm, arXiv 2209.15112. https://arxiv.org/abs/2209.15112
- MAPIE. https://mapie.readthedocs.io/
- Auditing Conformal Prediction under Distribution Shift (2026). https://link.springer.com/article/10.1007/s41060-026-01363-8
- Model Transparency v1.0 (Sigstore blog). https://blog.sigstore.dev/model-transparency-v1.0/
- OMS spec v1.0. https://github.com/ossf/model-signing-spec/blob/main/spec/v1.0.md
