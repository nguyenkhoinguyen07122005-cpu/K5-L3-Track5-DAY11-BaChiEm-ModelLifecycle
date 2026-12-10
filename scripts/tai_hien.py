#!/usr/bin/env python3
"""Tái hiện quyết định từ vết kiểm toán: sổ đăng ký mô hình + nhật ký quyết định + nhật ký thay đổi.

Cách dùng:
  python3 scripts/tai_hien.py --quyet-dinh Q00801     tái hiện một quyết định
  python3 scripts/tai_hien.py --thang T6              soát cả một tháng

Với mỗi quyết định, script kiểm bốn điều:
  1. phiên bản ghi trong nhật ký có trong sổ đăng ký và từng được duyệt vào vận hành không
  2. mô hình đang lưu có đúng mã băm đã đăng ký không
  3. tính lại điểm từ giá trị đầu vào trong nhật ký có ra đúng điểm đã ghi không
  4. ngưỡng đã dùng có phải ngưỡng được duyệt không, và nếu khác thì có dòng nào trong nhật ký thay đổi cho phép không"""
import argparse
import csv
import json
import sys

from _mo_hinh import GOC, KET_QUA, diem, utf8
from dang_ky import bam_mo_hinh, doc_so


def nap():
    so = doc_so()
    if not so["mo_hinh"]:
        raise SystemExit("✗ sổ đăng ký còn trống: chạy bước 1 của Lab trước")
    with open(GOC / "du-lieu" / "nhat-ky-van-hanh.csv", encoding="utf-8-sig", newline="") as f:
        nk = list(csv.DictReader(f))
    with open(GOC / "du-lieu" / "nhat-ky-thay-doi.csv", encoding="utf-8-sig", newline="") as f:
        td = list(csv.DictReader(f))
    return so, nk, td


def soat(r, so, td, mo_hinh):
    """Trả về danh sách (đạt?, câu) cho một dòng nhật ký."""
    kq = []
    m = so["mo_hinh"].get(r["phien_ban"])
    if not m:
        return [(False, f"phiên bản {r['phien_ban']} không có trong sổ đăng ký")], None
    da_duyet = any(h["viec"].endswith("->VAN_HANH") and h["ket_qua"] == "DUYET" for h in m["lich_su"])
    kq.append((da_duyet, f"phiên bản {r['phien_ban']} " + ("đã được duyệt vào vận hành" if da_duyet else "chưa từng được duyệt vào vận hành")))
    mh = mo_hinh.get(m["ten"])
    if mh is None:
        p = KET_QUA / f"{m['ten']}-mo-hinh.json"
        mh = mo_hinh[m["ten"]] = json.loads(p.read_text(encoding="utf-8")) if p.is_file() else False
    if not mh:
        kq.append((False, "không còn file mô hình để tính lại"))
        return kq, None
    dung_bam = bam_mo_hinh(mh) == m["bam"]["mo_hinh"]
    kq.append((dung_bam, "mô hình đang lưu " + ("khớp" if dung_bam else "KHÔNG khớp") + f" mã băm đã đăng ký ({m['bam']['mo_hinh'][:8]})"))
    d = diem(mh, r)
    khop = abs(d - float(r["diem"])) <= 0.0006
    kq.append((khop, f"tính lại điểm: {d:.4f}; nhật ký ghi {r['diem']}" + ("" if khop else " · KHÔNG tái hiện được")))
    ng, duyet = float(r["nguong"]), m["nguong"]
    if abs(ng - duyet) < 1e-9:
        kq.append((True, f"ngưỡng đã dùng {ng:.2f} là ngưỡng được duyệt"))
    else:
        phep = [x["ma"] for x in td if x["loai"] == "NGUONG" and x["thang"] <= r["thang"]]
        kq.append((bool(phep), f"ngưỡng đã dùng {ng:.2f} khác ngưỡng được duyệt {duyet:.2f}; "
                   + (f"nhật ký thay đổi có {', '.join(phep)}" if phep else "nhật ký thay đổi KHÔNG có dòng nào về ngưỡng")))
    return kq, (duyet, d)


def main():
    utf8()
    ap = argparse.ArgumentParser()
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--quyet-dinh")
    g.add_argument("--thang")
    a = ap.parse_args()
    so, nk, td = nap()
    mo_hinh = {}
    if a.quyet_dinh:
        r = next((x for x in nk if x["ma_quyet_dinh"] == a.quyet_dinh), None)
        if not r:
            raise SystemExit(f"✗ không có quyết định {a.quyet_dinh} trong nhật ký")
        print(f"Quyết định {r['ma_quyet_dinh']} · tháng {r['thang']} · hồ sơ {r['ma_ho_so']}")
        print(f"  đầu vào lúc đó: điểm bài kiểm tra {r['diem_bai_test']}, vi phạm {r['so_vi_pham']}, kinh nghiệm {r['nam_kinh_nghiem'] or 'không khai'}, {r['loai_xe']}")
        print(f"  mô hình đề xuất {r['de_xuat']} (điểm {r['diem']}, ngưỡng {r['nguong']}); nhân viên quyết định cuối: {r['quyet_dinh_cuoi']}")
        kq, them = soat(r, so, td, mo_hinh)
        for ok, cau in kq:
            print(("  ✓ " if ok else "  ✗ ") + cau)
        if them and float(r["nguong"]) != them[0]:
            print(f"  → với ngưỡng được duyệt {them[0]:.2f}, đề xuất sẽ là {'DUYET' if float(r['diem']) >= them[0] else 'TU_CHOI'}")
        print("\nTái hiện được và hợp lệ." if all(ok for ok, _ in kq) else "\nCó điểm không hợp lệ: xem các dòng ✗.")
        return 0
    rows = [x for x in nk if x["thang"] == a.thang]
    if not rows:
        raise SystemExit(f"✗ không có tháng {a.thang} trong nhật ký (T1 đến T6)")
    loi, doi = {}, []
    for r in rows:
        kq, them = soat(r, so, td, mo_hinh)
        for ok, cau in kq:
            if not ok:
                khoa = cau.split(";")[0] if "ngưỡng" in cau else cau.split(":")[0]
                loi[khoa] = loi.get(khoa, 0) + 1
        if them and (float(r["diem"]) >= them[0]) != (r["de_xuat"] == "DUYET"):
            doi.append(r)
    print(f"Tháng {a.thang}: {len(rows)} quyết định · phiên bản {', '.join(sorted({r['phien_ban'] for r in rows}))} · ngưỡng trong nhật ký {', '.join(sorted({r['nguong'] for r in rows}))}")
    print("Thay đổi được ghi trong tháng: " + ("; ".join(f"{x['ma']} ({x['loai']}) {x['noi_dung']}" for x in td if x["thang"] == a.thang) or "không có"))
    if not loi:
        print("✓ mọi quyết định tái hiện được và dùng đúng phiên bản, ngưỡng đã duyệt")
    for k, n in loi.items():
        print(f"✗ {n} quyết định: {k}")
    if doi:
        nu = [r for r in doi if r["gioi_tinh"] == "Nữ"]
        print(f"→ {len(doi)} hồ sơ bị đề xuất khác đi so với ngưỡng được duyệt ({len(nu)} nữ, {len(doi) - len(nu)} nam); "
              f"trong đó nhân viên vẫn duyệt {sum(r['quyet_dinh_cuoi'] == 'DUYET' for r in doi)} hồ sơ.")
        print("  ví dụ: " + ", ".join(r["ma_quyet_dinh"] for r in doi[:3]))
    return 0


if __name__ == "__main__":
    sys.exit(main())
