# Quản trị vòng đời mô hình · tóm tắt

> Diễn giải ngắn để dạy học, không chép nguyên văn, không phải tư vấn pháp lý. Cập nhật tháng 12/2026.

## 1. Cổng phê duyệt và bằng chứng

Mô hình đi qua năm cổng. Mỗi cổng có **một người chịu trách nhiệm** và **một bằng chứng gọi được tên**; không có bằng chứng thì cổng không mở.

| Cổng | Hỏi | Bằng chứng chính | Ai ký |
|---|---|---|---|
| G1 · Duyệt thiết kế | Bài toán này có nên giải bằng mô hình không, ai bị ảnh hưởng? | Đánh giá tác động (EV-AIIA) | Phòng Rủi ro AI |
| G2 · Duyệt dữ liệu | Dữ liệu này có được phép dùng, có đủ tốt không? | Datasheet (EV-DS), DPIA nếu có dữ liệu cá nhân | Chủ dữ liệu, DPO |
| G3 · Kiểm định độc lập | Mô hình có làm đúng điều nó nói không? | Báo cáo kiểm định độc lập (EV-KD) | Nhóm Kiểm định |
| G4 · Duyệt triển khai | Ta đã sẵn sàng sống với mô hình này chưa? | Kế hoạch giám sát có ngưỡng và hành động (EV-GS), thiết kế giám sát của con người (EV-CN) | Ủy ban Quản trị AI (cấp 3) |
| G5 · Rà soát sau triển khai | Những gì đã kiểm định còn đúng không? | Báo cáo rà soát (EV-RS) | Phòng Rủi ro AI, Ủy ban |

**Phân tách nhiệm vụ:** người xây không kiểm định, người kiểm định không phê duyệt, người phê duyệt không tự vận hành. Kiểm định mô tả thế giới **lúc huấn luyện**; sau đó bằng chứng hết hạn dần, nên G5 lặp lại theo lịch (cấp 3: ít nhất 12 tháng một lần, theo quy tắc phân cấp Ngày 9) và mỗi khi ngưỡng giám sát bật.

## 2. Phiên bản và vết kiểm toán

Để tái hiện một quyết định cũ cần năm thứ **đúng lúc đó**: phiên bản mô hình (trọng số), giá trị đầu vào của hồ sơ, phiên bản code tính đặc trưng, ngưỡng có hiệu lực, và ai đã xem, ai quyết định cuối. Mô hình đang chạy hôm nay và hồ sơ hiện tại của khách **không** thay được: cả hai có thể đã đổi.

- **Sổ đăng ký mô hình** (model registry): mỗi phiên bản một dòng, có mã băm của dữ liệu, code, cấu hình, trọng số; giai đoạn (phát triển, kiểm định, vận hành, ngừng); ai duyệt mỗi lần chuyển, kể cả lần bị từ chối. Phiên bản đã đăng ký thì không ghi đè.
- **Nhật ký quyết định:** mỗi quyết định ghi phiên bản, đầu vào, điểm, ngưỡng, đề xuất, quyết định cuối của người.
- **Nhật ký thay đổi:** mọi thay đổi của mô hình, ngưỡng **và của dữ liệu nguồn** (mẫu đơn, bộ đề, cách tính một trường) có người đề xuất, người duyệt. Thay đổi ở nguồn mà không báo cho chủ mô hình là vi phạm hợp đồng dữ liệu (Ngày 3).

Ví dụ thật: ngày 1/8/2012, Knight Capital triển khai code mới lên bảy trong tám máy chủ; máy thứ tám chạy code cũ và gửi lệnh sai trong 45 phút. Theo SEC, công ty lỗ hơn 460 triệu USD và sau đó bị phạt 12 triệu USD vì thiếu kiểm soát. Không ai soát lại việc triển khai, và không có quy trình dừng.

## 3. Giám sát và trôi

| Loại | Điều gì đổi | Thấy ở đâu | Ví dụ ở DriverFast |
|---|---|---|---|
| Trôi dữ liệu | Phân phối đầu vào P(x) | PSI của từng đặc trưng | Chiến dịch tuyển tài xế mới: nhiều hồ sơ ít kinh nghiệm |
| Trôi khái niệm | Quan hệ giữa đầu vào và kết quả P(y∣x) | Hiệu năng giảm dù đầu vào có thể không đổi | Bộ đề mới dễ hơn: cùng 80 điểm nhưng năng lực thấp hơn |
| Suy giảm hiệu năng | Tỷ lệ đúng, tỷ lệ khớp với người | So đề xuất với kết quả thật hay quyết định cuối | Nhân viên đảo đề xuất nhiều hơn |
| Trôi công bằng | Chênh lệch giữa các nhóm | DI, chênh TPR theo tháng, có n | Nhóm ứng viên nữ mới ít kinh nghiệm hơn hẳn |
| Thay đổi không kiểm soát | Mô hình, ngưỡng, pipeline | Vết kiểm toán, không phải biểu đồ trôi | Ngưỡng bị đổi mà không qua cổng |

