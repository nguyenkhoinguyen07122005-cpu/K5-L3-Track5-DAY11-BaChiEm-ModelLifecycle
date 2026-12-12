# Charter quản trị dữ liệu CaseCo · v0 · Nhóm …

> Charter này lớn dần qua 13 ngày. Chép các mục đã điền ở Ngày 2–10 từ fork Ngày 10. Ngày 11 điền mục "Vòng đời mô hình". Các mục khác để nguyên dòng "Điền ở Ngày …".

## Phạm vi và mục tiêu

Điền ở Ngày 12.

## Vai trò

Điền ở Ngày 5: chép bảng RACI nhóm làm ở Ngày 2 vào đây (bắt buộc cho Checkpoint 1). Ngày 12 rà lại.

## Glossary & catalog

- Ai sở hữu chương trình catalog (chức danh): …
- Baseline độ phủ "đủ cả ba" (owner, mô tả đã duyệt, dữ liệu cá nhân) trên các dòng catalog, ngày đo (lấy từ `python3 -m labkit`): …
- Mục tiêu sau 90 ngày (số, hạn và một chỉ số chất lượng đi kèm): …
- Quy tắc mô tả do AI viết: …
- Luồng duyệt thuật ngữ (ai đề xuất, ai duyệt, trạng thái nào): …
- Nhịp rà lại catalog và glossary: …
- Chỉ số này có thể bị "làm đẹp" thế nào, và nhóm chặn bằng cách nào: …

## Lineage và chất lượng dữ liệu

Điền ở Ngày 4 (chép từ fork Ngày 4).

> Thay dòng "Điền ở Ngày 4." bằng các ý dưới đây, mỗi ý một gạch đầu dòng, không để lại "…":
>
> - Owner chương trình chất lượng dữ liệu (chức danh): <một chức danh, không phải đơn vị hay Data Engineering>
> - CDE trọng yếu và số quy tắc của mỗi CDE: <từ capstone/chat-luong/quy-tac-cde.md>
> - Mức sự cố 1/2/3 và SLA khoanh vùng: <từ capstone/chat-luong/sla.csv>
> - Quy tắc nào chặn pipeline, quy tắc nào chỉ cảnh báo, và vì sao: <...>
> - Lineage cột và thay đổi nguồn nguy hiểm nhất: <link capstone/chat-luong/lineage-cot.md>
> - Hợp đồng với bên cung cấp: số ngày báo trước khi đổi kiểu hoặc đơn vị: <...>
> - Chi phí một lỗi theo quy tắc 1-10-100 (phòng ngừa, sửa, để lọt): <một ví dụ của CaseCo>
> - Kết quả do trợ lý AI nháp được duyệt thế nào (skill caseco-dq-rule, caseco-dq-incident): <...>
> - Nhịp rà quy tắc và ngưỡng: <...>

## Phân loại, truy cập và vòng đời

Điền ở Ngày 5.

> Thay dòng "Điền ở Ngày 5." bằng các ý dưới đây, mỗi ý một gạch đầu dòng, không để lại "…":
>
> - Bốn lớp dữ liệu của CaseCo và quy tắc xử lý tối thiểu của mỗi lớp (lưu, truyền, chia sẻ, dán vào công cụ AI): <...>
> - Cách lớp nội bộ khớp với phân loại pháp lý (dữ liệu cá nhân cơ bản, nhạy cảm; dữ liệu quan trọng, cốt lõi): <...>
> - Ai duyệt phân loại một trường mới, và trong bao lâu: <...>
> - Mô hình truy cập (RBAC, ABAC hay kết hợp) và một ví dụ điều kiện ABAC: <link ngay-05/ma-tran-truy-cap.csv>
> - Ai duyệt cấp quyền vào dữ liệu Hạn chế, và nhịp rà quyền: <...>
> - Kỹ thuật bảo vệ cho từng lớp khi lưu, khi hiển thị, khi đưa sang phân tích: <...>
> - Khóa token và khóa mã hóa do ai giữ, ở đâu: <...>
> - Lịch lưu giữ, người ký lệnh xóa, cách lưu bằng chứng xóa, và ai được đặt hoặc gỡ lệnh giữ pháp lý: <link ngay-05/lich-luu-giu.csv>
> - Một câu hỏi về căn cứ pháp lý đã gửi Pháp chế và đang chờ trả lời: <...>

