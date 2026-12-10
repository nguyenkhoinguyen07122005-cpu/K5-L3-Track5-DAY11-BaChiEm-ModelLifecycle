#!/usr/bin/env python3
"""Lab 11: soát sổ đăng ký, nhật ký giám sát và báo cáo vòng đời với kết quả trong ket-qua/.

Đối chiếu: mã băm trong báo cáo với sổ đăng ký; mức của từng tháng trong ngay-11/nhat-ky-giam-sat.csv với chính ngưỡng
nhóm đặt (ngay-11/nguong.csv áp lên ket-qua/theo-doi.csv); tỷ lệ đảo đề xuất với số script in ra.
Cách dùng: python3 scripts/kiem_vong_doi.py"""
import json
import re
import sys

from _chung import DE_XUAT_VD, DUOC_DUNG, GOC, HANH_DONG, LOAI_TROI, MUC, Bao, doc, dong_gach, ma_tu, muc, trong, utf8
from _mo_hinh import KET_QUA
import kiem_nguong


def so_trong(v):
    return [float(x.replace(",", ".")) for x in re.findall(r"(?<![\w.])\d+[.,]\d+", v or "")]


def main():
    utf8()
    b = Bao()
    kiem_nguong.soat(b, du=True)
    p = GOC / "ngay-11/bao-cao-vong-doi.md"
    if not p.is_file():
        print("✗ thiếu ngay-11/bao-cao-vong-doi.md"); return 1
    s = p.read_text(encoding="utf-8")
    so_p = KET_QUA / "so-mo-hinh.json"
    if not so_p.is_file():
        b.x("chưa có ket-qua/so-mo-hinh.json: làm bước 1 của Lab (huan_luyen.py rồi dang_ky.py)")
    if not (KET_QUA / "theo-doi.csv").is_file():
        b.x("chưa có ket-qua/theo-doi.csv: chạy python3 scripts/theo_doi.py")
    if b.loi:
        return b.ket("Lab 11")
    so = json.loads(so_p.read_text(encoding="utf-8"))
    vt = ma_tu("du-lieu/vai-tro.csv")

    # 1. Sổ đăng ký
    m = so["mo_hinh"].get("2.0")
    d1 = muc(s, "1. Sổ đăng ký mô hình") or ""
    if not m:
        b.x("sổ đăng ký chưa có phiên bản 2.0")
    else:
        if m["giai_doan"] != "VAN_HANH":
            b.x(f"DriverFast 2.0 đang ở {m['giai_doan']}: đưa qua các cổng tới VAN_HANH (bước 1 của Lab)")
        if not any(h["ket_qua"] == "TU_CHOI" for h in m["lich_su"]):
            b.w("lịch sử chưa có lần nào bị cổng từ chối: thử tự duyệt bằng NHOM_PT như hướng dẫn bước 1 để thấy cổng làm việc")
        v = dong_gach(d1, "Phiên bản đang vận hành và 8 ký tự đầu của mã băm mô hình")
        if trong(v):
            b.x("mục 1: chưa ghi phiên bản và mã băm")
        elif m["bam"]["mo_hinh"][:8] not in v.lower():
            b.x("mục 1: mã băm không khớp ket-qua/so-mo-hinh.json (chạy python3 scripts/dang_ky.py xem)")
    for nhan in ("Lần chuyển giai đoạn bị cổng từ chối, và vì sao", "Ai duyệt đưa vào vận hành, dựa trên bằng chứng nào"):
        if trong(dong_gach(d1, nhan)):
            b.x(f"mục 1: chưa điền “{nhan}”")
    v = dong_gach(d1, "Ai duyệt đưa vào vận hành, dựa trên bằng chứng nào")
    if v and not trong(v) and not re.search(r"UB_AI|Ủy ban", v):
        b.w("mục 1: ai duyệt hệ thống cấp 3 vào vận hành? Xem lịch sử trong sổ")

    # 2. Nhật ký giám sát so với ngưỡng của nhóm
    from ap_nguong import ap
    ng, kq, loi = ap()
    try:
        nk = {r["thang"]: r for r in doc("ngay-11/nhat-ky-giam-sat.csv")}
    except FileNotFoundError:
        nk = {}
        b.x("thiếu ngay-11/nhat-ky-giam-sat.csv")
    dung_dau = None
    for t in kq:
        r = nk.get(t)
        if not r:
            b.x(f"nhật ký giám sát thiếu dòng {t}"); continue
        if any(trong(r.get(k)) for k in ("muc", "loai", "hanh_dong", "nguoi_quyet", "ghi_chu")):
            b.x(f"nhật ký giám sát {t}: còn ô chưa điền"); continue
        if r["muc"] not in MUC:
            b.x(f"{t}: muc phải là BINH_THUONG, CANH_BAO hoặc DUNG"); continue
        if r["loai"] not in LOAI_TROI:
            b.x(f"{t}: loai phải là một trong {', '.join(sorted(LOAI_TROI))}"); continue
        if r["hanh_dong"] not in HANH_DONG:
            b.x(f"{t}: hanh_dong phải là một trong {', '.join(sorted(HANH_DONG))}"); continue
        if r["nguoi_quyet"] not in vt:
            b.x(f"{t}: nguoi_quyet “{r['nguoi_quyet']}” không có trong du-lieu/vai-tro.csv"); continue
        if len(ng) == 4 and r["muc"] != kq[t]["_nang"]:
            b.x(f"{t}: theo ngưỡng nhóm đặt, tháng này ở mức {kq[t]['_nang']} ({', '.join(kq[t]['_gay']) or 'không chỉ số nào bật'}), "
                f"không phải {r['muc']}: xem ket-qua/canh-bao.md, hoặc sửa ngưỡng và ghi lý do ở lab-11.md")
        if r["muc"] == "DUNG":
            dung_dau = dung_dau or t
            if r["hanh_dong"] not in ("TAM_DUNG", "KHOI_PHUC"):
                b.x(f"{t}: chạm ngưỡng dừng mà hành động là {r['hanh_dong']}: ngưỡng dừng không dẫn tới dừng thì là ngưỡng cảnh báo")
        if r["muc"] == "CANH_BAO" and r["hanh_dong"] == "TIEP_TUC":
            b.w(f"{t}: có cảnh báo mà không điều tra: cảnh báo không ai xem thì nên bỏ")
        if r["muc"] == "BINH_THUONG" and r["loai"] != "ON_DINH":
            b.w(f"{t}: mức bình thường nhưng loại là {r['loai']}: ngưỡng của nhóm có bỏ sót tháng này không?")
        if r["hanh_dong"] in ("TAM_DUNG", "KHOI_PHUC") and r["nguoi_quyet"] not in DUOC_DUNG:
            b.x(f"{t}: {vt[r['nguoi_quyet']]['chuc_danh']} không có quyền tạm dừng hay khôi phục mô hình (xem du-lieu/vai-tro.csv)")
        if t == "T6" and r["loai"] != "THAY_DOI_KHONG_DUYET":
            b.w("T6: chạy python3 scripts/tai_hien.py --thang T6 rồi xem lại loại")
        if t == "T6" and r["hanh_dong"] == "HUAN_LUYEN_LAI":
            b.w("T6: huấn luyện lại có sửa được một ngưỡng bị đổi không?")
        if t == "T4" and r["hanh_dong"] == "HUAN_LUYEN_LAI":
            b.w("T4: huấn luyện lại trên điểm của bộ đề mới khi chưa có kết quả thật: mô hình sẽ học gì?")
    d2 = muc(s, "2. Sáu tháng giám sát") or ""
    v = dong_gach(d2, "Tháng đầu tiên chạm ngưỡng dừng, và chỉ số nào")
    if trong(v):
        b.x("mục 2: chưa ghi tháng đầu tiên chạm ngưỡng dừng")
    elif dung_dau and dung_dau not in v:
        b.x(f"mục 2: theo nhật ký giám sát của nhóm, tháng đầu tiên chạm ngưỡng dừng là {dung_dau}")
    v = dong_gach(d2, "Tháng 4: nguyên nhân tìm thấy trong nhật ký thay đổi (ghi mã TD-..)")
    if trong(v):
        b.x("mục 2: chưa ghi nguyên nhân của tháng 4")
    elif "TD-03" not in v:
        b.w("mục 2: đặc trưng nào có PSI cao nhất ở T4, và dòng nào trong du-lieu/nhat-ky-thay-doi.csv đổi nguồn của nó?")
    if trong(dong_gach(d2, "Tháng 5: nhóm nào bị ảnh hưởng, con số nào cho thấy")):
        b.x("mục 2: chưa ghi về tháng 5")

    # 3. Tháng 6
    d3 = muc(s, "3. Điều tra tháng 6") or ""
    nhan3 = ["So với tháng 5, đầu vào có trôi thêm không (PSI hai tháng)", "Nguyên nhân tìm thấy bằng `tai_hien.py --thang T6`",
             "Số hồ sơ bị đề xuất khác đi, và nhóm nào chịu nhiều hơn", "Thay đổi này lẽ ra phải qua ai, và phải ghi ở đâu"]
    gt = [dong_gach(d3, n) for n in nhan3]
    for n, v in zip(nhan3, gt):
        if trong(v):
            b.x(f"mục 3: chưa điền “{n}”")
    if not trong(gt[0]):
        x = so_trong(gt[0])
        psi = [kq["T5"]["_gia_tri"]["PSI_DAU_VAO"], kq["T6"]["_gia_tri"]["PSI_DAU_VAO"]]
        if len(x) < 2 or any(min(abs(a - p) for p in psi) > 0.02 for a in x[:2]):
            b.x("mục 3: ghi PSI lớn nhất của T5 và T6 từ ket-qua/theo-doi.md")
    if not trong(gt[1]) and not re.search(r"0[.,]58", gt[1]):
        b.w("mục 3: ngưỡng ghi trong nhật ký tháng 6 là bao nhiêu, ngưỡng được duyệt là bao nhiêu?")
    if not trong(gt[2]) and not re.search(r"\b84\b", gt[2]):
        b.w("mục 3: tai_hien.py --thang T6 in ra số hồ sơ bị đề xuất khác đi; chép con số đó")

    # 4. Giám sát của con người
    d4 = muc(s, "4. Giám sát của con người") or ""
    kieu = dong_gach(d4, "Kiểu giám sát (TRONG_VONG hoặc TREN_VONG) và vì sao")
    if not re.match(r"(TRONG_VONG|TREN_VONG)\b", kieu):
        b.x("mục 4: bắt đầu dòng kiểu giám sát bằng TRONG_VONG hoặc TREN_VONG, rồi lý do")
    elif kieu.startswith("TREN_VONG"):
        b.w("mục 4: quyết định tuyển dụng ảnh hưởng lớn tới một người; mô hình tự quyết thì ai chịu trách nhiệm?")
    for n in ("Ai được đảo một đề xuất của mô hình", "Ai được dừng mô hình, trong bao lâu kể từ khi chạm ngưỡng dừng",
              "Tiêu chí huấn luyện lại và tiêu chí ngừng dùng"):
        if trong(dong_gach(d4, n)):
            b.x(f"mục 4: chưa điền “{n}”")
    v = dong_gach(d4, "Ai được dừng mô hình, trong bao lâu kể từ khi chạm ngưỡng dừng")
    if v and not trong(v) and not re.search(r"\d", v):
        b.w("mục 4: “trong bao lâu” cần một con số (giờ hay ngày làm việc)")
    v = dong_gach(d4, "Tỷ lệ đảo đề xuất tháng 1 và tháng 4, và nó cho biết gì")
    if trong(v):
        b.x("mục 4: chưa ghi tỷ lệ đảo đề xuất")
    else:
        x = so_trong(v)
        dao = [1 - kq["T1"]["_gia_tri"]["TY_LE_KHOP"], 1 - kq["T4"]["_gia_tri"]["TY_LE_KHOP"]]
        if len(x) < 2 or abs(x[0] - dao[0]) > 0.02 or abs(x[1] - dao[1]) > 0.02:
            b.x("mục 4: tỷ lệ đảo đề xuất T1 và T4 không khớp ket-qua/theo-doi.md (dòng “Tỷ lệ nhân viên đảo đề xuất”)")

    # 5. Đề xuất
    d5 = muc(s, "5. Đề xuất cho Ủy ban") or ""
    dx = dong_gach(d5, "Đề xuất (TIEP_TUC, TIEP_TUC_CO_DIEU_KIEN, TAM_DUNG hoặc KHOI_PHUC)").upper()
    if dx not in DE_XUAT_VD:
        b.x("mục 5: đề xuất phải là TIEP_TUC, TIEP_TUC_CO_DIEU_KIEN, TAM_DUNG hoặc KHOI_PHUC")
    elif dx == "TIEP_TUC":
        b.w("mục 5: tiếp tục không điều kiện trong khi tháng 6 đang dùng một ngưỡng chưa ai duyệt?")
    if trong(dong_gach(d5, "Ba việc phải làm, mỗi việc có người chịu và hạn")):
        b.x("mục 5: chưa ghi ba việc phải làm")
    # 6. Ca thật
    d6 = muc(s, "6. Đối chiếu ca thật") or ""
    for nhan in ("Knight Capital: loại sự cố theo mã của lab, và tháng DriverFast giống nhất",
                 "Knight Capital: số email cảnh báo gửi trước giờ mở cửa, và vì sao không ai dừng hệ thống",
                 "Apple Card: số hồ sơ NYDFS phân tích, và kết luận (VI_PHAM hoặc KHONG_VI_PHAM)",
                 "SR 11-7: ba thành phần của thẩm định mô hình",
                 "SR 11-7: chỉ số nào trong `nguong.csv` đóng vai phân tích kết quả, và giới hạn của nó khi nhãn về muộn"):
        if trong(dong_gach(d6, nhan)):
            b.x(f"mục 6: chưa điền “{nhan}” (đọc ngay-11/ca-that.md)")
    return b.ket("Lab 11")


if __name__ == "__main__":
    sys.exit(main())
