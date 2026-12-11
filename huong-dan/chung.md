# Hướng dẫn · Ngày 11 · nhóm BaChiEm

> Thư mục `huong-dan/` chỉ để nhóm làm theo; xóa trước khi nộp. **Không sửa `du-lieu/` và `scripts/`.** Đọc `du-lieu/tom-tat-vong-doi-mo-hinh.md`.
> Cách làm giống Ngày 10: `git pull` trước khi làm, xong mỗi file chạy script kiểm tới khi hết `✗`, rồi `git add -A; git commit -m "..."; git push`.

Lần đầu (2 chị): Accept lời mời collaborator, rồi

```powershell
cd $HOME\Documents; git clone https://github.com/nguyenkhoinguyen07122005-cpu/K5-L3-Track5-DAY11-BaChiEm-ModelLifecycle.git
```

```powershell
cd $HOME\Documents\K5-L3-Track5-DAY11-BaChiEm-ModelLifecycle; $env:PYTHONUTF8 = "1"; python check_setup.py
```

## Bốn mạch

| Mạch | Người | Việc | Kiểm |
|---:|---|---|---|
| 1 | Nguyên (làm trước) | Chu trình 1 `ngay-11/cong-phe-duyet.csv` · chu trình 2 `tai-hien.csv` · chu trình 3 ba dòng đầu `nguong.csv` | `kiem_cong.py`, `kiem_tai_hien.py`, `kiem_nguong.py` |
| 2 | Nguyên | Phần B: mục 0 đăng ký trước (**commit riêng trước khi chạy script**), rồi `python scripts/kiem_dinh.py tat-ca`, mục 1–5 `lab-11-phan-b/tra-loi.md` | `python -m labkit --phan-b` |
| 3 | Sang (khi rảnh) | Lab 11 Phần A bước 1–6, theo bảng trong `README.md` và `docs/handouts/` | `python -m labkit` |
| 4 | Phương (khi rảnh, sau mạch 1) | `bao-cao-vong-doi.md` **mục 6** (đọc `ngay-11/ca-that.md`) · `capstone/khung-ai/ma-tran-kiem-soat.csv` · Charter mục "Vòng đời mô hình" | `kiem_ma_tran.py`, `python -m labkit --capstone` |

Mạch 3 và 4 làm cùng lúc được (cùng sửa `bao-cao-vong-doi.md` nhưng khác mục: nhớ `git pull` trước khi push).

## Ghi chú cho chị Sang (mạch 3)

- Bước 1 tạo `ket-qua/so-mo-hinh.json`. **Không xóa sổ** để giấu lần bị từ chối; lịch sử phải có một lần bị từ chối.
- Bước 2: dòng thứ tư `LECH_TY_LE_DUYET` trong `nguong.csv` do chị điền (ba dòng đầu Nguyên đã điền).
- Bước 3: mức của từng tháng là kết quả `ap_nguong.py` từ ngưỡng của nhóm, không tự đổi mức.
- Người được dừng mô hình là chức danh nghiệp vụ hay tuyến 2, không phải IT, Data Engineering hay nhóm phát triển.
- Đẩy cả thư mục `ket-qua/`.

## Ghi chú cho chị Phương (mạch 4)

- Ma trận: tám dòng, mỗi dòng chủ là chức danh nghiệp vụ hay tuyến 2, **không một người làm chủ tất cả**; bằng chứng là mã trong `du-lieu/bang-chung.csv` nối bằng `;`.
- Charter: năm ý, có ngưỡng bằng số (lấy từ `ngay-11/nguong.csv`), người được dừng và thời hạn.
- Charter ở đây chép từ fork Ngày 10 lúc mục "Công bằng và minh bạch" còn trống: khi điền xong mục đó ở Ngày 10, chép sang đây và sang fork Ngày 12.
