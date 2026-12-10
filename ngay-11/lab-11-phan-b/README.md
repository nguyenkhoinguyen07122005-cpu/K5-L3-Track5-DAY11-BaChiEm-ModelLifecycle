# Lab 11 · Phần B · Kiểm định giả thuyết cho giám sát mô hình (40/100 điểm, ~100 phút)

Ở Phần A, nhóm đặt ngưỡng (PSI 0,10/0,25, DI 0,80…) và áp lên sáu tháng. Phần B hỏi câu mà Nhóm Kiểm định sẽ hỏi: **một con số vượt ngưỡng là tín hiệu thật hay là nhiễu?** Lab 11 chỉ có một thang 100: Phần A 60, Phần B 40 ([RUBRIC](../../RUBRIC.md#lab-11-nhóm-100-điểm)). Xong Phần A thì bắt đầu Phần B trên lớp; phần còn lại làm sau buổi học, nộp cùng hạn Checkpoint 3 (23:59).

| # | Câu hỏi | Kỹ thuật | Lệnh | Phút |
|---|---|---|---|---|
| 0 | Trước khi xem số: nhóm định kiểm điều gì? | Đăng ký trước giả thuyết: H0, H1, α, một phía hay hai phía | — (điền mục 0 tờ trả lời, **commit riêng trước khi chạy**) | 10 |
| 1 | PSI = 0,17 có phải trôi thật không, với n = 800? | Phân phối không của PSI bằng bootstrap, p-value, so với quy tắc 0,10/0,25 | `python3 scripts/kiem_dinh.py psi-null` | 15 |
| 2 | Kiểm 24 ô (6 tháng × 4 đặc trưng) thì bao nhiêu báo động là sai? | Chi bình phương, hiệu chỉnh đa kiểm định Bonferroni và Benjamini–Hochberg | `python3 scripts/kiem_dinh.py da-kiem` | 15 |
| 3 | Thay đổi bắt đầu **từ quyết định nào**? | CUSUM hai phía (Page 1954), độ dài chạy trung bình, báo động sai | `python3 scripts/kiem_dinh.py cusum` | 15 |
| 4 | Khoảng 100 ứng viên nữ mỗi tháng có đủ để nói DI giảm không? | Khoảng tin cậy bootstrap phân tầng, cỡ mẫu và lực kiểm định | `python3 scripts/kiem_dinh.py co-mau` | 15 |
| 5 | Báo cáo giám sát thuê ngoài có đáng tin không? | Bắt lỗi "monitoring theatre" trong [`bao-cao-nha-cung-cap.md`](bao-cao-nha-cung-cap.md) | — | 20 |
| 6 | Ghi tờ trả lời, tự kiểm `python3 -m labkit --phan-b`, commit `ket-qua/phan-b-*.md` và [`tra-loi.md`](tra-loi.md), push | | | 10 |

`python3 scripts/kiem_dinh.py tat-ca` chạy cả bốn lệnh (~2 giây). Mọi phép ngẫu nhiên đã cố định hạt giống 11: chạy lại cho đúng số cũ. Không sửa `scripts/` hay `du-lieu/`.

## Đọc kết quả

- **Đăng ký trước.** Viết H0/H1/α **trước** khi nhìn số, rồi commit. Đặt ngưỡng sau khi xem dữ liệu sao cho "vừa đủ một tháng vượt" là đoán mò có hệ thống (HARKing). Team chấm xem thứ tự commit.
- **PSI dưới H0.** Khi không có trôi, PSI vẫn > 0 vì nhiễu lấy mẫu; độ lớn phụ thuộc cỡ mẫu và số khoảng. Khi n lớn, PSI ≈ (1/M + 1/N)·χ²(B − 1), với B là số khoảng (Yurdakul và Naranjo 2020). Vì thế quy tắc 0,10/0,25 **không** gắn với tỷ lệ báo động sai nào. Hỏi: ở n = 800, phân vị 99 của PSI là bao nhiêu? Ngưỡng 0,10 khắt khe hay lỏng so với nó?
- **Kiểm tra chéo hai cách.** `phan-b-psi-null.md` đặt ngưỡng bootstrap cạnh ngưỡng tính từ χ². Ở đây bootstrap giữ tập gốc cố định, nên hệ số đúng là 1/N chứ không phải 1/M + 1/N. Chọn sai hệ số thì ngưỡng lệch gần gấp đôi. Hai phương pháp độc lập cho cùng một con số là bằng chứng mạnh hơn một con số đứng một mình.
- **p-value không phải độ lớn.** p rất nhỏ chỉ nói "khó là nhiễu", không nói "quan trọng". Một thay đổi nhỏ vô hại với n lớn vẫn có p nhỏ. Báo cáo cả độ lớn (PSI, chênh tỷ lệ) lẫn p.
- **Đa kiểm định.** Với m phép kiểm độc lập đều đúng H0, xác suất có ít nhất một báo động sai là 1 − (1 − α)^m. Bonferroni (α/m) kiểm soát xác suất đó (FWER); Benjamini–Hochberg kiểm soát **tỷ lệ** báo động sai trong số các báo động (FDR), ít bảo thủ hơn.
- **CUSUM** cộng dồn độ lệch nhỏ, báo khi tổng vượt h. "Lần cuối S = 0" trước báo động là ước lượng điểm bắt đầu thay đổi. Với k = 0,5, h = 5, khi quá trình ổn định trung bình khoảng 465 quan sát có một báo động sai mỗi phía (ARL0): trên chuỗi 4.800 quyết định, báo động sai là **chuyện bình thường**. Báo động nào nối được với một thay đổi trong `nhat-ky-thay-doi.csv` hay cột `nguong` mới là bằng chứng.
- **Lực kiểm định.** Khoảng tin cậy của DI chứa 0,80 nghĩa là **chưa đủ bằng chứng**, không phải "đạt". Muốn phát hiện DI giảm nhỏ cần nhiều hồ sơ hơn một tháng: gộp tháng, hay chấp nhận phát hiện chậm.

## Chấm điểm (40 trên thang 100 của Lab 11)

| Phần | Điểm | Cách chấm |
|---|---|---|
| 0 · Đăng ký trước | 4 | Đủ H0, H1, α, chiều cho 4 câu (2); commit chứa mục 0 có trước commit đầu tiên chứa `ket-qua/phan-b-*` (2) |
| 1 · PSI dưới H0 | 8 | `ket-qua/phan-b-psi-null.md` khớp khi team chấm chạy lại (2); đúng phân vị 99 của PSI lớn nhất, tháng bác bỏ H0 (3); nhận xét đúng về quy tắc 0,10 ở n này và về p-value so với độ lớn (3) |
| 2 · Đa kiểm định | 8 | File khớp (2); đúng số báo động chưa hiệu chỉnh, sau Bonferroni, sau BH (3); nêu đúng ô bị loại sau hiệu chỉnh và lý do (3) |
| 3 · CUSUM | 7 | File khớp (2); đúng điểm bắt đầu ước lượng cho T4 và T6 (2); chỉ ra báo động không nối được với thay đổi nào và giải thích bằng ARL0 (3) |
| 4 · Lực kiểm định | 7 | File khớp (2); đúng các tháng có KTC không chứa 0,80 và số nữ cần cho DI 0,80 (3); đề xuất cách giám sát DI hợp lý (gộp tháng, theo dõi luỹ kế…) (2) |
| 5 · Monitoring theatre | 6 | So danh sách đoạn lỗi với đáp án: mỗi đoạn đúng +1, mỗi đoạn bắt nhầm −1, tối thiểu 0, tối đa 6 |

## Chuyện thật: vì sao giám sát cần thống kê đúng

- **Zillow Offers, 2021.** Mô hình định giá nhà dùng để mua nhà không theo kịp thị trường đang đổi chiều. Quý 3/2021 Zillow ghi giảm giá trị tồn kho 304 triệu USD; cả năm ghi giảm 407,9 triệu USD. Mảng Homes lỗ trước thuế 881 triệu USD. Ngày 2/11/2021 công ty đóng mảng này và cắt khoảng 25% nhân sự ([8-K Q3 2021](https://www.sec.gov/Archives/edgar/data/1617640/000161764021000085/q32021991.htm), [10-K 2021](https://www.sec.gov/Archives/edgar/data/1617640/000161764022000013/z-20211231.htm)). Bài học: trôi khái niệm (giá ↔ đặc trưng) không hiện trên biểu đồ PSI đầu vào.
- **Epic Sepsis Model.** Đánh giá độc lập tại Michigan Medicine trên 27.697 bệnh nhân (38.455 lượt nhập viện, 12/2018–10/2019) cho AUC 0,63, so với 0,76–0,83 nhà phát triển công bố. Mô hình cảnh báo 18% bệnh nhân nhưng bỏ sót 67% ca nhiễm khuẩn huyết ([Wong và cộng sự, JAMA Intern Med 2021](https://doi.org/10.1001/jamainternmed.2021.2626)). Khi COVID đến, số cảnh báo tăng 43% dù số bệnh nhân giảm 35%; Michigan Medicine tạm dừng cảnh báo vào tháng 4/2020 ([JAMA Netw Open 2021](https://doi.org/10.1001/jamanetworkopen.2021.35286)). Bài học: tỷ lệ cảnh báo là một chỉ số giám sát, và cú sốc dân số làm nó nhảy.
- **Công cụ tuyển dụng của Amazon.** Hệ thống chấm CV học từ dữ liệu cũ và hạ điểm hồ sơ có chữ "women's"; Amazon bỏ dự án (Dastin, Reuters, 10/10/2018; [bản đăng lại trên Euronews](https://www.euronews.com/2018/10/10/amazon-scraps-secret-ai-recruiting-tool-that-showed-bias-against-women)). Ngoài lỗi thiên lệch, Reuters cho biết công cụ còn trả kết quả gần như ngẫu nhiên. Bài học: thiên lệch có sẵn trong nhãn lịch sử, nên đo DI theo nhóm ngay từ cổng đầu.
- **NYC Local Law 144 và "null compliance".** Luật NYC bắt công cụ tuyển dụng tự động phải được kiểm toán thiên lệch và công bố impact ratio, nhưng không đặt ngưỡng đạt/trượt (6 RCNY §5-300 đến 5-304, áp dụng từ 5/7/2023). Nhóm nghiên cứu kiểm tra 391 nhà tuyển dụng và chỉ tìm được 18 báo cáo kiểm toán công khai ([Wright và cộng sự, FAccT 2024](https://arxiv.org/abs/2406.01399)). Đó là "monitoring theatre" ở quy mô thành phố.
- **Quy tắc 4/5 sắp mất tư cách hướng dẫn liên bang.** Ngày 8/12/2026, EEOC biểu quyết 2–1 thông qua quy định cuối cùng huỷ *Uniform Guidelines* (29 CFR 1607), văn bản chứa quy tắc bốn phần năm. Quy định có hiệu lực 30 ngày sau khi đăng Federal Register, dự kiến tháng 1/2027; lúc soạn bài (10/12/2026) chưa đăng. OFCCP (Bộ Lao động) đã bỏ bản UGESP của mình từ 26/10/2026 ([thông cáo EEOC](https://www.eeoc.gov/newsroom/eeoc-approves-final-rule-rescinding-uniform-guidelines-employee-selection-procedures); văn bản gốc 43 FR 38290, 25/8/1978, phần quy định từ trang 38295; bản hiện hành trên [eCFR](https://www.ecfr.gov/current/title-29/subtitle-B/chapter-XIV/part-1607)). Trách nhiệm pháp lý về disparate impact theo Title VII vẫn còn. Ngay bản cũ ([§1607.4(D)](https://www.law.cornell.edu/cfr/text/29/1607.4)) cũng nói chênh lệch dựa trên số nhỏ, không có ý nghĩa thống kê, có thể không coi là tác động bất lợi. Vì thế trong bài này DI 0,80 chỉ là ngưỡng sàng lọc. Phải đi kèm khoảng tin cậy (mục 4) mới thành bằng chứng.
- **Quy định chung.** [EU AI Act Điều 72](https://artificialintelligenceact.eu/article/72/) bắt hệ thống rủi ro cao phải giám sát sau khi đưa ra thị trường; tuyển dụng thuộc Phụ lục III, điểm 4. Theo gói Digital Omnibus đã có hiệu lực từ 27/7/2026, nghĩa vụ cho hệ thống Phụ lục III lùi từ 2/8/2026 sang **2/12/2027** ([Gibson Dunn](https://www.gibsondunn.com/eu-ai-act-omnibus-agreement-postponed-high-risk-deadlines-and-other-key-changes/)). Số hiệu và ngày này lấy từ các bài phân tích của công ty luật; khi trích chính thức, kiểm lại trên EUR-Lex. [SR 11-7](https://www.federalreserve.gov/supervisionreg/srletters/sr1107.htm) (Fed/OCC 2011) yêu cầu ba thành phần thẩm định: tính hợp lý về khái niệm, giám sát liên tục và phân tích kết quả.
- **Công cụ thực tế.** Thư viện Evidently mặc định dùng KS/χ² khi dưới 1.000 dòng, và Wasserstein/Jensen–Shannon (ngưỡng 0,1) khi trên 1.000 dòng. Lý do: với n lớn, kiểm định p-value báo trôi cho cả thay đổi vô hại ([Evidently, data drift trên dữ liệu lớn](https://www.evidentlyai.com/blog/data-drift-detection-large-datasets)). Đây là đúng điểm "p-value không phải độ lớn" ở trên.

## Bài đọc số thật (không chấm điểm, ~15 phút): Epic Sepsis Model

Dùng số công bố của Wong và cộng sự 2021 (đơn vị: lượt nhập viện). 38.455 lượt, 2.552 lượt có nhiễm khuẩn huyết, mô hình cảnh báo 6.971 lượt, bỏ sót 1.709 lượt dương tính. Trả lời ở mục 6 của `tra-loi.md`:

1. Dựng bảng nhầm lẫn 2×2, tính độ nhạy, PPV, độ đặc hiệu và số cảnh báo cần xem để bắt một ca thật.
2. Phụ lục của bài báo cho biết khi phát triển, thời điểm khởi phát được đặt trước lúc bác sĩ can thiệp, dùng mã ICD-9. Vì sao định nghĩa nhãn này có thể làm AUC lúc phát triển cao hơn thực tế (gợi ý: rò rỉ nhãn qua hành động của bác sĩ)?
3. Phụ lục cũng lập luận nên tính AUC theo từng lượt nhập viện thay vì theo từng khung giờ dự báo. Nêu một lý do AUC theo khung giờ bị lệch.
4. Nối với Phần B: nếu giám sát tỷ lệ cảnh báo hằng tháng, giai đoạn COVID (cảnh báo +43%, bệnh nhân −35%) sẽ hiện ra ở kiểm định nào trong bài này?

Thêm một ca về nhãn đại diện: thuật toán quản lý sức khoẻ dân số dùng **chi phí** làm nhãn cho **nhu cầu**; sửa nhãn làm tỷ lệ bệnh nhân da đen được hỗ trợ thêm tăng từ 17,7% lên 46,5% ([Obermeyer và cộng sự, Science 2019](https://doi.org/10.1126/science.aax2342)). Giám sát drift không bắt được lỗi này vì mô hình ổn định — chỉ là ổn định trên nhãn sai.

## Bài thực hành số thật (không chấm điểm, ~20 phút): Epic và COVID-19

File `du-lieu/epic-covid-canh-bao.csv` là bảng theo tuần của Wong và cộng sự (JAMA Netw Open 2021, giấy phép CC-BY). Dữ liệu lấy từ 24 bệnh viện thuộc 4 hệ thống y tế, ngưỡng điểm 6, mỗi bệnh nhân tối đa một cảnh báo mỗi ngày. Cột `ngay_so_voi_ca_covid_dau` = 0 là tuần có ca COVID đầu tiên tại hệ thống.

1. So sánh tỷ lệ cảnh báo tuần −21 với tuần +21 bằng KTC 95% cho hiệu hai tỷ lệ. Khoảng đó có chứa 0 không?
2. Lấy 6 tuần đầu làm mức nền rồi chạy CUSUM một phía trên điểm z của tỷ lệ cảnh báo, với k = 0,5 và h = 5. Báo động xảy ra ở tuần nào? Bài báo nói Michigan tạm dừng cảnh báo vào tháng 4/2020; nối kết quả của bạn với chi tiết đó.
3. Đơn vị đếm là bệnh-nhân-ngày, và cùng một người nằm viện nhiều ngày. Giả định độc lập bị vi phạm theo hướng nào: p-value thật lớn hơn hay nhỏ hơn con số bạn tính?
4. Số bệnh nhân giảm 35% nhưng số cảnh báo mỗi ngày tăng 43%. Đây là trôi dữ liệu đầu vào hay trôi khái niệm? Có thể kết luận mô hình "hỏng" mà không cần nhãn sepsis không?

## Suy luận ngược (không chấm điểm, ~10 phút): khi quy tắc 4/5 không còn trong luật

Ngày 8/12/2026, EEOC bỏ phiếu 2–1 thông qua quy tắc cuối cùng hủy phần diễn giải của Uniform Guidelines (29 CFR 1607). Trong phần bị hủy có quy tắc 4/5. Phần lưu hồ sơ vẫn được giữ. Quy tắc có hiệu lực 30 ngày sau khi đăng Federal Register, và đến lúc soạn bài này nó chưa được đăng. EEOC không ra dự thảo lấy ý kiến, nên văn bản cuối chưa công khai. Hãy lập luận chỉ từ những gì đã biết:

1. Điều §1607.4(D) cũ đã nói rằng chênh lệch nhỏ, không có ý nghĩa thống kê, có thể không coi là tác động bất lợi. Vậy quy tắc 4/5 vốn là phép sàng lọc hay phép kiểm định? Dùng kết quả bài 4 (KTC của DI) để trả lời.
2. Title VII vẫn còn, và án lệ disparate impact cũng vậy. Nếu nhóm bỏ báo cáo DI vì "luật không còn yêu cầu", rủi ro nào vẫn còn nguyên? Kể cả NYC Local Law 144 và EU AI Act.
3. Viết một câu cho Ủy ban: ngưỡng DI của nhóm sẽ dựa vào gì khi không còn con số 0,80 trong văn bản liên bang?

## Nguồn

- Yurdakul, Naranjo, [Statistical properties of the population stability index](https://files.wmich.edu/s3fs-public/attachments/u730/2022/PSIfinal.pdf), *Journal of Risk Model Validation* 14(4), 89–100, 2020 (doi:10.21314/JRMV.2020.227): ngưỡng PSI cố định không gắn với sai lầm loại I/II; đề xuất ngưỡng theo phân vị chi bình phương.
- Benjamini, Hochberg, [*Controlling the False Discovery Rate: A Practical and Powerful Approach to Multiple Testing*](https://www.jstor.org/stable/2346101), JRSS-B 57(1), 289–300, 1995.
- Page, [*Continuous Inspection Schemes*](https://doi.org/10.1093/biomet/41.1-2.100), Biometrika 41(1/2), 100–115, 1954; Montgomery, *Introduction to Statistical Quality Control* (Wiley), thiết kế CUSUM k = 0,5, h = 5, ARL0 ≈ 465.
- Rabanser, Günnemann, Lipton, [Failing Loudly: An Empirical Study of Methods for Detecting Dataset Shift](https://arxiv.org/abs/1810.11953) (NeurIPS 2019): phát hiện trôi bằng kiểm định hai mẫu, gộp nhiều phép kiểm theo từng chiều bằng hiệu chỉnh Bonferroni.
- Gelman, Loken, [*The garden of forking paths*](https://stat.columbia.edu/~gelman/research/unpublished/p_hacking.pdf) (2013) và Kerr, [*HARKing: Hypothesizing After the Results are Known*](https://doi.org/10.1207/s15327957pspr0203_4), Personality and Social Psychology Review 2(3), 196–217, 1998: vì sao phải đăng ký trước.
- Wong A et al. Quantification of Sepsis Model Alerts in 24 US Hospitals Before and During the COVID-19 Pandemic. JAMA Netw Open. 2021;4(11):e2135286 (CC-BY): https://jamanetwork.com/journals/jamanetworkopen/fullarticle/2786271
- SHRM, EEOC Rescinds Longstanding Employee Selection Guidelines (12/2026): https://www.shrm.org/topics-tools/employment-law-compliance/eeoc-rescinds-longstanding-employee-selection-guidelines
- Littler, EEOC Rescinds EEO Reporting Requirements (9/12/2026): https://www.littler.com/news-analysis/asap/eeoc-rescinds-eeo-reporting-requirements
- DirectEmployers, EEOC Sends UGESP Rescission to OIRA (23/10/2026): https://directemployers.org/2026/10/23/eeoc-ugesp-rescission-final-rule-oira/
