<p align="center">
  <img src="docs/assets/hero.svg" alt="Quản trị vòng đời mô hình · Track 5 · Ngày 11" width="100%">
</p>

<p align="center">
  <img alt="Python" src="https://img.shields.io/badge/python-3.9%2B-2e548a?style=flat-square">
  <img alt="Buổi" src="https://img.shields.io/badge/bu%E1%BB%95i-3%20gi%E1%BB%9D-1a3355?style=flat-square">
  <img alt="Dữ liệu" src="https://img.shields.io/badge/data-CaseCo%20gi%E1%BA%A3%20l%E1%BA%ADp-2f8f5b?style=flat-square">
  <img alt="Track" src="https://img.shields.io/badge/AI20K-Track%205%20%C2%B7%20Day%2011-667085?style=flat-square">
</p>

<h3 align="center">Mô hình đã được duyệt.<br><em>Làm sao giữ cho nó đáng tin sau ngày đi vào vận hành?</em></h3>

---

> **Ví dụ hư cấu.** CaseCo (công ty vận hành app đặt xe), mô hình DriverFast, 977 hồ sơ huấn luyện, 4.800 quyết định trong [`du-lieu/nhat-ky-van-hanh.csv`](du-lieu/nhat-ky-van-hanh.csv) và mọi tài liệu ở đó là giả lập. [`du-lieu/tom-tat-vong-doi-mo-hinh.md`](du-lieu/tom-tat-vong-doi-mo-hinh.md) là diễn giải để dạy học, **không phải văn bản pháp luật và không phải tư vấn pháp lý**.

Ngày 10, Nhóm Kiểm định đề xuất DriverFast v2 và Ủy ban duyệt có điều kiện. Hôm nay mô hình **đi vào vận hành** và nhóm chịu trách nhiệm cho sáu tháng đầu. Nhóm đặt **bằng chứng cho năm cổng phê duyệt**, liệt kê những gì cần để **tái hiện một quyết định** từ tám tháng trước, đặt **ngưỡng cảnh báo và ngưỡng dừng** cho ba biểu đồ giám sát, rồi làm Lab: đăng ký mô hình vào sổ, đưa nó qua các cổng, đọc báo cáo giám sát sáu tháng, áp ngưỡng của chính mình, và điều tra một tháng mà **không biểu đồ trôi nào giải thích được**.

**Hình thức:** ba chu trình, Lab 11 và phần capstone làm theo nhóm. Mỗi chu trình có ba vai, **đổi sau mỗi chu trình**: Người gõ, Người đọc, Người chạy. Phiếu ra lớp làm một mình.

**Dành cho ai:** chỉ cần Python 3.9 trở lên, **không cần cài thư viện**. Sổ đăng ký mô hình (việc của MLflow) và báo cáo trôi (việc của Evidently) được viết lại bằng thư viện chuẩn để đọc được từng dòng. Mở [`docs/lab/huong-dan-hoc-vien-ngay-11.html`](docs/lab/huong-dan-hoc-vien-ngay-11.html) bằng trình duyệt để xem việc từng phần. [Xem các chặng và điểm tự kiểm](CHECKPOINTS.md).

**Sau buổi học bạn làm được:**
- đặt **cổng phê duyệt** cho một mô hình và gọi tên bằng chứng của từng cổng;
- dùng **sổ đăng ký mô hình, nhật ký quyết định và nhật ký thay đổi** để tái hiện một kết quả cũ;
- phân biệt **trôi dữ liệu, trôi khái niệm, trôi công bằng** và **thay đổi không kiểm soát**, đặt ngưỡng có người chịu và hành động;
- thiết kế **giám sát của con người**: ai đảo được một quyết định, ai dừng được mô hình;
- lập **ma trận kiểm soát vòng đời** cho capstone.

## Trước buổi học

1. Fork repo theo [hướng dẫn nộp bài](SUBMISSION.md), clone fork của nhóm về máy rồi chạy:

```bash
python3 check_setup.py
```

Khi thấy `Sẵn sàng`, máy đã chạy được các script và huấn luyện thử được mô hình (khoảng 5 giây).

