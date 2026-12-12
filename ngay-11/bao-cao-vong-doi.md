# Báo cáo vòng đời DriverFast 2.0 · Lab 11

> Điền sau từng bước của Lab. Số liệu chép từ `ket-qua/`. Mã viết hoa chép đúng. Chạy `python3 scripts/kiem_vong_doi.py`.

## 1. Sổ đăng ký mô hình

- Phiên bản đang vận hành và 8 ký tự đầu của mã băm mô hình: DriverFast 2.0, mã băm `2d8267ed`, trạng thái `VAN_HANH` trong `ket-qua/so-mo-hinh.json`; bốn đặc trưng và ngưỡng duyệt 0.50. Đây là trạng thái qua cổng trong bài mô phỏng; đề xuất xử lý sau giám sát được ghi ở mục 5.
- Lần chuyển giai đoạn bị cổng từ chối, và vì sao: Bước 2 của lịch sử: NHOM_PT thử chuyển thẳng PHAT_TRIEN sang VAN_HANH với EV-KD. Cổng từ chối vì nhảy qua KIEM_DINH, người phát triển tự duyệt, thiếu EV-GS và EV-CN, thiếu ghi chú căn cứ. Giữ nguyên lần bị từ chối trong sổ, không xóa hay đăng ký lại để che lịch sử.
- Ai duyệt đưa vào vận hành, dựa trên bằng chứng nào: Trong mô phỏng, CHU_HT chuyển sang KIEM_DINH ở bước 3 với EV-DS;EV-CB;EV-MC; UB_AI duyệt sang VAN_HANH ở bước 4 với EV-KD;EV-GS;EV-CN và ghi chú. Các mã đại diện cho bằng chứng của bài lab, không phải xác nhận nhóm đã có hồ sơ phê duyệt thực tế ngoài repo.

## 2. Sáu tháng giám sát

- Tháng đầu tiên chạm ngưỡng dừng, và chỉ số nào: T4: PSI lớn nhất 1.29 chạm ngưỡng dừng 0.25; lệch tỷ lệ đề xuất duyệt 0.32 chạm ngưỡng dừng 0.12. Mức nặng nhất T1–T6 lần lượt là BINH_THUONG, BINH_THUONG, CANH_BAO, DUNG, CANH_BAO, DUNG theo `ket-qua/canh-bao.md`. RR_AI yêu cầu tạm dừng T4 và chuyển hồ sơ sang nhân viên xét trong 1 giờ.
- Tháng 4: nguyên nhân tìm thấy trong nhật ký thay đổi (ghi mã TD-..): TD-03 đổi bộ đề bài kiểm tra sang đề B nhưng không báo chủ mô hình. PSI điểm bài kiểm tra là 1.29, tỷ lệ đề xuất duyệt tăng tới 0.87 trong khi tỷ lệ khớp giảm còn 0.57. Có thay đổi dữ liệu nguồn và dấu hiệu quan hệ điểm–kết quả bị đổi, nên xếp TROI_KHAI_NIEM; cần kiểm tra nhãn độc lập để xác nhận, không huấn luyện lại ngay trên điểm chưa được quy đổi. TD-04 ở T5 ghi biện pháp quy đổi đề B về thang đề A đã được RR_AI duyệt.
- Tháng 5: nhóm nào bị ảnh hưởng, con số nào cho thấy: Ứng viên nữ có tỷ lệ đề xuất duyệt 0.47 so với nam 0.56; DI 0.83 chạm ngưỡng cảnh báo 0.85. Có 283 ứng viên nữ, phần nữ có tối đa 2 năm kinh nghiệm là 0.77 so với nam 0.20; đối chiếu TD-05 về nguồn ứng viên mới chưa báo chủ mô hình. Đây là tín hiệu trôi công bằng cần điều tra, không tự chứng minh phân biệt đối xử hay lỗi riêng của thuộc tính giới. Tỷ lệ khớp 0.64 và lệch duyệt 0.02 không loại bỏ rủi ro theo nhóm.

## 3. Điều tra tháng 6

