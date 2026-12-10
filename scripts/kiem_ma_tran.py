#!/usr/bin/env python3
"""Capstone Ngày 11: soát ma trận kiểm soát vòng đời (capstone/khung-ai/ma-tran-kiem-soat.csv).

Tám dòng: năm cổng, giám sát, quản lý thay đổi, huấn luyện lại và ngừng dùng. Mỗi dòng có kiểm soát, chủ (chức danh
nghiệp vụ hay tuyến 2, không phải bên kỹ thuật), bằng chứng (mã EV-.., nối bằng ;), công cụ và tần suất.
Cách dùng: python3 scripts/kiem_ma_tran.py [ĐƯỜNG_DẪN]"""
import sys

from _chung import Bao, doc, la_custodian, ma_tu, tach, trong, utf8

MA = ["G1", "G2", "G3", "G4", "GS", "G5", "TD", "NG"]


def main():
    utf8()
    b = Bao()
    rel = sys.argv[1] if len(sys.argv) > 1 else "capstone/khung-ai/ma-tran-kiem-soat.csv"
    try:
        ds = {r["ma"]: r for r in doc(rel)}
    except FileNotFoundError:
        print(f"✗ thiếu {rel}"); return 1
    bc = ma_tu("du-lieu/bang-chung.csv")
    chu = set()
    for m in MA:
        r = ds.get(m)
        if not r:
            b.x(f"thiếu dòng {m}"); continue
        if any(trong(r.get(k)) for k in ("kiem_soat", "chu", "bang_chung", "cong_cu", "tan_suat")):
            b.x(f"{m}: còn ô chưa điền"); continue
        if la_custodian(r["chu"]) or "phát triển" in r["chu"].lower():
            b.x(f"{m}: chủ của kiểm soát là “{r['chu']}”: ghi chức danh nghiệp vụ hoặc tuyến 2, không phải bên kỹ thuật hay nhóm xây mô hình")
        chu.add(r["chu"].lower())
        for e in tach(r["bang_chung"]):
            if e not in bc:
                b.x(f"{m}: bằng chứng “{e}” không có trong du-lieu/bang-chung.csv")
        if m == "G3" and "EV-KD" not in tach(r["bang_chung"]):
            b.w("G3: thiếu báo cáo kiểm định độc lập (EV-KD)")
        if m == "G3" and "kiểm định" not in r["chu"].lower():
            b.w("G3: ai ký báo cáo kiểm định độc lập?")
        if m == "GS" and "EV-GS" not in tach(r["bang_chung"]):
            b.w("GS: thiếu kế hoạch giám sát có ngưỡng và hành động (EV-GS)")
        if m in ("GS", "G5") and not any(c.isdigit() for c in r["tan_suat"]) and "hằng" not in r["tan_suat"].lower() and "mỗi" not in r["tan_suat"].lower():
            b.w(f"{m}: tần suất nên là một nhịp cụ thể (hằng tháng, mỗi 12 tháng)")
    if not b.loi and len(chu) == 1:
        b.w("mọi kiểm soát cùng một chủ: ai thách thức người đó? Xem lại phân tách nhiệm vụ")
    return b.ket("ma-tran-kiem-soat.csv")


if __name__ == "__main__":
    sys.exit(main())
