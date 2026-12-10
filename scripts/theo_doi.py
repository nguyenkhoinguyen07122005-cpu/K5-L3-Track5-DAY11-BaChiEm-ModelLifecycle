#!/usr/bin/env python3
"""Báo cáo giám sát DriverFast sau triển khai: so từng tháng vận hành với dữ liệu lúc kiểm định.

Cách dùng: python3 scripts/theo_doi.py
Đọc du-lieu/nhat-ky-van-hanh.csv (sáu tháng, mỗi dòng một quyết định) và du-lieu/ho-so-huan-luyen.csv (mốc so sánh).
Ghi ket-qua/theo-doi.md (để đọc) và ket-qua/theo-doi.csv (để scripts/ap_nguong.py dùng).

Bốn nhóm chỉ số:
  PSI           chỉ số ổn định dân số của từng đặc trưng đầu vào so với lúc kiểm định (trôi dữ liệu)
  Tỷ lệ khớp    phần quyết định cuối của nhân viên trùng với đề xuất của mô hình (hiệu năng; 1 − khớp = tỷ lệ đảo)
  DI giới tính  tỷ lệ được mô hình đề xuất duyệt của nhóm thấp chia cho nhóm cao (công bằng)
  Tỷ lệ duyệt   phần hồ sơ mô hình đề xuất duyệt, độ lệch so với lúc kiểm định, và ngưỡng ghi trong nhật ký"""
import csv
import math
from collections import Counter

import json

from _mo_hinh import GOC, KET_QUA, doc_ho_so, utf8

NHAT_KY = GOC / "du-lieu" / "nhat-ky-van-hanh.csv"
DAC_TRUNG = ["diem_bai_test", "so_vi_pham", "nam_kinh_nghiem", "loai_xe"]
TEN = {"diem_bai_test": "Điểm bài kiểm tra", "so_vi_pham": "Số lần vi phạm", "nam_kinh_nghiem": "Số năm kinh nghiệm", "loai_xe": "Loại xe"}


def khoang(c, v):
    """Xếp một giá trị vào khoảng cố định để tính PSI."""
    if c == "diem_bai_test":
        x = int(v)
        return "<60" if x < 60 else "60-69" if x < 70 else "70-79" if x < 80 else "80-89" if x < 90 else "90+"
    if c == "so_vi_pham":
        return v if int(v) < 3 else "3+"
    if c == "nam_kinh_nghiem":
        if not v:
            return "trống"
        x = int(v)
        return "0-2" if x <= 2 else "3-5" if x <= 5 else "6-10" if x <= 10 else "11+"
    return v


def psi(goc, moi, c):
    """PSI = tổng (tỷ lệ mới − tỷ lệ gốc) × ln(tỷ lệ mới / tỷ lệ gốc) trên các khoảng."""
    a, b = Counter(khoang(c, r[c]) for r in goc), Counter(khoang(c, r[c]) for r in moi)
    s = 0.0
    for k in set(a) | set(b):
        e = max(a[k] / len(goc), 0.001)
        o = max(b[k] / len(moi), 0.001)
        s += (o - e) * math.log(o / e)
    return s