- So với tháng 5, đầu vào có trôi thêm không (PSI hai tháng): PSI lớn nhất T5 là 0.18 và T6 là 0.17; đầu vào vẫn khác mốc kiểm định nhưng không có dấu hiệu trôi tăng thêm theo PSI lớn nhất. Điều này không bảo đảm mọi quan hệ đầu vào–kết quả đều ổn định và không giải thích được riêng việc tỷ lệ duyệt giảm từ 0.53 xuống 0.41.
- Nguyên nhân tìm thấy bằng `tai_hien.py --thang T6`: Cả 800 quyết định dùng ngưỡng 0.58, khác ngưỡng 0.50 được duyệt trong sổ và TD-01; nhật ký thay đổi không có dòng nào cho phép đổi ngưỡng. Phiên bản và mã băm vẫn khớp, điểm tính lại vẫn tái hiện được; đây là THAY_DOI_KHONG_DUYET. Ví dụ Q04002 có điểm 0.5534: ngưỡng 0.58 cho TU_CHOI nhưng ngưỡng đã duyệt 0.50 cho DUYET, nhân viên quyết định cuối DUYET. Bằng chứng lưu tại `ket-qua/tai-hien-T6.txt` và `ket-qua/tai-hien-Q04002.txt`.
- Số hồ sơ bị đề xuất khác đi, và nhóm nào chịu nhiều hơn: 84 hồ sơ, gồm 36 nữ và 48 nam. Nam nhiều hơn về số tuyệt đối, nhưng nữ chịu tỷ lệ ảnh hưởng cao hơn trong nhóm: 36/268 = 13.43% so với 48/532 = 9.02% ở nam (`ket-qua/doi-chieu-T6.md`). Nhân viên vẫn duyệt 44 trong 84 hồ sơ; 40 hồ sơ còn lại cần được xem xét lại, chưa thể gọi tất cả là quyết định cuối sai. Không nhầm 800 quyết định dùng sai ngưỡng với 84 đề xuất bị đổi.
- Thay đổi này lẽ ra phải qua ai, và phải ghi ở đâu: CHU_HT lập đề nghị thay đổi; KD đánh giá tác động hiệu năng và công bằng, RR_AI thách thức. Với thay đổi ngưỡng quyết định tuyển dụng của hệ thống cấp 3 này, đề xuất đưa lại qua G3 và G4 để UB_AI duyệt trước khi triển khai. Ghi cấu hình/ngưỡng có hiệu lực và người duyệt trong sổ đăng ký, ghi thay đổi có phiên bản và thời điểm hiệu lực trong nhật ký thay đổi, ghi ngưỡng thực dùng ở từng nhật ký quyết định. CHU_HT khôi phục cấu hình đã duyệt dưới giám sát RR_AI và báo UB_AI, giữ nguyên bằng chứng sự cố.

## 4. Giám sát của con người

