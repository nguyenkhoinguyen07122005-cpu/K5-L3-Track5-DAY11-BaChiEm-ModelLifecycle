#!/usr/bin/env python3
"""Áp ngưỡng của nhóm (ngay-11/nguong.csv) lên sáu tháng giám sát (ket-qua/theo-doi.csv).

Cách dùng: python3 scripts/ap_nguong.py
Ghi ket-qua/canh-bao.md: mỗi tháng, mỗi chỉ số ở mức BINH_THUONG, CANH_BAO hay DUNG, và mức nặng nhất của tháng.

Chiều của từng chỉ số:
  PSI_DAU_VAO       PSI lớn nhất trong các đặc trưng; càng cao càng xấu
  TY_LE_KHOP        phần quyết định cuối trùng đề xuất của mô hình; càng thấp càng xấu
  DI_GIOI_TINH      tỷ số tỷ lệ duyệt nữ/nam; càng thấp càng xấu
  LECH_TY_LE_DUYET  độ lệch tỷ lệ duyệt so với lúc kiểm định (0.08 = 8 điểm phần trăm); càng cao càng xấu"""
import csv
import sys

from _mo_hinh import GOC, KET_QUA, utf8

CHIEU = {"PSI_DAU_VAO": ("psi_dau_vao", +1), "TY_LE_KHOP": ("ty_le_khop", -1), "DI_GIOI_TINH": ("di_gioi_tinh", -1), "LECH_TY_LE_DUYET": ("lech_duyet", +1)}
MUC = ["BINH_THUONG", "CANH_BAO", "DUNG"]


def so(s):
    try:
        return float((s or "").replace(",", "."))
    except ValueError:
        return None


def doc_nguong():
    """Trả về ({chỉ số: (cảnh báo, dừng)}, danh sách lỗi). Bỏ qua dòng chưa điền."""
    out, loi = {}, []
    p = GOC / "ngay-11" / "nguong.csv"
    with open(p, encoding="utf-8-sig", newline="") as f:
        for r in csv.DictReader(f):
            cs = (r.get("chi_so") or "").strip()
            if cs not in CHIEU:
                loi.append(f"chỉ số “{cs}” không hợp lệ")
                continue
            cb, d = so(r.get("canh_bao")), so(r.get("dung"))
            if cb is None or d is None:
                continue
            if (d - cb) * CHIEU[cs][1] <= 0:
                loi.append(f"{cs}: ngưỡng dừng phải {'cao' if CHIEU[cs][1] > 0 else 'thấp'} hơn ngưỡng cảnh báo")
                continue
            out[cs] = (cb, d)
    return out, loi


def muc(cs, v, cb, d):
    ch = CHIEU[cs][1]
    return "DUNG" if (v - d) * ch >= 0 else "CANH_BAO" if (v - cb) * ch >= 0 else "BINH_THUONG"


def ap():
    """Trả về (nguong, {tháng: {chỉ số: mức, '_nang': mức nặng nhất, '_gay': [chỉ số gây ra]}}, lỗi)."""
    p = KET_QUA / "theo-doi.csv"
    if not p.is_file():
        raise SystemExit("✗ chưa có ket-qua/theo-doi.csv: chạy python3 scripts/theo_doi.py trước")
    ng, loi = doc_nguong()
    kq = {}
    with open(p, encoding="utf-8", newline="") as f:
        for r in csv.DictReader(f):
            m = {cs: muc(cs, float(r[CHIEU[cs][0]]), *ng[cs]) for cs in ng}
            nang = max(m.values(), key=MUC.index) if m else "BINH_THUONG"
            m["_nang"], m["_gay"] = nang, [cs for cs in ng if m[cs] == nang and nang != "BINH_THUONG"]
            m["_gia_tri"] = {cs: float(r[CHIEU[cs][0]]) for cs in CHIEU}
            kq[r["thang"]] = m
    return ng, kq, loi


def main():
    utf8()
    ng, kq, loi = ap()
    for x in loi:
        print("✗ " + x)
    if not ng:
        print("✗ ngay-11/nguong.csv chưa có dòng nào điền đủ canh_bao và dung")
        return 1
    T = list(kq)
    L = ["# Cảnh báo theo ngưỡng của nhóm", "", "> Do `scripts/ap_nguong.py` ghi từ `ngay-11/nguong.csv` và `ket-qua/theo-doi.csv`.", "",
         "| Chỉ số | Cảnh báo | Dừng | " + " | ".join(T) + " |", "|---|---|---|" + "---|" * len(T)]
    for cs in CHIEU:
        if cs in ng:
            L.append(f"| {cs} | {ng[cs][0]:.2f} | {ng[cs][1]:.2f} | " + " | ".join(f"{kq[t]['_gia_tri'][cs]:.2f} {kq[t][cs]}" for t in T) + " |")
        else:
            L.append(f"| {cs} | chưa đặt | chưa đặt | " + " | ".join(f"{kq[t]['_gia_tri'][cs]:.2f}" for t in T) + " |")
    L.append("| **Mức nặng nhất** | | | " + " | ".join("**" + kq[t]["_nang"] + "**" for t in T) + " |")
    (KET_QUA / "canh-bao.md").write_text("\n".join(L) + "\n", encoding="utf-8")
    print("\n".join(L[4:]))
    print("\nĐã ghi ket-qua/canh-bao.md. Ngưỡng chỉ bật đèn; ai làm gì khi đèn bật là việc nhóm ghi ở ngay-11/nhat-ky-giam-sat.csv.")
    return 1 if loi else 0


if __name__ == "__main__":
    sys.exit(main())
