# Tờ trả lời Lab 11 · Phần B

> Thay mỗi `…` bằng câu trả lời. Giữ nguyên phần chữ trước dấu `:` vì máy chấm đọc theo nhãn. Số lấy từ `ket-qua/phan-b-*.md`, giữ đúng số chữ số thập phân trong file.

## 0 · Đăng ký trước (điền và commit TRƯỚC khi chạy `scripts/kiem_dinh.py`)

| Câu | H0 | H1 | α | Một phía hay hai phía |
|---|---|---|---|---|
| PSI tháng t | Phân phối đầu vào tháng t không khác phân phối của tập gốc, PSI quan sát được chỉ do nhiễu lấy mẫu | Phân phối đầu vào tháng t khác phân phối của tập gốc | 0.05 | Một phía (đuôi phải: PSI lớn) |
| Đặc trưng × tháng | Phân phối của đặc trưng tại ô đang xét không thay đổi so với phân phối tham chiếu | Phân phối của đặc trưng tại ô đang xét có thay đổi | 0.05 | Một phía (đuôi phải: χ² lớn) |
| Tỷ lệ duyệt theo thời gian | Tỷ lệ duyệt ổn định quanh mức nền, không có dịch chuyển có ý nghĩa theo thời gian | Tỷ lệ duyệt dịch chuyển khỏi mức nền theo chiều tăng hoặc giảm | 0.05 | Hai phía |
| DI giới tính tháng t | DI giới tính tháng t ≥ 0.80 | DI giới tính tháng t < 0.80 | 0.05 | Một phía (phía trái) |

## 1 · PSI dưới H0

- Phân vị 99 của PSI lớn nhất dưới H0: 0.019
- Các tháng bác bỏ H0 ở α đã đăng ký: T3, T4, T5, T6 (p bootstrap 0.0005 ≤ 0.05); T1 (p = 0.1059) và T2 (p = 0.3018) không đủ bằng chứng để bác bỏ H0.
- Ở n = 800, ngưỡng 0,10 khắt khe hay lỏng so với phân phối không, vì sao: Lỏng. Ngưỡng 0.10 cao hơn rất nhiều so với phân vị 99 của phân phối không (0.019), nên một tháng có PSI từ 0.03 đến 0.09 đã vượt mức thường thấy dưới H0 và có thể có ý nghĩa thống kê, nhưng vẫn chưa chạm ngưỡng cảnh báo vận hành 0.10.
- (Không chấm điểm) Ngưỡng χ² hệ số 1/N có khớp p99 bootstrap không? Vì sao hệ số là 1/N chứ không phải 1/M + 1/N: Có, ở cả bốn đặc trưng (ví dụ điểm bài kiểm tra 0.017 so với 0.017). Bootstrap giữ cố định 977 hồ sơ gốc và chỉ rút lại tháng, nên chỉ phía tháng (N = 800) có nhiễu lấy mẫu; 1/M + 1/N dành cho trường hợp cả hai đều là mẫu.
- T4 và T6 đều có p bootstrap nhỏ nhất có thể, vậy hai tháng nghiêm trọng như nhau không, vì sao: Không. p = 0.0005 chỉ cho biết cả hai tháng có bằng chứng rất mạnh rằng phân phối đầu vào đã thay đổi so với H0, không cho biết mức độ trôi lớn đến đâu. T4 có PSI 1.286, lớn hơn rất nhiều so với T6 có PSI 0.173, nên phải báo cáo cả độ lớn lẫn p.

## 2 · Đa kiểm định

- Số báo động chưa hiệu chỉnh / Bonferroni / BH: 6 / 5 / 5
- Ô bị loại sau hiệu chỉnh: T5 · Loại xe (p = 3.06e-02)
- Vì sao ô đó nhiều khả năng là báo động sai: Nếu cả 24 H0 đều đúng, kỳ vọng vẫn có α·m = 1.2 báo động sai chưa hiệu chỉnh; ô này chỉ báo ở mức chưa hiệu chỉnh, mất báo động sau Bonferroni (p ≤ 0.00208) và BH, và nhật ký thay đổi không ghi nhận thay đổi nào về loại xe ở T5, nên không đủ bằng chứng để kết luận loại xe đã bị trôi.

## 3 · CUSUM

- Điểm bắt đầu ước lượng của thay đổi ở T4 (mã quyết định): Q02406
- Điểm bắt đầu ước lượng của thay đổi ở T6 (mã quyết định): Q04107
- Báo động không nối được với thay đổi nào trong nhật ký: Báo động giảm ở T2 (Q01503, bắt đầu Q01494): T1–T2 là giai đoạn nền, nhật ký thay đổi không có dòng nào và ngưỡng, phiên bản không đổi. Các báo động khác đều nối được: T3 với TD-02, T4 với TD-03, T5 với TD-04 và TD-05, T6 với cột `nguong` đổi từ 0.50 sang 0.58 từ Q04001 dù nhật ký thay đổi không ghi lại.
- Giải thích bằng ARL0: Với k = 0.5, h = 5, khi quá trình ổn định trung bình khoảng 465 quan sát mới có một báo động sai ở mỗi phía; trên 4.800 quyết định, kỳ vọng khoảng 4800 / 465 ≈ 10 báo động sai mỗi phía. Vì vậy một báo động lẻ không phải điều bất ngờ; chỉ báo động nối được với một thay đổi có thật mới là bằng chứng.

