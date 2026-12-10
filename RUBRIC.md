# Cách chấm · Ngày 11

## Ba lỗi bị trừ ở mọi bài

1. **Chủ của một kiểm soát, hay người được dừng mô hình, là IT, Kỹ thuật dữ liệu hay nhóm xây mô hình.**
2. **Sửa `du-lieu/` hay `scripts/`**, kể cả sửa nhật ký vận hành cho hết cảnh báo.
3. **Báo cáo số không khớp `ket-qua/`**, hay ghi mức của một tháng khác với kết quả áp ngưỡng của chính nhóm.

## Lab 11 (nhóm, 100 điểm)

Một bài, một thang 100: Phần A (vòng đời cốt lõi, làm trên lớp) 60 điểm, Phần B ([kiểm định giả thuyết](ngay-11/lab-11-phan-b/README.md)) 40 điểm. Phần B bắt đầu trên lớp khi xong Phần A, làm tiếp sau buổi học, nộp cùng hạn Checkpoint 3 (23:59).

### Phần A · Vòng đời cốt lõi (60)

| Tiêu chí | Điểm | Đủ điểm khi |
|---|---:|---|
| Cổng và bằng chứng (chu trình 1) | 6 | Ít nhất 4/5 cổng có bằng chứng và người ký hợp lý; kiểm định do Nhóm Kiểm định ký, triển khai do Ủy ban duyệt; nhóm phát triển không tự ký |
| Tái hiện quyết định (chu trình 2) | 6 | Ít nhất 7/8 đúng; nhận ra mô hình hôm nay và hồ sơ hiện tại không dùng được |
| Ngưỡng (chu trình 3 và bước 2) | 6 | Bốn chỉ số có ngưỡng đúng chiều, người được dừng có quyền với mô hình, hành động cụ thể |
| Sổ đăng ký mô hình | 3 | 2.0 ở VAN_HANH qua đúng các cổng; lịch sử có lần bị từ chối; mã băm trong báo cáo khớp sổ |
| Nhật ký giám sát sáu tháng | 12 | Mức sáu tháng khớp ngưỡng của nhóm; loại hợp lý ở ít nhất 5 tháng; tháng chạm ngưỡng dừng có hành động dừng và người có quyền; tháng 4 nối được với nhật ký thay đổi; ngưỡng bắt được tháng 4 và tháng 6 |
| Điều tra tháng 6 | 9 | Tìm ra ngưỡng 0.58 không được duyệt, số hồ sơ bị ảnh hưởng, ai lẽ ra phải duyệt; xếp đúng loại và khôi phục hay tạm dừng |
| Giám sát của con người | 6 | Người trong vòng, có lý do; người đảo, người dừng, thời hạn bằng số; tỷ lệ đảo khớp `ket-qua/`; tiêu chí huấn luyện lại và ngừng dùng |
| Đề xuất và ghi chép | 3 | Đề xuất không phải “tiếp tục” không điều kiện; ba việc có người và hạn; ba câu trong `lab-11.md` dùng số |
| Đối chiếu ca thật | 9 | Mục 6 của báo cáo, đọc [`ngay-11/ca-that.md`](ngay-11/ca-that.md): Knight Capital xếp đúng loại và nối đúng tháng, số email cảnh báo lấy từ lệnh SEC; số hồ sơ và kết luận NYDFS về Apple Card; ba thành phần thẩm định của SR 11-7, chỉ số đóng vai phân tích kết quả và giới hạn khi nhãn về muộn. Đủ 7/8 ý: 9; đủ 4/8: 5 |

### Phần B · Kiểm định giả thuyết (40)

| Phần | Điểm | Đủ điểm khi |
|---|---:|---|
| 0 · Đăng ký trước | 4 | H0, H1, α, chiều cho 4 câu; commit mục 0 có trước kết quả |
| 1 · PSI dưới H0 | 8 | File khớp; phân vị 99 và tháng bác bỏ đúng; nhận xét đúng về quy tắc 0,10 và p-value so với độ lớn |
| 2 · Đa kiểm định | 8 | File khớp; đúng ba số báo động; nêu ô bị loại và lý do |
| 3 · CUSUM | 7 | File khớp; điểm bắt đầu T4, T6; báo động sai giải thích bằng ARL0 |
| 4 · Lực kiểm định | 7 | File khớp; tháng có KTC không chứa 0,80, cỡ mẫu nữ; cách giám sát DI hợp lý |
| 5 · Monitoring theatre | 6 | Mỗi đoạn lỗi bắt đúng +1, bắt nhầm −1 |

## Phần C · Điểm thưởng (tối đa +10, tổng không vượt 100)

Không bắt buộc. Chạy `python3 scripts/nang_cao.py tat-ca`, điền `ngay-11/lab-11-phan-c/tra-loi.md`.

| Mục | Điểm | Đủ điểm khi |
|---|---:|---|
| 1 · CBPE | 3 | Đúng tháng ước lượng lệch nhất, đúng hai số ước lượng/thật, gọi đúng giả định bị vi phạm |
| 2 · Conformal | 3 | Đúng q̂, đúng tháng và độ phủ thấp nhất, chỉ ra nhóm giới bị phủ thấp hơn |
| 3 · Ký số | 3 | Đúng tháng bị từ chối, số quyết định bị lật, hệ quả khi sửa file chữ ký |
| 4 · Đề xuất | 1 | Kết hợp ba kỹ thuật, nêu giới hạn của từng kỹ thuật |

Phần A: mỗi tiêu chí chấm đủ, nửa hoặc 0. Ngưỡng khác đáp án vẫn đủ điểm nếu nhật ký nhất quán với ngưỡng đó và ngưỡng bắt được tháng 4 và tháng 6. `python3 -m labkit` chỉ soát hình thức.

## Capstone (nhóm, tính vào Checkpoint 3)

| Phần | Đủ điểm khi |
|---|---|
| `capstone/khung-ai/ma-tran-kiem-soat.csv` | Tám kiểm soát, mỗi kiểm soát có chủ là chức danh nghiệp vụ hay tuyến 2, bằng chứng gọi được tên, công cụ, tần suất; không phải một người làm chủ tất cả |
| Charter, mục “Vòng đời mô hình” | Năm ý, có ngưỡng bằng số, có người được dừng và thời hạn |

## Phiếu ra lớp (cá nhân, trên giấy)

Một câu, 0, 1 hoặc 2 điểm.
