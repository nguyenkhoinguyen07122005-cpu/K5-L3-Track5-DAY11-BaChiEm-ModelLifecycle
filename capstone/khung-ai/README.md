# Khung quản trị AI của CaseCo

Phần thứ hai của capstone. Bản v1 đã nộp ở Checkpoint 2 (Ngày 10); từ hôm nay nhóm bổ sung cho Checkpoint 3.

| Ngày | File trong thư mục này |
|---|---|
| 7 | `danh-muc-ai.csv`: danh mục hệ thống AI |
| 8 | `xep-loai-rui-ro.csv`: mức rủi ro theo EU AI Act và Luật 134/2025, nghĩa vụ chính |
| 9 | `so-dang-ky-ai.csv`, `chinh-sach-ai.md`, `danh-gia-tac-dong.md` (ở fork Ngày 9, 10 của nhóm) |
| 10 | `model-card.md` (ở fork Ngày 10 của nhóm) |
| 11 | `ma-tran-kiem-soat.csv`: ma trận kiểm soát vòng đời của DriverFast |

`danh-muc-ai.csv` và `xep-loai-rui-ro.csv` ở đây là **bản tham khảo của lớp**. Các file Ngày 9, 10 của nhóm nằm ở fork tương ứng; không cần chép sang hôm nay.

## Ma trận kiểm soát

Tám dòng: năm cổng (G1–G5), giám sát (GS), quản lý thay đổi (TD), huấn luyện lại và ngừng dùng (NG). Mỗi dòng: kiểm soát là gì, **ai là chủ** (chức danh nghiệp vụ hay tuyến 2), bằng chứng (mã trong `du-lieu/bang-chung.csv`, nối bằng `;`), công cụ, tần suất.

```bash
python3 scripts/kiem_ma_tran.py
python3 -m labkit --capstone
```
