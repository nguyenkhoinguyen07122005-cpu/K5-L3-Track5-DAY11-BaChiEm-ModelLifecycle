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
- **PSI dưới H0.** Khi không có trôi, PSI vẫn > 0 vì nhiễu lấy mẫu; độ lớn phụ thuộc cỡ mẫu và số khoảng. PSI xấp xỉ χ²·(1/n + 1/m) (Yurdakul và Naranjo 2020), nên quy tắc 0,10/0,25 **không** gắn với tỷ lệ báo động sai nào. Hỏi: ở n = 800, phân vị 99 của PSI là bao nhiêu? Ngưỡng 0,10 khắt khe hay lỏng so với nó?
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

## Nguồn

- Yurdakul, Naranjo, [Statistical properties of the population stability index](https://files.wmich.edu/s3fs-public/attachments/u730/2022/PSIfinal.pdf), *Journal of Risk Model Validation* 14(4), 89–100, 2020 (doi:10.21314/JRMV.2020.227): ngưỡng PSI cố định không gắn với sai lầm loại I/II; đề xuất ngưỡng theo phân vị chi bình phương.
- Benjamini, Hochberg, *Controlling the False Discovery Rate: A Practical and Powerful Approach to Multiple Testing*, JRSS-B 57(1), 289–300, 1995.
- Page, *Continuous Inspection Schemes*, Biometrika 41(1/2), 100–115, 1954; Montgomery, *Introduction to Statistical Quality Control* (Wiley), thiết kế CUSUM k = 0,5, h = 5, ARL0 ≈ 465.
- Rabanser, Günnemann, Lipton, [Failing Loudly: An Empirical Study of Methods for Detecting Dataset Shift](https://arxiv.org/abs/1810.11953) (NeurIPS 2019): phát hiện trôi bằng kiểm định hai mẫu, gộp nhiều phép kiểm theo từng chiều bằng hiệu chỉnh Bonferroni.
- Gelman, Loken, *The garden of forking paths* (2013) và Kerr, *HARKing: Hypothesizing After the Results are Known*, Personality and Social Psychology Review 2(3), 1998: vì sao phải đăng ký trước.