def doc_nhat_ky():
    with open(NHAT_KY, encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def do_thang(goc, rows):
    """Chỉ số của một tháng. rows: các dòng nhật ký của tháng đó."""
    n = len(rows)
    duyet = [r for r in rows if r["de_xuat"] == "DUYET"]
    m = {"n": n, "nguong": "/".join(sorted({r["nguong"] for r in rows})), "phien_ban": "/".join(sorted({r["phien_ban"] for r in rows})),
         "ty_le_duyet": len(duyet) / n, "ty_le_khop": sum(r["de_xuat"] == r["quyet_dinh_cuoi"] for r in rows) / n}
    for c in DAC_TRUNG:
        m["psi_" + c] = psi(goc, rows, c)
    m["psi_dau_vao"] = max(m["psi_" + c] for c in DAC_TRUNG)
    tl = {}
    for g in ("Nam", "Nữ"):
        v = [r for r in rows if r["gioi_tinh"] == g]
        tl[g] = sum(r["de_xuat"] == "DUYET" for r in v) / len(v)
        m["n_" + g] = len(v)
        m["moi_" + g] = sum(bool(r["nam_kinh_nghiem"]) and int(r["nam_kinh_nghiem"]) <= 2 for r in v) / len(v)
    m["duyet_nam"], m["duyet_nu"] = tl["Nam"], tl["Nữ"]
    m["di_gioi_tinh"] = min(tl.values()) / max(tl.values())
    return m


def moc():
    """Mốc lúc kiểm định, lấy từ mô hình v2 nhóm đã huấn luyện ở bước 1."""
    p = KET_QUA / "v2-mo-hinh.json"
    if not p.is_file():
        raise SystemExit("✗ chưa có ket-qua/v2-mo-hinh.json: chạy bước 1 của Lab (huan_luyen.py --ten v2) trước")
    mh = json.loads(p.read_text(encoding="utf-8"))
    return {"do_chinh_xac": mh["do_chinh_xac"], "ty_le_duyet": mh["ty_le_duyet"]}


def tat_ca():
    goc = doc_ho_so()
    nk = doc_nhat_ky()
    thang = sorted({r["thang"] for r in nk})
    return {t: do_thang(goc, [r for r in nk if r["thang"] == t]) for t in thang}


def main():
    utf8()
    mc = moc()
    kq = tat_ca()
    T = list(kq)
    for t in T:
        kq[t]["lech_duyet"] = abs(kq[t]["ty_le_duyet"] - mc["ty_le_duyet"])
    f = lambda x: f"{x:.2f}"  # noqa: E731
    L = ["# Giám sát DriverFast v2 · sáu tháng sau triển khai", "",
         "> Do `scripts/theo_doi.py` ghi. Mốc so sánh của PSI là 977 hồ sơ lúc kiểm định (Ngày 10).",
         f"> Lúc kiểm định: khớp với quyết định của nhân viên {mc['do_chinh_xac']:.2f}, tỷ lệ duyệt {mc['ty_le_duyet']:.2f}, DI giới tính 0.91.", "",
         "## 1. Trôi dữ liệu đầu vào (PSI)", "", "| Đặc trưng | " + " | ".join(T) + " |", "|---|" + "---|" * len(T)]
    for c in DAC_TRUNG:
        L.append(f"| {TEN[c]} | " + " | ".join(f(kq[t]["psi_" + c]) for t in T) + " |")
    L.append("| **PSI lớn nhất** | " + " | ".join("**" + f(kq[t]["psi_dau_vao"]) + "**" for t in T) + " |")
    L += ["", "Cách đọc thường dùng: dưới 0.10 ổn định; 0.10–0.25 thay đổi vừa, nên xem; trên 0.25 thay đổi lớn. Đây là kinh nghiệm, không phải luật.", "",
          "## 2. Hiệu năng và đầu ra", "", "| Chỉ số | " + " | ".join(T) + " |", "|---|" + "---|" * len(T),
          "| Số quyết định | " + " | ".join(str(kq[t]["n"]) for t in T) + " |",
          "| Phiên bản mô hình ghi trong nhật ký | " + " | ".join(kq[t]["phien_ban"] for t in T) + " |",
          "| Ngưỡng ghi trong nhật ký | " + " | ".join(kq[t]["nguong"] for t in T) + " |",
          "| Tỷ lệ mô hình đề xuất duyệt | " + " | ".join(f(kq[t]["ty_le_duyet"]) for t in T) + " |",
          "| Lệch tỷ lệ duyệt so với lúc kiểm định | " + " | ".join(f(kq[t]["lech_duyet"]) for t in T) + " |",
          "| Tỷ lệ khớp với quyết định cuối của nhân viên | " + " | ".join(f(kq[t]["ty_le_khop"]) for t in T) + " |",
          "| Tỷ lệ nhân viên đảo đề xuất | " + " | ".join(f(1 - kq[t]["ty_le_khop"]) for t in T) + " |", "",
          "## 3. Công bằng theo giới", "", "| Chỉ số | " + " | ".join(T) + " |", "|---|" + "---|" * len(T),
          "| Số ứng viên nữ | " + " | ".join(str(kq[t]["n_Nữ"]) for t in T) + " |",
          "| Tỷ lệ đề xuất duyệt, nam | " + " | ".join(f(kq[t]["duyet_nam"]) for t in T) + " |",
          "| Tỷ lệ đề xuất duyệt, nữ | " + " | ".join(f(kq[t]["duyet_nu"]) for t in T) + " |",
          "| **DI giới tính** | " + " | ".join("**" + f(kq[t]["di_gioi_tinh"]) + "**" for t in T) + " |",
          "| Phần ứng viên có từ 2 năm kinh nghiệm trở xuống, nam | " + " | ".join(f(kq[t]["moi_Nam"]) for t in T) + " |",
          "| Phần ứng viên có từ 2 năm kinh nghiệm trở xuống, nữ | " + " | ".join(f(kq[t]["moi_Nữ"]) for t in T) + " |", "",
          "Tiếp: điền `ngay-11/nguong.csv` rồi chạy `python3 scripts/ap_nguong.py`."]
    KET_QUA.mkdir(exist_ok=True)
    (KET_QUA / "theo-doi.md").write_text("\n".join(L) + "\n", encoding="utf-8")
    cot = ["thang", "n", "phien_ban", "nguong", "psi_dau_vao", "ty_le_khop", "di_gioi_tinh", "ty_le_duyet", "lech_duyet"] + ["psi_" + c for c in DAC_TRUNG]
    with open(KET_QUA / "theo-doi.csv", "w", encoding="utf-8", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(cot)
        for t in T:
            w.writerow([t] + [kq[t][c] if isinstance(kq[t][c], (str, int)) else f"{kq[t][c]:.4f}" for c in cot[1:]])
    print("\n".join(L[5:]))
    print("\nĐã ghi ket-qua/theo-doi.md và ket-qua/theo-doi.csv")


if __name__ == "__main__":
    main()