2. Đọc [`du-lieu/tom-tat-vong-doi-mo-hinh.md`](du-lieu/tom-tat-vong-doi-mo-hinh.md) (khoảng 15 phút).
3. Chép `capstone/van-hanh/charter-v0.md` của nhóm từ fork Ngày 10 (giữ mục Ngày 11 của repo này). Đọc nhận xét Checkpoint 2 của giảng viên.

Trên Windows, chạy trong PowerShell và bật UTF-8 để script in được tiếng Việt; nếu máy dùng lệnh `python`, thay `py` bằng `python`.

```powershell
$env:PYTHONUTF8 = "1"
py check_setup.py
```

## Lịch buổi học (3 giờ)

```mermaid
flowchart LR
    M["0:00 Mở đầu<br/>Zillow Offers"] --> C1["0:10 Chu trình 1<br/>cổng và bằng chứng"]
    C1 --> C2["0:30 Chu trình 2<br/>phiên bản, vết kiểm toán"]
    C2 --> C3["0:50 Chu trình 3<br/>giám sát, con người"]
    C3 --> L["1:20 Lab 11<br/>sáu tháng vận hành"]
    L --> K["2:10 Capstone<br/>ma trận kiểm soát"]
    K --> B["2:45 Bàn giao<br/>phiếu ra lớp"]
```

| Giờ | Phần | Nhóm làm ra |
|---|---|---|
| 0:00–0:10 | Mở đầu: Zillow Offers 2021. Bình chọn: “Mô hình đã kiểm định thì vẫn còn hiệu lực” | Câu trả lời để so lúc cuối giờ |
| 0:10–0:30 | Chu trình 1 · Cổng và bằng chứng | [`ngay-11/cong-phe-duyet.csv`](ngay-11/cong-phe-duyet.csv) |
| 0:30–0:50 | Chu trình 2 · Phiên bản và vết kiểm toán: một khiếu nại đến sau tám tháng | [`ngay-11/tai-hien.csv`](ngay-11/tai-hien.csv) |
| 0:50–1:10 | Chu trình 3 · Giám sát và con người: ba biểu đồ, ba ngưỡng | [`ngay-11/nguong.csv`](ngay-11/nguong.csv) |
| 1:10–1:20 | Nghỉ | |
| 1:20–2:10 | **Lab 11 · Sáu tháng vận hành DriverFast** (sáu bước, bảng dưới) | [`ngay-11/nhat-ky-giam-sat.csv`](ngay-11/nhat-ky-giam-sat.csv), [`ngay-11/bao-cao-vong-doi.md`](ngay-11/bao-cao-vong-doi.md) |
| 2:10–2:45 | Capstone: ma trận kiểm soát vòng đời, mục Ngày 11 của Charter | [`capstone/khung-ai/ma-tran-kiem-soat.csv`](capstone/khung-ai/ma-tran-kiem-soat.csv) |
| 2:45–3:00 | Bàn giao: bình chọn lại, phiếu ra lớp | Phiếu giấy |

## Lab 11 · Sáu tháng vận hành DriverFast (50 phút)

Dữ liệu: [`du-lieu/nhat-ky-van-hanh.csv`](du-lieu/nhat-ky-van-hanh.csv), 800 quyết định mỗi tháng trong sáu tháng. Mỗi dòng ghi phiên bản mô hình, đầu vào, điểm, ngưỡng, đề xuất của mô hình và **quyết định cuối của nhân viên**. [`du-lieu/nhat-ky-thay-doi.csv`](du-lieu/nhat-ky-thay-doi.csv) ghi những thay đổi đã được báo.