## Bảo vệ dữ liệu cá nhân

Điền ở Ngày 6.

> Thay dòng "Điền ở Ngày 6." bằng các ý dưới đây, mỗi ý một gạch đầu dòng, không để lại "…":
>
> - Cơ sở pháp lý cho ba hoạt động xử lý chính của CaseCo, theo Luật 91/2025 (Điều 9 hoặc Điều 19): <...>
> - Cách xin, lưu bằng chứng và cho rút lại sự đồng ý (theo từng mục đích, không mặc định): <...>
> - Quy trình yêu cầu của chủ thể: kênh nhận, cách xác minh, owner chịu hạn, thời hạn theo Nghị định 356 Điều 5: <link ngay-06/ban-do-muc-dich.csv>
> - Danh sách các chặng chuyển dữ liệu ra nước ngoài và tình trạng hồ sơ đánh giá: <...>
> - DPIA đã làm, kết luận, rủi ro còn lại và người ký: <link ngay-06/dpia.md>
> - Kỹ thuật tăng cường quyền riêng tư cho dữ liệu chia sẻ, công bố (k, l, ngưỡng gộp tối thiểu): <link ngay-06/khai-quat.json>
> - Nhân sự bảo vệ dữ liệu cá nhân và người nhận báo cáo vi phạm: <...>

## Quản trị AI

