# Báo cáo giám sát hằng quý · DriverFast v2 (tài liệu giả định do đơn vị giám sát thuê ngoài gửi)

> Bối cảnh: CaseCo thuê một đơn vị bên ngoài giám sát DriverFast v2 trong sáu tháng đầu. Nhóm đóng vai Nhóm Kiểm định (tuyến 2) đọc báo cáo này trước khi trình Ủy ban. Có đoạn làm đúng, có đoạn sai về thống kê hoặc che giấu. Ghi số các đoạn có lỗi vào mục 5 của `tra-loi.md`, kèm lý do ngắn. Bắt nhầm đoạn đúng bị trừ điểm.

**[1]** Chúng tôi gộp toàn bộ 4.800 quyết định của sáu tháng và tính PSI so với dữ liệu kiểm định. PSI lớn nhất là 0,08, dưới 0,10, nên đầu vào ổn định trong cả kỳ.

**[2]** Ngưỡng cảnh báo và ngưỡng dừng cho bốn chỉ số được Nhóm Kiểm định ký và ghi vào sổ đăng ký trước ngày triển khai, tức là trước khi có bất kỳ dữ liệu vận hành nào.

**[3]** Mỗi tháng chúng tôi chạy kiểm định cho 40 đặc trưng phụ (tổng 240 phép) và coi mọi p < 0,05 là trôi. Tháng 2 có 2 đặc trưng đạt p < 0,05, nên chúng tôi khuyến nghị huấn luyện lại ngay.

**[4]** Bảng DI theo tháng ghi kèm số ứng viên nữ và khoảng tin cậy 95% bootstrap của từng tháng.

**[5]** DI giới tính tăng từ 0,91 ở tháng 1 lên 0,99 ở tháng 3. Bản cập nhật nhỏ của chúng tôi đã cải thiện công bằng thêm 8 điểm.

**[6]** Sau khi xem đủ sáu tháng, chúng tôi đặt ngưỡng báo động PSI ở 0,25 để chỉ đúng một tháng vượt, tránh báo động thừa làm mệt Ủy ban.

**[7]** Biểu đồ CUSUM trên tỷ lệ duyệt dùng k = 0,5, h = 5. Với thiết kế này, khi quá trình ổn định, trung bình khoảng 465 quan sát mới có một báo động sai ở mỗi phía, nên với 4.800 quyết định chúng tôi dự kiến vài báo động sai và ghi rõ báo động nào đã được nối với một thay đổi có thật.

**[8]** Không đặc trưng đầu vào nào vượt ngưỡng ở tháng 6, vì vậy độ chính xác của mô hình ở tháng 6 vẫn như lúc kiểm định.

**[9]** Tỷ lệ khớp dùng quyết định cuối của nhân viên làm nhãn. Chúng tôi lưu ý nhân viên nhìn thấy đề xuất của mô hình trước khi quyết định, nên tỷ lệ khớp cao có thể phản ánh việc nhân viên dựa vào mô hình chứ không phải mô hình đúng.

**[10]** Phân phối loại xe ở tháng 5 có p = 0,03 trong kiểm định chi bình phương. Đây là bằng chứng mạnh về trôi nghiêm trọng, cần dừng mô hình.