| Giờ | Bước | Lệnh | Điền |
|---|---|---|---|
| 0–10′ | 1 · Đăng ký và qua cổng | `python3 scripts/huan_luyen.py --ten v2 --cau-hinh du-lieu/driverfast-v2.txt`, rồi `python3 scripts/dang_ky.py dang-ky ...` và `chuyen ...` (xem handout 26) | `bao-cao-vong-doi.md` mục 1 |
| 10–18′ | 2 · Đọc sáu tháng giám sát | `python3 scripts/theo_doi.py`; điền dòng thứ tư của `nguong.csv`; `python3 scripts/ap_nguong.py` | `nguong.csv` |
| 18–30′ | 3 · Nhật ký giám sát | đọc `ket-qua/canh-bao.md` và `du-lieu/nhat-ky-thay-doi.csv` | `nhat-ky-giam-sat.csv`, mục 2 |
| 30–38′ | 4 · Điều tra tháng 6 | `python3 scripts/tai_hien.py --thang T6`, rồi `--quyet-dinh Q.....` | mục 3 |
| 38–46′ | 5 · Giám sát của con người, đề xuất | đọc dòng “Tỷ lệ nhân viên đảo đề xuất” | mục 4, mục 5 |
| 46–50′ | 6 · Ghi chép và tự kiểm | `python3 -m labkit` | `ngay-11/lab-11.md` |

`python3 scripts/kiem_vong_doi.py` **đối chiếu nhật ký giám sát với chính ngưỡng nhóm đặt**: tháng nào chạm ngưỡng dừng mà nhóm không dừng thì hoặc hành động sai, hoặc ngưỡng sai. Đặt ngưỡng bao nhiêu, xếp tháng nào vào loại nào, đề xuất gì là phán đoán của nhóm; giảng viên chấm như một Ủy ban đọc báo cáo rà soát.

## Luật chơi

Xem thêm [quy định khi làm bài](RULES.md).

> [!IMPORTANT]
> - **Kiểm định có hạn dùng.** Nó mô tả thế giới lúc huấn luyện; giám sát gia hạn cho nó.
> - **Ngưỡng = con số + người có quyền + hành động đã thống nhất.** Thiếu một trong ba thì cảnh báo bị bỏ qua.
> - **Không phải mọi thay đổi đều là trôi.** Đầu vào không đổi mà đầu ra đổi thì xem vết kiểm toán trước.
> - **Người xây không tự duyệt.** Người được dừng mô hình là chủ hệ thống hoặc tuyến 2, không phải IT hay nhóm phát triển.
> - **Đừng huấn luyện lại khi chưa biết nguyên nhân.**
> - Không sửa `du-lieu/` và `scripts/`. Đây không phải tư vấn pháp lý.

## Chấm điểm

- **Lab 11 (nhóm, 100 điểm):** Phần A 60 (ba chu trình 18 · Sổ đăng ký 6 · Nhật ký giám sát 15 · Điều tra tháng 6 9 · Giám sát của con người 6 · Đề xuất và ghi chép 6) · Phần B 40: [kiểm định giả thuyết cho giám sát](ngay-11/lab-11-phan-b/README.md) (đăng ký trước, PSI dưới H0, đa kiểm định, CUSUM, lực kiểm định, monitoring theatre), lệnh `python3 scripts/kiem_dinh.py tat-ca`.
- **Capstone:** ma trận kiểm soát vòng đời và mục Charter, vào Checkpoint 3.
- **Phiếu ra lớp (cá nhân, trên giấy):** một câu, 0/1/2.
- **Sau buổi (cá nhân, LMS):** [handout 27](docs/handouts/27-phieu-ra-lop-va-bai-ve-nha.md).

Chi tiết: **[`RUBRIC.md`](RUBRIC.md)**.

## Nộp bài

Nhóm làm trên **một fork chung** (tên theo mẫu `K5-L3-Track5-DAY11-TenNhom-ModelLifecycle`), đẩy lên nhánh `main`, mỗi thành viên nộp **link fork** trên LMS. Trước khi đẩy:

```bash
python3 -m labkit              # mốc cuối Lab 11
python3 -m labkit --capstone   # mốc cuối giờ
```

## Bản đồ repo

