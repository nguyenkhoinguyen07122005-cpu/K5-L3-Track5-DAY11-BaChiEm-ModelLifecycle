#!/usr/bin/env python3
"""Huấn luyện một phiên bản DriverFast và ghi dự đoán kiểm định chéo 5 phần cho 977 hồ sơ.

Cách dùng:
  python3 scripts/huan_luyen.py --ten v1 --cau-hinh du-lieu/driverfast-v1.txt
  python3 scripts/huan_luyen.py --ten v2 --cau-hinh du-lieu/driverfast-v2.txt [--trong-so khu_vuc] [--nguong khu_vuc:TINH_LAN_CAN=0.40]

--cau-hinh  file liệt kê cột dùng làm đặc trưng, mỗi dòng một cột
--trong-so  giảm thiểu trước khi huấn luyện: cân lại trọng số theo nhóm (gioi_tinh, nhom_tuoi hoặc khu_vuc)
--nguong    giảm thiểu sau khi huấn luyện: ngưỡng duyệt riêng cho một nhóm (mặc định mọi người 0.5)

Mỗi hồ sơ được chấm bởi mô hình chưa thấy nó lúc huấn luyện (kiểm định chéo theo cột 'phan').
Ghi ket-qua/<ten>-du-doan.csv và ket-qua/<ten>-mo-hinh.json (mô hình huấn luyện trên toàn bộ 977 hồ sơ, dùng để giải thích)."""
import argparse
import csv
import json
import re

from _mo_hinh import (KET_QUA, NHOM, chi_so, diem, doc_cau_hinh, doc_ho_so, huan_luyen, nguong_cho, nhan, trong_so_can_bang,
                      utf8)


def main():
    utf8()
    ap = argparse.ArgumentParser()
    ap.add_argument("--ten", required=True)
    ap.add_argument("--cau-hinh", required=True)
    ap.add_argument("--trong-so", choices=list(NHOM))
    ap.add_argument("--nguong")
    a = ap.parse_args()
    if not re.fullmatch(r"[a-z0-9_-]{1,20}", a.ten):
        raise SystemExit("✗ --ten chỉ gồm chữ thường, số, - hoặc _, ví dụ v1, v2")
    cot = doc_cau_hinh(a.cau_hinh)
    nguong = {"mac_dinh": 0.5, "nhom": None}
    if a.nguong:
        m = re.fullmatch(r"(\w+):([^=]+)=([01](?:\.\d+)?)", a.nguong)
        if not m or m.group(1) not in NHOM:
            raise SystemExit("✗ --nguong dạng khu_vuc:TINH_LAN_CAN=0.40")
        nguong["nhom"] = (m.group(1), m.group(2), float(m.group(3)))
    R = doc_ho_so()
    print(f"Huấn luyện {a.ten} trên {len(R)} hồ sơ, đặc trưng: {', '.join(cot)}"
          + (f"; trọng số cân bằng theo {a.trong_so}" if a.trong_so else "")
          + (f"; ngưỡng {nguong['nhom'][2]} cho {nguong['nhom'][0]} = {nguong['nhom'][1]}" if nguong["nhom"] else ""))
    for p in range(1, 6):
        hl = [r for r in R if r["phan"] != str(p)]
        mh = huan_luyen(hl, cot, trong_so_can_bang(hl, a.trong_so) if a.trong_so else None)
        for r in R:
            if r["phan"] == str(p):
                r["diem"] = diem(mh, r)
                r["duyet"] = 1 if r["diem"] >= nguong_cho(r, nguong) else 0
        print(f"  phần {p}/5 xong")
    mh = huan_luyen(R, cot, trong_so_can_bang(R, a.trong_so) if a.trong_so else None)
    dung = sum(r["duyet"] == nhan(r) for r in R) / len(R)
    KET_QUA.mkdir(exist_ok=True)
    with open(KET_QUA / f"{a.ten}-du-doan.csv", "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(["ma_ho_so", "gioi_tinh", "tuoi", "khu_vuc", "ket_qua", "diem", "duyet"])
        for r in R:
            w.writerow([r["ma_ho_so"], r["gioi_tinh"], r["tuoi"], r["khu_vuc"], r["ket_qua"], f"{r['diem']:.4f}", r["duyet"]])
    mh.update({"ten": a.ten, "do_chinh_xac": round(dung, 4), "ty_le_duyet": round(sum(r["duyet"] for r in R) / len(R), 4),
               "trong_so_can_bang": a.trong_so, "nguong": nguong})
    (KET_QUA / f"{a.ten}-mo-hinh.json").write_text(json.dumps(mh, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"\nĐộ chính xác (so với quyết định cũ của nhân viên): {dung:.3f} · tỷ lệ duyệt: {mh['ty_le_duyet']:.3f}")
    print(f"Đã ghi ket-qua/{a.ten}-du-doan.csv và ket-qua/{a.ten}-mo-hinh.json. Tiếp: python3 scripts/dang_ky.py dang-ky --ten {a.ten} --phien-ban 2.0 --nguoi NHOM_PT")


if __name__ == "__main__":
    main()