**PSI** (chỉ số ổn định dân số) = tổng trên các khoảng của (tỷ lệ mới − tỷ lệ gốc) × ln(tỷ lệ mới / tỷ lệ gốc). Cách đọc quen dùng trong chấm điểm tín dụng: dưới 0,10 ổn định; 0,10–0,25 nên xem; trên 0,25 thay đổi lớn. Đây là kinh nghiệm, không phải luật.

**Ngưỡng cần ba thứ:** con số, **người có quyền hành động**, và **hành động đã thống nhất trước**. Thiếu một trong ba, cảnh báo sẽ bị bỏ qua. Hai mức: *cảnh báo* (điều tra trong thời hạn) và *dừng* (tạm dừng hoặc khôi phục ngay, báo Ủy ban).

**Nhãn đến chậm.** Kết quả thật (tài xế có lái an toàn không) có sau nhiều tháng và chỉ có cho người được nhận. Trong lúc chờ, theo dõi chỉ số có ngay: PSI, tỷ lệ duyệt, tỷ lệ người đảo đề xuất, DI.

**Quán quân và kẻ thách đấu** (champion, challenger): mô hình mới chạy song song trên cùng dữ liệu, không ra quyết định, cho tới khi qua lại cổng G3 và G4.

Ví dụ thật: Zillow Offers dùng mô hình định giá để mua nhà. Năm 2021 thị trường đổi nhanh hơn mô hình; quý 3/2021 công ty ghi giảm giá trị hàng tồn kho khoảng 304 triệu USD, ngày 2/11/2021 công bố đóng mảng này và cắt khoảng 25% nhân sự.

## 4. Giám sát của con người

| | Người trong vòng (human-in-the-loop) | Người trên vòng (human-on-the-loop) |
|---|---|---|
| Nghĩa | Mỗi quyết định có người xem và quyết định cuối | Mô hình tự quyết; người theo dõi và can thiệp được |
| Hợp khi | Quyết định ảnh hưởng lớn tới một người: tuyển dụng, tín dụng, khóa tài khoản | Khối lượng lớn, tác động nhỏ, đảo ngược được |
| Rủi ro | **Thiên lệch tự động hóa**: người duyệt theo máy vì máy thường đúng, vì quá tải | Phát hiện chậm; không ai có quyền dừng |

Thiết kế giám sát của con người trả lời bốn câu: ai xem, họ thấy gì (đề xuất kèm lý do và giới hạn của mô hình), ai được **đảo** một quyết định, ai được **dừng** cả mô hình và trong bao lâu. **Tỷ lệ đảo** là một chỉ số: gần 0 có thể là đóng dấu cho máy; tăng nhanh là mô hình đang lệch khỏi thực tế.

**Tiêu chí huấn luyện lại và ngừng dùng** viết trước: huấn luyện lại khi trôi kéo dài mà nguyên nhân đã rõ và có nhãn mới; ngừng dùng khi mục đích không còn, dữ liệu không còn được phép dùng, hoặc không sửa được trong ngưỡng. Phiên bản mới đi lại từ G2.

## 5. Luật và chuẩn nói gì

- **EU AI Act** (Quy định (EU) 2024/1689), hệ thống rủi ro cao: quản lý rủi ro suốt vòng đời (Điều 9); tự động ghi nhật ký sự kiện (Điều 12); thiết kế để người giám sát được, hiểu giới hạn, cảnh giác với thiên lệch tự động hóa, đảo được và dừng được (Điều 14); độ chính xác và độ bền vững suốt vòng đời (Điều 15); bên triển khai giao việc giám sát cho người đủ năng lực và giữ nhật ký ít nhất sáu tháng (Điều 26); nhà cung cấp giám sát sau khi đưa ra thị trường (Điều 72). Nghĩa vụ với hệ thống Phụ lục III áp dụng từ 2/12/2027 sau Digital Omnibus.
- **Luật Trí tuệ nhân tạo 134/2025/QH15:** con người kiểm soát và chịu trách nhiệm về quyết định là nguyên tắc; hệ thống rủi ro cao phải có hồ sơ kỹ thuật và giám sát của con người.
- **Quản lý rủi ro mô hình trong ngân hàng:** hướng dẫn SR 11-7 của Fed (2011, được thay bằng SR 26-2 năm 2026) yêu cầu giám sát liên tục, phân tích kết quả và kiểm định lại định kỳ.
- **NIST AI RMF 1.0:** chức năng Measure và Manage; **ISO/IEC 42001:** kiểm soát vận hành, giám sát, cải tiến.

## Nguồn

Zillow Group, Form 10-Q quý 3/2021 và thông cáo 2/11/2021. SEC, lệnh xử phạt Knight Capital Americas LLC (16/10/2013). Gama và cộng sự, A Survey on Concept Drift Adaptation (2014). Sculley và cộng sự, Hidden Technical Debt in Machine Learning Systems (2015). Parasuraman và Riley, Humans and Automation: Use, Misuse, Disuse, Abuse (1997). Quy định (EU) 2024/1689, sửa bởi 2026/1744. Luật 134/2025/QH15. Federal Reserve SR 11-7. NIST AI RMF 1.0. ISO/IEC 42001:2023.