```text
README.md            trang này                     RUBRIC.md          cách chấm điểm
AGENTS.md            dành cho agent đang giúp bạn  SUBMISSION.md      cách nộp và tự kiểm
TEAM.md              phân công, vai từng chu trình CHECKPOINTS.md     đầu ra từng chặng
RULES.md             quy định khi làm bài          check_setup.py     kiểm tra môi trường
docs/lab/            hướng dẫn học viên và đồng hồ Lab 11 (mở bằng trình duyệt)
docs/handouts/       hướng dẫn Lab 11, phiếu ra lớp và bài về nhà
du-lieu/             977 hồ sơ huấn luyện, nhật ký vận hành sáu tháng, nhật ký thay đổi, vai trò, bằng chứng, hai tình huống, bản tóm tắt
ngay-11/             cong-phe-duyet.csv, tai-hien.csv, nguong.csv, nhat-ky-giam-sat.csv, bao-cao-vong-doi.md, lab-11.md
ngay-11/lab-11-phan-b/  Phần B: README, tra-loi.md, bao-cao-nha-cung-cap.md (kết quả ở ket-qua/phan-b-*.md)
capstone/            khung-ai/ma-tran-kiem-soat.csv · van-hanh/charter-v0.md
scripts/             huan_luyen.py · dang_ky.py · theo_doi.py · ap_nguong.py · tai_hien.py · kiem_*.py (soát bài)
labkit/              python3 -m labkit [--capstone]
ket-qua/             mô hình, sổ đăng ký, báo cáo giám sát, cảnh báo do script ghi ra (đẩy lên cùng bài)
```

<details>
<summary><b>Lỗi thường gặp</b></summary>

| Triệu chứng | Nguyên nhân | Cách gỡ |
|---|---|---|
| `python3: command not found` | Windows dùng `python` hoặc `py` | chạy `py check_setup.py` |
| Chữ Việt in ra lỗi trên Windows | console không dùng UTF-8 | `$env:PYTHONUTF8 = "1"` |
| `chưa có ket-qua/v2-mo-hinh.json` | chưa huấn luyện v2 | chạy lệnh đầu của bước 1 |
| `phiên bản 2.0 đã có trong sổ` | đăng ký hai lần | không sao: sổ không cho ghi đè; chạy `dang_ky.py xem` rồi làm tiếp lệnh `chuyen` |
| `Cổng từ chối` | thiếu bằng chứng, sai người duyệt, nhảy cóc | đọc từng dòng `✗`; lần bị từ chối cũng là một phần của bài |
| `theo ngưỡng nhóm đặt, tháng này ở mức ...` | cột `muc` khác kết quả áp ngưỡng | mở `ket-qua/canh-bao.md`; sửa nhật ký, hoặc sửa ngưỡng rồi chạy lại `ap_nguong.py` |
| `tỷ lệ đảo đề xuất ... không khớp` | chép nhầm dòng tỷ lệ khớp | lấy dòng “Tỷ lệ nhân viên đảo đề xuất” trong `ket-qua/theo-doi.md` |
| Muốn làm lại sổ từ đầu | sổ có lần thử sai | xóa `ket-qua/so-mo-hinh.json` rồi đăng ký lại; ghi việc này trong `lab-11.md` |

</details>

## Ghi công

Zillow Group, Form 10-Q quý 3/2021. SEC, lệnh xử phạt Knight Capital Americas LLC (2013). Gama và cộng sự (2014); Sculley và cộng sự (2015); Parasuraman và Riley (1997). Federal Reserve SR 11-7. NIST AI RMF 1.0. ISO/IEC 42001:2023. Quy định (EU) 2024/1689, sửa bởi Quy định (EU) 2026/1744. Luật Trí tuệ nhân tạo 134/2025/QH15. Ý tưởng công cụ: MLflow Model Registry, Evidently. Diễn giải ngắn, không chép nguyên văn; đây không phải tư vấn pháp lý. VinUniversity · AI20K · Track 5.

## Góp ý bài lab (30 giây)

Chia sẻ phần hướng dẫn còn khó hiểu qua [form góp ý K5](https://docs.google.com/forms/d/e/1FAIpQLSd8Mh7YkGEn-hnaePgbli4KqJ8-rkzCrFOIjr3YyCcrDs1UHA/viewform?usp=publish-editor), chọn **Track 5**, rồi **L3 · Day11**. Form không yêu cầu email, họ tên hoặc MSSV.
