#!/usr/bin/env python3
"""Chu trình 3: soát ngưỡng giám sát của nhóm (ngay-11/nguong.csv).

Mỗi chỉ số: ngưỡng cảnh báo, ngưỡng dừng, ai có quyền dừng mô hình, hành động khi chạm ngưỡng dừng.
Chu trình 3 điền ba dòng đầu; dòng LECH_TY_LE_DUYET điền ở bước 2 của Lab (thêm --du để bắt buộc cả bốn).
Cách dùng: python3 scripts/kiem_nguong.py [--du]"""
import sys

from _chung import DUOC_DUNG, Bao, doc, ma_tu, trong, utf8
from ap_nguong import CHIEU, so

KHOANG = {"PSI_DAU_VAO": (0.02, 1.0), "TY_LE_KHOP": (0.3, 0.72), "DI_GIOI_TINH": (0.5, 0.95), "LECH_TY_LE_DUYET": (0.02, 0.4)}


def soat(b, du=False):
    try:
        ds = {r["chi_so"]: r for r in doc("ngay-11/nguong.csv")}
    except FileNotFoundError:
        b.x("thiếu ngay-11/nguong.csv"); return
    vt = ma_tu("du-lieu/vai-tro.csv")
    for cs in CHIEU:
        r = ds.get(cs)
        if not r:
            b.x(f"thiếu dòng {cs}"); continue
        o = [r.get(k) for k in ("canh_bao", "dung", "nguoi_dung", "hanh_dong_khi_dung")]
        if all(trong(x) for x in o) and cs == "LECH_TY_LE_DUYET" and not du:
            b.w("LECH_TY_LE_DUYET chưa điền: điền ở bước 2 của Lab"); continue
        if any(trong(x) for x in o):
            b.x(f"{cs}: còn ô chưa điền"); continue
        cb, d = so(o[0]), so(o[1])
        if cb is None or d is None:
            b.x(f"{cs}: canh_bao và dung phải là số, ví dụ 0.10"); continue
        ch = CHIEU[cs][1]
        if (d - cb) * ch <= 0:
            b.x(f"{cs}: chỉ số này càng {'cao' if ch > 0 else 'thấp'} càng xấu, nên ngưỡng dừng phải {'cao' if ch > 0 else 'thấp'} hơn ngưỡng cảnh báo"); continue
        lo, hi = KHOANG[cs]
        if not (lo <= cb <= hi and lo <= d <= hi):
            b.w(f"{cs}: ngưỡng {cb} / {d} nằm ngoài khoảng thường gặp của chỉ số này ({lo} đến {hi}); xem lại đơn vị")
        if cs == "TY_LE_KHOP" and cb >= 0.69:
            b.w("TY_LE_KHOP: lúc kiểm định mô hình khớp 0.69; ngưỡng cảnh báo cao hơn mức đó sẽ kêu ngay từ tháng đầu")
        if cs == "DI_GIOI_TINH" and d < 0.8:
            b.w("DI_GIOI_TINH: ngưỡng dừng dưới 0.8 thấp hơn ngưỡng Nhóm Kiểm định đặt ở Ngày 10")
        ng = [x.strip() for x in o[2].split(";") if x.strip()]
        for n in ng:
            if n not in vt:
                b.x(f"{cs}: “{n}” không có trong du-lieu/vai-tro.csv")
        if ng and all(n in vt for n in ng):
            if not set(ng) & DUOC_DUNG:
                b.x(f"{cs}: người được dừng phải có quyền với mô hình (CHU_HT, RR_AI hoặc UB_AI), không phải {', '.join(ng)}")
            if "NHOM_PT" in ng:
                b.w(f"{cs}: nhóm phát triển báo động được, nhưng quyền dừng thuộc về chủ hệ thống và tuyến 2")
        if len(o[3].split()) < 4:
            b.w(f"{cs}: hành động khi dừng còn chung chung: tạm dừng, khôi phục phiên bản hay ngưỡng nào, báo ai?")


def main():
    utf8()
    b = Bao()
    soat(b, "--du" in sys.argv)
    return b.ket("nguong.csv")


if __name__ == "__main__":
    sys.exit(main())
