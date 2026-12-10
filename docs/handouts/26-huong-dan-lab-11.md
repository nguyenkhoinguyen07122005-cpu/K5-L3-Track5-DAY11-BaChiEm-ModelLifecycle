# Handout 26 · Chu trình và Lab 11 từng bước

Mọi bài hôm nay là sửa một file trong `ngay-11/` rồi chạy một script. Mã viết hoa phải chép đúng. Nhiều giá trị trong một ô thì nối bằng `;`.
Đọc trước: `du-lieu/tom-tat-vong-doi-mo-hinh.md`.

## Mã dùng chung

| Chỗ | Giá trị |
|---|---|
| Vai trò (`du-lieu/vai-tro.csv`) | `NHOM_PT` · `CHU_HT` · `CHU_DL` · `VH` · `DPO` · `KD` · `RR_AI` · `UB_AI` · `KT_NB` |
| Bằng chứng (`du-lieu/bang-chung.csv`) | `EV-HS` · `EV-AIIA` · `EV-DS` · `EV-DPIA` · `EV-KD` · `EV-CB` · `EV-MC` · `EV-GS` · `EV-CN` · `EV-NK` · `EV-RS` … |
| Giai đoạn trong sổ đăng ký | `PHAT_TRIEN` → `KIEM_DINH` → `VAN_HANH` → `NGUNG` |
| Chỉ số giám sát | `PSI_DAU_VAO` (cao là xấu) · `TY_LE_KHOP` (thấp là xấu) · `DI_GIOI_TINH` (thấp là xấu) · `LECH_TY_LE_DUYET` (cao là xấu) |
| `muc` | `BINH_THUONG` · `CANH_BAO` · `DUNG` |
| `loai` | `ON_DINH` · `TROI_DU_LIEU` · `TROI_KHAI_NIEM` · `TROI_CONG_BANG` · `THAY_DOI_KHONG_DUYET` |
| `hanh_dong` | `TIEP_TUC` · `DIEU_TRA` · `HUAN_LUYEN_LAI` · `TAM_DUNG` · `KHOI_PHUC` |
| Kiểu giám sát của con người | `TRONG_VONG` · `TREN_VONG` |
| Đề xuất | `TIEP_TUC` · `TIEP_TUC_CO_DIEU_KIEN` · `TAM_DUNG` · `KHOI_PHUC` |

## Chu trình 1 · Cổng và bằng chứng (7 phút)
Mở `ngay-11/cong-phe-duyet.csv`. Với mỗi cổng G1–G5: **một** bằng chứng nhóm sẽ đòi, ai ký, một câu lý do.

```bash
python3 scripts/kiem_cong.py
```

## Chu trình 2 · Tái hiện một quyết định (7 phút)
Đọc `du-lieu/tranh-chap.md`. Với mỗi vật V1–V8, ghi `CO` hoặc `KHONG` và một câu lý do vào `ngay-11/tai-hien.csv`.

```bash
python3 scripts/kiem_tai_hien.py
```

## Chu trình 3 · Ngưỡng (7 phút)
Đọc `du-lieu/ba-bieu-do.md`. Điền **ba dòng đầu** của `ngay-11/nguong.csv`: ngưỡng cảnh báo, ngưỡng dừng, ai được dừng mô hình, hành động khi dừng. Số thập phân dùng dấu chấm: `0.10`.

```bash
python3 scripts/kiem_nguong.py
```

## Lab 11 · Sáu tháng vận hành DriverFast (50 phút)

**Bước 1 · Đăng ký và qua cổng (10′).**

```bash
python3 scripts/huan_luyen.py --ten v2 --cau-hinh du-lieu/driverfast-v2.txt
python3 scripts/dang_ky.py dang-ky --ten v2 --phien-ban 2.0 --nguoi NHOM_PT
# thử để nhóm phát triển tự đưa vào vận hành, và đọc cổng trả lời gì
python3 scripts/dang_ky.py chuyen --phien-ban 2.0 --sang VAN_HANH --nguoi-duyet NHOM_PT --bang-chung "EV-KD"
# rồi đi đúng đường: nhóm tự chọn người duyệt, bằng chứng và viết ghi chú
python3 scripts/dang_ky.py chuyen --phien-ban 2.0 --sang KIEM_DINH --nguoi-duyet ... --bang-chung "...;...;..." --ghi-chu "..."
python3 scripts/dang_ky.py chuyen --phien-ban 2.0 --sang VAN_HANH  --nguoi-duyet ... --bang-chung "...;...;..." --ghi-chu "..."
python3 scripts/dang_ky.py xem
```

Điền mục 1 của `ngay-11/bao-cao-vong-doi.md`.

**Bước 2 · Đọc sáu tháng giám sát (8′).**

```bash
python3 scripts/theo_doi.py
```

Đọc `ket-qua/theo-doi.md`. Điền dòng thứ tư của `nguong.csv` (`LECH_TY_LE_DUYET`: 0.08 nghĩa là lệch 8 điểm phần trăm so với lúc kiểm định), rồi:

```bash
python3 scripts/ap_nguong.py
```

**Bước 3 · Nhật ký giám sát (12′).** Với mỗi tháng trong `ngay-11/nhat-ky-giam-sat.csv`: `muc` chép từ dòng “Mức nặng nhất” của `ket-qua/canh-bao.md`; `loai`, `hanh_dong`, `nguoi_quyet` là phán đoán của nhóm; `ghi_chu` nêu con số và, nếu có, mã `TD-..` trong `du-lieu/nhat-ky-thay-doi.csv`. Điền mục 2 của báo cáo.

**Bước 4 · Điều tra tháng 6 (8′).**

```bash
python3 scripts/tai_hien.py --thang T5
python3 scripts/tai_hien.py --thang T6
python3 scripts/tai_hien.py --quyet-dinh Q.....   # một ví dụ script in ra
```

Điền mục 3.

**Bước 5 · Giám sát của con người và đề xuất (8′).** Mục 4 và mục 5. Tỷ lệ đảo đề xuất lấy từ `ket-qua/theo-doi.md`.

```bash
python3 scripts/kiem_vong_doi.py
```

**Bước 6 · Ghi chép và tự kiểm (4′).** `ngay-11/lab-11.md`, rồi `python3 -m labkit`.

## Capstone (35 phút)

1. Điền tám dòng của `capstone/khung-ai/ma-tran-kiem-soat.csv`.
2. Điền mục “Vòng đời mô hình” trong `capstone/van-hanh/charter-v0.md`.
3. `python3 -m labkit --capstone`, đẩy lên fork cả thư mục `ket-qua/`.