- Kiểu giám sát (TRONG_VONG hoặc TREN_VONG) và vì sao: TRONG_VONG vì tuyển dụng ảnh hưởng trực tiếp cơ hội việc làm; mỗi hồ sơ có nhân viên xem và quyết định cuối, kể cả đề xuất từ chối. Người xét thấy đầu vào tại thời điểm chấm, điểm, ngưỡng, lý do và giới hạn mô hình; được kiểm tra hồ sơ độc lập, ghi căn cứ khi đồng ý hoặc đảo, không chỉ đóng dấu theo máy.
- Ai được đảo một đề xuất của mô hình: VH, nhân viên tuyển dụng phụ trách hồ sơ, được đảo cả đề xuất duyệt lẫn từ chối và ghi lý do, danh tính người xét trong nhật ký quyết định. CHU_HT bố trí năng lực xét tay và cơ chế chuyển cấp khi có khiếu nại hoặc thiếu bằng chứng.
- Ai được dừng mô hình, trong bao lâu kể từ khi chạm ngưỡng dừng: Đề xuất SLA của nhóm: CHU_HT hoặc RR_AI yêu cầu dừng sử dụng đề xuất trong tối đa 1 giờ, chuyển sang xét tay; báo UB_AI trong 24 giờ. UB_AI quyết định điều kiện cho chạy lại hoặc ngừng dùng. IT và NHOM_PT thực hiện kỹ thuật theo lệnh, không sở hữu quyết định dừng. Cảnh báo chưa tới mức dừng phải có người điều tra trong 24 giờ.
- Tỷ lệ đảo đề xuất tháng 1 và tháng 4, và nó cho biết gì: T1 là 0.29 và T4 là 0.43 theo dòng “Tỷ lệ nhân viên đảo đề xuất” trong `ket-qua/theo-doi.md`. Mức tăng cho thấy mô hình bất đồng với nhân viên nhiều hơn và tăng tải xét tay; cần nối với TD-03, không coi đây là nhãn về lái xe an toàn. Tỷ lệ khớp cao cũng có thể chịu thiên lệch tự động hóa vì người xét thấy đề xuất; cần mẫu chấm lại độc lập và theo dõi nhãn lái xe khi đủ thời gian, chỉ có nhãn cho người được nhận thì phải lưu ý thiên lệch lựa chọn.
- Tiêu chí huấn luyện lại và tiêu chí ngừng dùng: Đề xuất huấn luyện lại khi suy giảm hoặc chênh lệch nhóm còn kéo dài ít nhất 2 kỳ giám sát sau khi đã sửa nguồn dữ liệu/cấu hình, nguyên nhân được xác nhận và có đủ nhãn mới chất lượng, độc lập để đánh giá. Challenger chạy song song không ra quyết định; phiên bản mới phải qua lại G2, G3 và G4, có tiêu chí hiệu năng/công bằng được duyệt trước đánh giá. UB_AI xem xét ngừng dùng nếu mục đích không còn, dữ liệu không còn được phép dùng hoặc không khắc phục được rủi ro trong 30 ngày theo kế hoạch nhóm đề xuất. Không dùng huấn luyện lại để chữa một ngưỡng bị đổi không qua duyệt.

## 5. Đề xuất cho Ủy ban

- Đề xuất (TIEP_TUC, TIEP_TUC_CO_DIEU_KIEN, TAM_DUNG hoặc KHOI_PHUC): TAM_DUNG
- Ba việc phải làm, mỗi việc có người chịu và hạn: Đây là kế hoạch đề xuất sau rà soát, chưa phải bằng chứng đã xử lý xong: (1) CHU_HT dừng sử dụng đề xuất trong 1 giờ, chuyển xét tay và yêu cầu khôi phục ngưỡng 0.50 đã duyệt; RR_AI giữ vết kiểm toán, báo UB_AI trong 24 giờ. (2) CHU_HT giao VH rà soát độc lập đủ 84 hồ sơ có đề xuất bị đổi, ưu tiên 40 hồ sơ có quyết định cuối từ chối, hoàn thành trong 5 ngày làm việc; ghi kết quả và xử lý liên hệ/khiếu nại theo quy trình được duyệt. (3) RR_AI chủ trì cùng CHU_DL, Phòng Đào tạo và KD kiểm soát thay đổi nguồn, phân tích công bằng và đối chiếu cấu hình trước triển khai; trong 7 ngày làm việc trình UB_AI bằng chứng sửa nguyên nhân, ngưỡng và SLA, kết quả xét độc lập cùng điều kiện cho chạy lại. Không tiếp tục chỉ vì đã trả ngưỡng về 0.50; cần đánh giá lại các cảnh báo công bằng còn tồn tại.

## 6. Đối chiếu ca thật

> Đọc `ngay-11/ca-that.md` và nguồn gốc trong đó. Số lấy từ văn bản gốc (lệnh SEC, báo cáo NYDFS, SR 11-7), không lấy từ báo chí.

- Knight Capital: loại sự cố theo mã của lab, và tháng DriverFast giống nhất: …
- Knight Capital: số email cảnh báo gửi trước giờ mở cửa, và vì sao không ai dừng hệ thống: …
- Apple Card: số hồ sơ NYDFS phân tích, và kết luận (VI_PHAM hoặc KHONG_VI_PHAM): …
- SR 11-7: ba thành phần của thẩm định mô hình: …
- SR 11-7: chỉ số nào trong `nguong.csv` đóng vai phân tích kết quả, và giới hạn của nó khi nhãn về muộn: …