- **Danh mục và ưu tiên:** [danh mục](../khung-ai/danh-muc-ai.csv) có 10 hệ thống AI (4 là shadow AI) và 4 quy tắc viết tay; 4 hệ thống AI có tác động cao là A05, A08, A10, A11. Ưu tiên quản trị DriverFast (A10) vì ảnh hưởng cơ hội việc làm của ứng viên và có 4 trong 11 rủi ro của [sổ rủi ro](https://github.com/nguyenkhoinguyen07122005-cpu/K5-L3-Track5-Day07-BaChiEm-AIGovernance/blob/main/ngay-07/risk-register.csv), đều từ 15 điểm trở lên. Riêng trợ lý lập trình shadow (A11) có điểm rủi ro cao nhất (20) nên dừng dùng ngay và đổi mọi chuỗi kết nối đã lộ trong 24 giờ.
- **Kiểm soát dữ liệu Ngày 3–6 được dùng lại** ([vòng đời AI](https://github.com/nguyenkhoinguyen07122005-cpu/K5-L3-Track5-Day07-BaChiEm-AIGovernance/blob/main/ngay-07/vong-doi.csv)): định hình có K6 (cơ sở pháp lý, đồng ý) và K7 (DPIA); dữ liệu có K1 (catalog, lineage), K2 (chất lượng), K3 (phân loại trường), K4 (truy cập), K6 và K8 (yêu cầu của chủ thể); xây dựng có K1 và K3; giám sát có K8; thu hồi có K5 (lưu giữ, tiêu hủy). Không kiểm soát cũ nào phủ giai đoạn kiểm định và triển khai.
- **Kiểm soát mới riêng cho AI:** M1 kiểm định độ chính xác và công bằng theo quy tắc bốn phần năm, ở giai đoạn kiểm định và giám sát; M2 bảo đảm con người có quyền xem xét, đảo đề xuất của AI và ứng viên được thông báo, khiếu nại, ở giai đoạn triển khai và giám sát.
- **Bắt buộc có datasheet:** không tập dữ liệu nào được dùng để huấn luyện khi chưa có datasheet đủ 7 mục, được Trưởng phòng Tuyển dụng tài xế (với DriverFast; hệ thống khác là owner trong danh mục) và Trưởng phòng Pháp chế duyệt. [Datasheet của DriverFast](https://github.com/nguyenkhoinguyen07122005-cpu/K5-L3-Track5-Day07-BaChiEm-AIGovernance/blob/main/ngay-07/datasheet.md) hiện kết luận `CHUA_DUNG_DUOC`; chỉ xem xét lại khi đạt Y5 và Y6.
- **Thuộc tính giữ riêng để kiểm định:** `gioi_tinh`, `tuoi`, `hon_nhan` và `khu_vuc` ở `KIEM_DINH`, không vào mô hình ([quyết định thuộc tính](https://github.com/nguyenkhoinguyen07122005-cpu/K5-L3-Track5-Day07-BaChiEm-AIGovernance/blob/main/ngay-07/quyet-dinh-thuoc-tinh.csv)). Mô hình chỉ nhận `loai_xe`, `so_vi_pham`, `diem_bai_test`.
- **Bốn yêu cầu kiểm được theo nguyên tắc AI của OECD** ([chi tiết](https://github.com/nguyenkhoinguyen07122005-cpu/K5-L3-Track5-Day07-BaChiEm-AIGovernance/blob/main/ngay-07/yeu-cau-kiem-duoc.csv)):

| Mã | Chỉ số | Ngưỡng | Owner | Nhịp kiểm |
|---|---|---|---|---|
| Y1 | Tỷ số tỷ lệ được đề xuất duyệt của từng nhóm so với nhóm cao nhất | ≥ 0,8 ở mọi nhóm giới tính, tuổi, khu vực | Trưởng phòng Tuyển dụng | Mỗi phiên bản |
| Y2 | Tỷ lệ ứng viên bị từ chối nhận đủ lý do, thông tin có AI tham gia và cách khiếu nại | 100% trong 3 ngày làm việc | Trưởng phòng Tuyển dụng | Hằng tháng |
| Y3 | Mức giảm của tỷ lệ khớp với kết quả chấm lại độc lập so với lúc kiểm định | ≤ 5 điểm phần trăm | Giám đốc Vận hành | Hằng tháng |
| Y4 | Tỷ lệ đề xuất từ chối có người xem xét; tỷ lệ khiếu nại được trả lời đúng hạn | 100%; trong 5 ngày làm việc | Trưởng phòng Tuyển dụng | Hằng tháng |

## Tuân thủ pháp luật về AI

- **Thị trường và luật áp dụng:** Ở Việt Nam, CaseCo theo Luật Trí tuệ nhân tạo 134/2025/QH15, Nghị định 142/2026/NĐ-CP và danh mục rủi ro cao tại Quyết định 33/2026/QĐ-TTg. Ở EU, CaseCo chuẩn bị mở tại Ba Lan và cung cấp DriverFast cho một hãng taxi ở Berlin, nên EU AI Act (Quy định (EU) 2024/1689, sửa bởi Quy định (EU) 2026/1744) áp dụng theo Điều 2 dù CaseCo đặt trụ sở ngoài EU.
- **Hệ thống rủi ro cao** ([bảng xếp loại](../khung-ai/xep-loai-rui-ro.csv)): trong 10 hệ thống AI, EU AI Act xếp 3 hệ thống rủi ro cao, luật Việt Nam xếp 0. Ba hệ thống hai luật xếp khác nhau là Phát hiện cuốc xe gian lận (A05), SafeScore (A08) và DriverFast (A10): EU `CAO` theo Phụ lục III điểm 4, Việt Nam `THAP` vì tuyển dụng và quản lý người lao động không có trong danh mục QĐ 33/2026. A05 và A08 dựa trên giả định tài xế có quan hệ liên quan đến công việc, chờ Pháp chế xác nhận. Bốn công cụ A11–A14 ngoài phạm vi EU chỉ khi công cụ và đầu ra không dùng ở EU. PayLater (U08) và Robotaxi (U09) trong [ma trận Lab 8](https://github.com/nguyenkhoinguyen07122005-cpu/K5-L3-Track5-DAY08-BaChiEm-AIRegulation/blob/main/ngay-08/ma-tran.csv) là `CAO` theo luật Việt Nam nhưng chưa có trong danh mục này; phải bổ sung và xếp loại trước khi đưa vào sử dụng.
- **Người phân loại và người ký:** Với hệ thống CaseCo là nhà cung cấp, owner nghiệp vụ ghi trong bảng xếp loại tự phân loại trước khi đưa vào sử dụng (Luật 134 Điều 10), Trưởng phòng Pháp chế kiểm căn cứ, Giám đốc phụ trách tuân thủ AI ký hồ sơ phân loại. Với công cụ mua hoặc dùng của bên khác (A11–A14), owner yêu cầu nhà cung cấp đưa kết quả phân loại và phối hợp phân loại lại khi CaseCo đổi mục đích sử dụng làm phát sinh rủi ro mới hoặc cao hơn. Đây là đề xuất của nhóm, rà lại ở Ngày 9.
- **Ba nghĩa vụ ưu tiên và hạn:**
  1. Minh bạch cho chatbot A06 (`EU-T50-1`, `EU-T50-2`, `VN-MB`): xong trong 12/2026 và trước khi phục vụ khách ở Ba Lan. Các nghĩa vụ này đã áp dụng, không được chờ mốc 2/12/2027. Owner: Trưởng phòng Chăm sóc khách hàng.
  2. Quản trị dữ liệu cho DriverFast A10 (`EU-DG`): xong trong 11/2027, trước mốc 2/12/2027 của Phụ lục III. Làm trước vì kiểm định Ngày 7 cho tỷ số tỷ lệ duyệt 0,66 theo vùng và 0,77 ở nhóm 50+, dưới ngưỡng 0,8. Owner: Trưởng phòng Tuyển dụng tài xế.
  3. Giao người có năng lực và thẩm quyền giám sát A05, A08, A10 (`EU-D-HO`): xong trong 11/2027, trước mốc 2/12/2027. Owner: Trưởng phòng Vận hành tài xế cho A05 và A08, Trưởng phòng Tuyển dụng tài xế cho A10 (chủ A05 chuyển khỏi khối Rủi ro ở Ngày 9 để tuyến 2 không tự giám sát hệ thống của mình).
- **Khung quản lý:** Dùng NIST AI RMF để tổ chức việc hằng ngày vì bốn chức năng khớp với việc nhóm đã có: Govern (Charter, người ký), Map (danh mục AI), Measure (kiểm định công bằng), Manage (quyết định dừng, xử lý khiếu nại). Dùng ISO/IEC 42001 để xây hệ thống quản lý AI có vai trò, hồ sơ và cải tiến định kỳ, có thể được chứng nhận khi đối tác EU cần bằng chứng. Cả hai là khung tự nguyện, không thay thế đánh giá sự phù hợp hay nghĩa vụ của hai luật.

## Bộ máy quản trị AI

- **Ủy ban Quản trị AI:** Giám đốc Rủi ro (CRO) chủ trì. Thành viên biểu quyết: Giám đốc Pháp chế, DPO, Giám đốc Công nghệ, Giám đốc Vận hành và các giám đốc nghiệp vụ có hệ thống cấp 3 (Trưởng phòng Tuyển dụng tài xế, Trưởng phòng Vận hành tài xế, không biểu quyết hệ thống của chính mình). Trưởng phòng Rủi ro AI làm thư ký và giữ sổ; Trưởng nhóm Kiểm định mô hình trình báo cáo nhưng không biểu quyết; Kiểm toán nội bộ dự với tư cách quan sát. Họp hằng tháng, họp bất thường khi có hồ sơ cấp 3 gấp; báo cáo HĐQT hằng quý về hệ thống cấp 3. Nối với Hội đồng quản trị dữ liệu (Ngày 2): dùng chung danh mục và owner, họp liền sau Hội đồng dữ liệu cùng ngày, DPO và owner nghiệp vụ ngồi ở cả hai; phần dữ liệu (datasheet, DPIA, chất lượng) Hội đồng dữ liệu đã duyệt thì Ủy ban dùng lại, không xét lần hai.
- **Ba tuyến cho AI** ([ngay-09/ba-tuyen.csv](../../ngay-09/ba-tuyen.csv)): tuyến 1 là chủ hệ thống nghiệp vụ (ví dụ Giám đốc Vận hành tài xế với SafeScore, báo cáo COO) và Nhóm Khoa học dữ liệu (báo cáo CTO, xây mô hình nhưng không sở hữu quyết định); tuyến 2 là Phòng Rủi ro AI và Nhóm Kiểm định mô hình (cả hai báo cáo CRO) cùng DPO (báo cáo GC); tuyến 3 là Kiểm toán nội bộ, báo cáo Ủy ban Kiểm toán thuộc HĐQT. Người kiểm định báo cáo cho CRO, không báo cáo cho CTO là người quản lý nhóm xây mô hình.
- **Chính sách AI** ([bản phác thảo](../khung-ai/chinh-sach-ai.md)): 9 mục, chủ sở hữu là CRO, Ủy ban Quản trị AI phê duyệt, rà soát lần tới 2027-12. Ba sử dụng bị cấm quan trọng nhất: (1) không dùng tên đệm, quê quán, khu vực hay biến thay thế cho giới tính, tuổi, vùng miền trong DriverFast; (2) không dùng MoodCam hay AI suy luận cảm xúc để chấm điểm, kỷ luật tài xế; (3) không để AI tự khóa tài khoản, giữ tiền cuốc hay từ chối hồ sơ khi chưa có người có thẩm quyền xem xét. Mục thứ tư cấm đưa dữ liệu cá nhân, dữ liệu nội bộ vào ChatMau, trình dịch và công cụ AI bên ngoài chưa được phê duyệt.
- **Sổ đăng ký AI** ([so-dang-ky-ai.csv](../khung-ai/so-dang-ky-ai.csv)): 10 hệ thống theo danh mục Ngày 8 của nhóm, gồm CAP_1 1 (ETA), CAP_2 6 (Gợi ý điểm đến, Chatbot và bốn công cụ shadow AI A11–A14 đang `TAM_DUNG`), CAP_3 3 (Phát hiện gian lận, SafeScore, DriverFast v1). Trưởng phòng Rủi ro AI giữ sổ, cập nhật trong 5 ngày làm việc sau mỗi quyết định và đối chiếu với danh mục AI mỗi quý. Ba hệ thống cấp 3 đang chạy chưa kiểm định độc lập: DriverFast có báo cáo kiểm định chậm nhất 2027-03 (trước khi Ủy ban xét lại v2), Phát hiện gian lận và SafeScore chậm nhất 2027-06; quá hạn thì Ủy ban xét tạm dừng.
- **Quy trình tiếp nhận** (ví dụ Lab 9: [ngay-09/tiep-nhan.csv](../../ngay-09/tiep-nhan.csv)): Phòng Rủi ro AI sàng lọc sử dụng bị cấm trước (R0, từ chối ngay, chỉ cần EV-HS), rồi phân cấp. CAP_3: Ủy ban Quản trị AI duyệt sau khi Nhóm Kiểm định ký báo cáo, thêm DPO nếu có dữ liệu cá nhân; bằng chứng EV-HS, EV-AIIA, EV-DS, EV-KD, EV-MC, EV-GS, EV-CN, EV-PC, thêm EV-DPIA, EV-NCC, EV-CB khi áp dụng. CAP_2: Trưởng phòng Rủi ro AI duyệt, thêm DPO nếu có dữ liệu cá nhân; bằng chứng EV-HS, EV-TDG, thêm EV-DPIA, EV-MB, EV-NCC theo R2a, R2b, R2c. CAP_1: chủ hệ thống tự duyệt với EV-HS, EV-TDG. Chủ hệ thống không tự duyệt cấp 2, cấp 3; Nhóm Kiểm định không phê duyệt.
- **Đánh giá tác động trước Checkpoint 2** ([danh-gia-tac-dong.md](../khung-ai/danh-gia-tac-dong.md)): DriverFast (A10), vì là hệ thống cấp 3 ảnh hưởng cơ hội việc làm của nhiều ứng viên nhất, chưa kiểm định độc lập, và Ủy ban đã trả lại v2 vì thiếu EV-AIIA ([hoi-dong.md](../../ngay-09/hoi-dong.md)). Dùng lại từ DPIA Ngày 6: luồng dữ liệu hồ sơ ứng tuyển, cơ sở pháp lý (sự đồng ý của 977 hồ sơ), biện pháp bảo vệ dữ liệu. Phần làm mới: mô hình quyết định gì, sai với ai (ứng viên nữ, 50+, theo vùng), từ chối tự động dưới 0,2 và mở rộng sang Ba Lan.

## Công bằng và minh bạch của mô hình

- **Chỉ số chính và ngưỡng:** với mọi hệ thống ra quyết định về người (tuyển dụng, thưởng, khóa tài khoản), chỉ số chính là DI (tỷ số tỷ lệ kết quả tốt của từng nhóm so với nhóm cao nhất), ngưỡng ≥ 0,80 ở mọi nhóm giới tính, tuổi, khu vực, đúng Y1 và chính sách AI mục Công bằng. Chọn DI vì nó không phụ thuộc nhãn: nhãn của DriverFast là quyết định tuyển dụng cũ có thể thiên lệch, tối ưu EO hay PP theo nhãn đó dễ lặp lại bất công cũ. Chỉ số và ngưỡng được chốt trước khi chạy giảm thiểu, không đổi theo kết quả. DI không đủ một mình: báo cáo phải kèm DP, EO, EODDS, PP và cỡ nhóm, và chỉ số nào xấu đi sau giảm thiểu phải trình Ủy ban (DriverFast v2 đạt DI 0,99 / 0,84 / 0,96 nhưng EO tuổi tăng 0,03 → 0,16, PP khu vực 0,01 → 0,23; xem [kiem-dinh.md](https://github.com/nguyenkhoinguyen07122005-cpu/K5-L3-Track5-DAY10-BaChiEm-FairnessAudit/blob/main/ngay-10/kiem-dinh.md) mục 3).
- **Thuộc tính được đo và nơi giữ dữ liệu:** đo theo giới tính, nhóm tuổi (dưới 50, từ 50) và khu vực; bổ sung giao thoa giới tính × khu vực từ phiên bản tới. Theo [quyết định thuộc tính Ngày 7](https://github.com/nguyenkhoinguyen07122005-cpu/K5-L3-Track5-Day07-BaChiEm-AIGovernance/blob/main/ngay-07/quyet-dinh-thuoc-tinh.csv), `gioi_tinh`, `tuoi`, `hon_nhan`, `khu_vuc` để ở `KIEM_DINH`: giữ trong bảng hồ sơ gốc, tách khỏi bảng đặc trưng đưa vào mô hình, không cho Nhóm Khoa học dữ liệu dùng làm đầu vào. Chỉ Nhóm Kiểm định mô hình và DPO được xem ở mức từng hồ sơ, theo quyền DPO phê duyệt; Ủy ban và chủ hệ thống chỉ nhận số liệu gộp theo nhóm. Datasheet DriverFast vẫn `CHUA_DUNG_DUOC` cho tới khi đạt Y5, Y6.
- **Ai chạy kiểm định, bao lâu, gửi ai:** Nhóm Kiểm định mô hình (báo cáo CRO, không báo cáo CTO là người quản lý nhóm xây mô hình) chạy và ký báo cáo kiểm định trước mỗi phiên bản, khi đổi dữ liệu, đặc trưng, ngưỡng, mục đích hay thị trường, và đo lại DI trên quyết định thật hằng tháng khi hệ thống đang chạy. Báo cáo gửi Trưởng phòng Tuyển dụng tài xế (chủ hệ thống) và Phòng Rủi ro AI, rồi trình Ủy ban Quản trị AI trước khi phát hành. Báo cáo mẫu của Ngày 10: [kiem-dinh.md](https://github.com/nguyenkhoinguyen07122005-cpu/K5-L3-Track5-DAY10-BaChiEm-FairnessAudit/blob/main/ngay-10/kiem-dinh.md), số liệu gốc ở [ket-qua/v2-cong-bang.md](https://github.com/nguyenkhoinguyen07122005-cpu/K5-L3-Track5-DAY10-BaChiEm-FairnessAudit/blob/main/ket-qua/v2-cong-bang.md).
- **Thư từ chối và kênh khiếu nại:** Bộ phận Tuyển dụng tài xế viết thư từ chối bằng lời thường: hai lý do chính, điều gì sẽ đổi kết quả, có AI tham gia gợi ý, và cách khiếu nại; gửi trong 3 ngày làm việc (Y2). Lý do nào không viết được cho ứng viên (như khu vực sống trong [thư H01232](https://github.com/nguyenkhoinguyen07122005-cpu/K5-L3-Track5-DAY10-BaChiEm-FairnessAudit/blob/main/ngay-10/thu-tu-choi.md)) phải báo Ủy ban, không giấu. Khiếu nại do một nhân viên tuyển dụng khác với người đã quyết định xem lại hồ sơ, Trưởng phòng Tuyển dụng tài xế chịu trách nhiệm trả lời trong 5 ngày làm việc (Y4); Phòng Rủi ro AI xem số khiếu nại theo nhóm hằng tháng.
- **Model card:** Trưởng phòng Tuyển dụng tài xế sở hữu [model card DriverFast](https://github.com/nguyenkhoinguyen07122005-cpu/K5-L3-Track5-DAY10-BaChiEm-FairnessAudit/blob/main/capstone/khung-ai/model-card.md); Nhóm Khoa học dữ liệu soạn phần kỹ thuật, Nhóm Kiểm định mô hình xác nhận số liệu khớp báo cáo kiểm định. Cập nhật mỗi phiên bản mới, mỗi lần kiểm định lại, khi đổi mục đích hay thị trường, và rà lại ít nhất mỗi năm; model card là bằng chứng EV-MC bắt buộc để Ủy ban xét hồ sơ cấp 3.

> Thay dòng "Điền ở Ngày 10." bằng các ý dưới đây, mỗi ý một gạch đầu dòng, không để lại "…":
>
> - Chỉ số công bằng chính và ngưỡng cho hệ thống ra quyết định về người (tuyển dụng, thưởng, khóa tài khoản), và vì sao: <...>
> - Thuộc tính được đo công bằng, và dữ liệu để đo được giữ ở đâu, ai được xem: <...>
> - Ai chạy kiểm định công bằng, bao lâu một lần, kết quả gửi cho ai: <link ngay-10/kiem-dinh.md>
> - Thư từ chối và kênh khiếu nại: ai viết, ai trả lời, trong bao lâu: <...>
> - Model card: ai sở hữu, cập nhật khi nào: <link capstone/khung-ai/model-card.md>

## Vòng đời mô hình

- **Cổng phê duyệt hệ thống cấp 3** ([ma trận kiểm soát](../khung-ai/ma-tran-kiem-soat.csv)): G1 duyệt thiết kế do Trưởng phòng Tuyển dụng tài xế ký (EV-AIIA, Phòng Rủi ro AI thách thức); G2 duyệt dữ liệu do Giám đốc Vận hành (chủ dữ liệu) ký, DPO đồng duyệt DPIA; G3 kiểm định độc lập do Trưởng nhóm Kiểm định mô hình ký báo cáo nhưng không phê duyệt; G4 duyệt triển khai do Ủy ban Quản trị AI ký; G5 rà soát sau triển khai do Trưởng phòng Rủi ro AI chủ trì mỗi 6 tháng. Nhóm phát triển không ký cổng nào; sổ đăng ký giữ cả lần chuyển giai đoạn bị từ chối.
- **Sổ và nhật ký:** sổ đăng ký mô hình (phiên bản, mã băm, đặc trưng, ngưỡng đã duyệt, người duyệt từng cổng) do Trưởng phòng Rủi ro AI giữ, nhóm phát triển ghi khi đăng ký; nhật ký quyết định (phiên bản, đầu vào, điểm, ngưỡng thực dùng, đề xuất, quyết định cuối, người xét) và nhật ký thay đổi do Trưởng phòng Tuyển dụng tài xế giữ. Đề xuất của nhóm: giữ suốt thời gian mô hình vận hành cộng 5 năm sau khi ngừng dùng, để tái hiện được quyết định khi có khiếu nại muộn (ca chị N. đến sau 8 tháng); thời hạn cuối chờ Pháp chế xác nhận theo lịch lưu giữ. Chỉ ghi thêm, không sửa, không xóa. Được xem: chủ hệ thống, Phòng Rủi ro AI, Nhóm Kiểm định, DPO, Ủy ban và Kiểm toán nội bộ; nhân viên tuyển dụng chỉ xem hồ sơ mình xét.
- **Bốn chỉ số giám sát** ([nguong.csv](../../ngay-11/nguong.csv)), kiểm hằng tháng: PSI đầu vào cảnh báo 0.10, dừng 0.25; tỷ lệ khớp với quyết định cuối cảnh báo 0.60, dừng 0.50; DI giới tính cảnh báo 0.85, dừng 0.80; lệch tỷ lệ đề xuất duyệt so với mốc kiểm định cảnh báo 0.08, dừng 0.12. Trưởng phòng Rủi ro AI nhận mọi cảnh báo và giao người điều tra trong 24 giờ; cảnh báo dừng gửi đồng thời Trưởng phòng Tuyển dụng tài xế và thư ký Ủy ban. Cảnh báo phải là thông báo có người chịu, không phải email hệ thống không ai đọc (bài học Knight Capital: 97 email trước giờ mở cửa).
- **Đảo và dừng:** nhân viên tuyển dụng (người trong vòng) được đảo mọi đề xuất duyệt hay từ chối, ghi lý do và danh tính; không có hồ sơ nào bị từ chối mà chưa có người xét. Trưởng phòng Tuyển dụng tài xế hoặc Trưởng phòng Rủi ro AI được dừng dùng đề xuất của mô hình trong tối đa 1 giờ từ khi chạm ngưỡng dừng, chuyển toàn bộ hồ sơ sang xét tay, báo Ủy ban trong 24 giờ; Ủy ban quyết định cho chạy lại hay ngừng dùng. IT và nhóm phát triển chỉ thực hiện kỹ thuật theo lệnh, không sở hữu quyết định dừng.
- **Thay đổi phải qua lại cổng và tiêu chí huấn luyện lại, ngừng dùng:** đổi mô hình hay trọng số qua lại G2–G4; đổi ngưỡng quyết định qua lại G3 và G4 (ngưỡng 0.58 tự đổi ở tháng 6 là thay đổi không duyệt, phải khôi phục 0.50); đổi dữ liệu nguồn (đề bài kiểm tra, kênh tuyển ứng viên) phải báo chủ hệ thống và Phòng Rủi ro AI trước khi hiệu lực, kèm đánh giá tác động. Chỉ huấn luyện lại khi đã biết nguyên nhân, suy giảm kéo dài ít nhất 2 kỳ giám sát sau khi sửa nguồn hay cấu hình và có nhãn mới độc lập; bản mới chạy challenger song song trước khi qua cổng. Ủy ban xem xét ngừng dùng khi mục đích không còn, dữ liệu hết căn cứ pháp lý, hoặc rủi ro không khắc phục được trong 30 ngày.