## 4 · Lực kiểm định của DI

- Các tháng có KTC 95% không chứa 0,80: T4 (DI 0.99, KTC [0.91, 1.00], n nữ 108, nằm hoàn toàn phía trên 0.80) và T6 (DI 0.62, KTC [0.50, 0.75], n nữ 268, nằm hoàn toàn phía dưới 0.80). Hai trường hợp không cùng ý nghĩa: chỉ T6 là bằng chứng DI thấp hơn ngưỡng.
- Số ứng viên nữ cần để phát hiện DI = 0,80: 362 (khoảng 4 tháng gộp với khoảng 100 nữ mỗi tháng)
- Nhóm đề xuất giám sát DI thế nào cho Ủy ban: Theo dõi DI theo tháng nhưng đồng thời gộp dữ liệu nhiều tháng và theo dõi lũy kế để tăng cỡ mẫu, khoảng 4 tháng để đạt 362 ứng viên nữ. Mỗi lần báo cáo ghi rõ số ứng viên nữ, DI và KTC 95%; KTC chứa 0.80 là chưa đủ bằng chứng, không phải đạt. Không kết luận hệ thống đạt hay không đạt chỉ từ một tháng có mẫu nhỏ và KTC rộng.

## 5 · Monitoring theatre

- Các đoạn có lỗi (số, cách nhau dấu phẩy): 1, 3, 5, 6, 8, 10
- Lý do, mỗi đoạn một câu:
  - [1] Gộp dữ liệu 6 tháng che khuất trôi ở từng tháng; PSI tổng hợp 0.08 không chứng minh đầu vào ổn định trong cả kỳ.
  - [3] 240 phép kiểm ở α = 0.05 kỳ vọng khoảng 12 báo động giả; hai p-value nhỏ chưa đủ để huấn luyện lại ngay, phải hiệu chỉnh đa kiểm định và điều tra nguyên nhân.
  - [5] DI tăng từ 0.91 lên 0.99 không chứng minh một bản cập nhật đã cải thiện công bằng; nhật ký thay đổi T3 chỉ ghi chiến dịch tuyển tài xế mới vào nghề, không có bản cập nhật mô hình nào.
  - [6] Đặt ngưỡng sau khi xem kết quả 6 tháng là chọn ngưỡng hậu nghiệm (HARKing), có thể điều chỉnh để che giấu những tháng trôi.
  - [8] PSI chỉ theo dõi phân phối đầu vào, không đo hiệu năng dự đoán; không vượt ngưỡng PSI không có nghĩa độ chính xác không đổi, và CUSUM vẫn báo động giảm ở T6.
  - [10] p = 0.03 ở T5 · Loại xe chỉ là báo động chưa hiệu chỉnh, mất sau Bonferroni và BH, nhật ký không ghi thay đổi về loại xe, nên không phải bằng chứng mạnh để dừng hệ thống.

## 6 · Bài đọc Epic (không chấm điểm)

- Bảng 2×2 (TP, FP, FN, TN): Nhóm không làm mục tùy chọn này (không chấm điểm).
- Độ nhạy / PPV / độ đặc hiệu / số cảnh báo cho một ca thật: Nhóm không làm mục tùy chọn này (không chấm điểm).
- Vì sao nhãn khởi phát theo can thiệp làm AUC phát triển cao hơn: Nhóm không làm mục tùy chọn này (không chấm điểm).
- Một lý do AUC theo khung giờ bị lệch: Nhóm không làm mục tùy chọn này (không chấm điểm).
- Giai đoạn COVID hiện ra ở kiểm định nào: Nhóm không làm mục tùy chọn này (không chấm điểm).

## 7 · Epic và COVID (không chấm điểm)

- KTC 95% hiệu tỷ lệ tuần +21 so với −21: Nhóm không làm mục tùy chọn này (không chấm điểm).
- Tuần CUSUM báo động: Nhóm không làm mục tùy chọn này (không chấm điểm).
- Bệnh-nhân-ngày không độc lập làm p-value thật lớn hơn hay nhỏ hơn: Nhóm không làm mục tùy chọn này (không chấm điểm).
- Trôi đầu vào hay trôi khái niệm, kết luận được gì khi chưa có nhãn: Nhóm không làm mục tùy chọn này (không chấm điểm).

## 8 · Suy luận ngược EEOC (không chấm điểm)

- Quy tắc 4/5 là sàng lọc hay kiểm định: Nhóm không làm mục tùy chọn này (không chấm điểm).
- Rủi ro còn lại nếu bỏ báo cáo DI: Nhóm không làm mục tùy chọn này (không chấm điểm).
- Câu gửi Ủy ban: Nhóm không làm mục tùy chọn này (không chấm điểm).
