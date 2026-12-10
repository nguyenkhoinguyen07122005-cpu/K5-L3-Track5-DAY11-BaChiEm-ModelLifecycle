#!/usr/bin/env python3
"""Chu trình 1: soát năm cổng phê duyệt (ngay-11/cong-phe-duyet.csv).

Mỗi cổng: một bằng chứng (mã trong du-lieu/bang-chung.csv) và một người ký (mã trong du-lieu/vai-tro.csv).
Cách dùng: python3 scripts/kiem_cong.py"""
import sys

from _chung import CONG, Bao, doc, ma_tu, trong, utf8

GOI_Y = {"G1": {"EV-AIIA", "EV-HS", "EV-TDG", "EV-PC"}, "G2": {"EV-DS", "EV-DPIA"}, "G3": {"EV-KD"},
         "G4": {"EV-GS", "EV-CN"}, "G5": {"EV-RS", "EV-NK"}}


def main():
    utf8()
    b = Bao()
    try:
        ds = {r["cong"]: r for r in doc("ngay-11/cong-phe-duyet.csv")}
    except FileNotFoundError:
        print("✗ thiếu ngay-11/cong-phe-duyet.csv"); return 1
    bc, vt = ma_tu("du-lieu/bang-chung.csv"), ma_tu("du-lieu/vai-tro.csv")
    for c in CONG:
        r = ds.get(c)
        if not r:
            b.x(f"thiếu dòng {c}"); continue
        if any(trong(r.get(k)) for k in ("bang_chung", "nguoi_ky", "ly_do")):
            b.x(f"{c}: còn ô chưa điền"); continue
        e, n = r["bang_chung"], r["nguoi_ky"]
        if e not in bc:
            b.x(f"{c}: bằng chứng “{e}” không có trong du-lieu/bang-chung.csv (ghi một mã, ví dụ EV-KD)"); continue
        if n not in vt:
            b.x(f"{c}: người ký “{n}” không có trong du-lieu/vai-tro.csv"); continue
        if n == "NHOM_PT":
            b.x(f"{c}: nhóm phát triển không tự ký cổng của mô hình mình làm")
        if c == "G3" and n != "KD":
            b.x("G3: kiểm định độc lập do Nhóm Kiểm định (KD) ký")
        if c == "G3" and e != "EV-KD":
            b.x("G3: bằng chứng của cổng kiểm định là báo cáo kiểm định độc lập")
        if c == "G4" and n != "UB_AI":
            b.x("G4: DriverFast là hệ thống cấp 3, đưa vào vận hành do Ủy ban Quản trị AI (UB_AI) duyệt")
        if c != "G3" and n == "KD":
            b.x(f"{c}: Nhóm Kiểm định không phê duyệt, chỉ ký báo cáo kiểm định")
        if c in ("G1", "G2", "G4", "G5") and n in ("KT_NB", "VH"):
            b.w(f"{c}: {vt[n]['chuc_danh']} có phải người quyết định ở cổng này không?")
        if e not in GOI_Y[c]:
            b.w(f"{c}: {e} ({bc[e]['ten']}) có phải bằng chứng quyết định của cổng này không? Cổng này hỏi điều gì?")
        if c == "G4" and e == "EV-KD":
            b.w("G4: báo cáo kiểm định đã dùng ở G3; trước khi cho chạy cần biết sẽ giám sát thế nào")
    return b.ket("cong-phe-duyet.csv")


if __name__ == "__main__":
    sys.exit(main())
