#!/usr/bin/env python3
"""Chu trình 2: soát danh sách những thứ cần để tái hiện một quyết định cũ (ngay-11/tai-hien.csv).

Cách dùng: python3 scripts/kiem_tai_hien.py"""
import sys

from _chung import Bao, doc, trong, utf8

HOM_NAY = {"V5": "mô hình hôm nay đã là phiên bản khác", "V6": "hồ sơ hiện tại đã được cập nhật sau ngày đó"}


def main():
    utf8()
    b = Bao()
    try:
        ds = {r["ma"]: r for r in doc("ngay-11/tai-hien.csv")}
    except FileNotFoundError:
        print("✗ thiếu ngay-11/tai-hien.csv"); return 1
    co = 0
    for i in range(1, 9):
        m = f"V{i}"
        r = ds.get(m)
        if not r:
            b.x(f"thiếu dòng {m}"); continue
        if trong(r.get("can")) or trong(r.get("ly_do")):
            b.x(f"{m}: còn ô chưa điền"); continue
        if r["can"] not in ("CO", "KHONG"):
            b.x(f"{m}: cột can phải là CO hoặc KHONG"); continue
        co += r["can"] == "CO"
        if m in HOM_NAY and r["can"] == "CO":
            b.w(f"{m}: {HOM_NAY[m]}; nó có cho biết điều gì về quyết định tám tháng trước không?")
        if len(r["ly_do"].split()) < 4:
            b.w(f"{m}: lý do quá ngắn")
    if not b.loi and co == 8:
        b.w("mọi thứ đều CO: thứ nào mô tả hôm nay chứ không phải ngày ra quyết định?")
    if not b.loi and co < 3:
        b.w("ít hơn ba thứ được chọn: thiếu phiên bản, đầu vào hay ngưỡng thì tái hiện bằng gì?")
    return b.ket("tai-hien.csv")


if __name__ == "__main__":
    sys.exit(main())
