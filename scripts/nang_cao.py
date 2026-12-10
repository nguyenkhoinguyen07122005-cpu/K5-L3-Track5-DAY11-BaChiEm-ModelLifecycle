#!/usr/bin/env python3
"""Phần C · Ba kỹ thuật giám sát mô hình đang dùng trong công nghiệp (chỉ thư viện chuẩn, kết quả tất định).

Cách dùng:
  python3 scripts/nang_cao.py cbpe        ước lượng độ chính xác KHÔNG cần nhãn (CBPE, kiểu NannyML), so với độ chính xác thật
  python3 scripts/nang_cao.py conformal   [--alpha 0.1] dự đoán tuân thủ (split conformal): độ phủ theo tháng, theo giới, số ca chuyển người
  python3 scripts/nang_cao.py ky          ký số cấu hình vận hành lúc qua cổng, kiểm chữ ký và ngưỡng đang chạy từng tháng
  python3 scripts/nang_cao.py tat-ca      chạy cả ba

Tháng T1 là dữ liệu tham chiếu (đã có nhãn). Nhãn ở đây là quyet_dinh_cuoi của con người, tức nhãn thay thế,
không phải kết quả lái xe thật. Mỗi lệnh ghi ket-qua/phan-c-<lenh>.md. Không sửa file này."""
import argparse
import hashlib
import hmac
import json
import math
import os
from collections import defaultdict

from _mo_hinh import GOC, KET_QUA, utf8
from theo_doi import doc_nhat_ky

THAM_CHIEU = "T1"
NGUONG_DUYET = "0.50"  # ngưỡng TD-01 được UB_AI duyệt


def ghi(ten, dong):
    KET_QUA.mkdir(exist_ok=True)
    p = KET_QUA / f"phan-c-{ten}.md"
    p.write_text("\n".join(dong) + "\n", encoding="utf-8")
    print("\n".join(dong))
    print(f"\n→ đã ghi {p.relative_to(GOC)}")


def nhan(r):
    return 1 if r["quyet_dinh_cuoi"] == "DUYET" else 0


def theo_thang(nk):
    M = defaultdict(list)
    for r in nk:
        M[r["thang"]].append(r)
    return sorted(M), M


# ---------- 1. CBPE ----------
def dong_bien(xs, ys):
    """Hồi quy đẳng trương (pool-adjacent-violators). Trả về các khối (x_trái, x_phải, giá trị)."""
    cap = sorted(zip(xs, ys))
    khoi = []  # [tổng y, số phần tử, x_min, x_max]
    for x, y in cap:
        khoi.append([y, 1, x, x])
        while len(khoi) > 1 and khoi[-2][0] / khoi[-2][1] >= khoi[-1][0] / khoi[-1][1]:
            b = khoi.pop()
            a = khoi[-1]
            a[0] += b[0]; a[1] += b[1]; a[3] = b[3]
    return [(k[2], k[3], k[0] / k[1]) for k in khoi]


def hieu_chinh(khoi, x):
    for lo, hi, v in khoi:
        if x <= hi:
            return v
    return khoi[-1][2]


def cbpe():
    T, M = theo_thang(doc_nhat_ky())
    ref = M[THAM_CHIEU]
    khoi = dong_bien([float(r["diem"]) for r in ref], [nhan(r) for r in ref])
    L = ["# Phần C · 1. Ước lượng hiệu năng không cần nhãn (CBPE)", "",
         f"> Hiệu chỉnh xác suất bằng hồi quy đẳng trương trên {THAM_CHIEU} ({len(ref)} hồ sơ có nhãn). "
         "Mỗi hồ sơ đóng góp xác suất mô hình đúng: p nếu đề xuất DUYET, 1 − p nếu TU_CHOI. "
         "Trung bình các xác suất đó là độ chính xác ước lượng, tính được ngay khi có điểm, chưa cần nhãn.", "",
         "| Tháng | Ngưỡng đang chạy | Độ chính xác ước lượng (CBPE) | Độ chính xác thật (khi nhãn về) | Chênh (ước lượng − thật) |",
         "|---|---|---:|---:|---:|"]
    for t in T:
        R = M[t]
        uoc = thuc = 0.0
        for r in R:
            p = hieu_chinh(khoi, float(r["diem"]))
            duyet = r["de_xuat"] == "DUYET"
            uoc += p if duyet else 1 - p
            thuc += 1 if duyet == (nhan(r) == 1) else 0
        uoc, thuc = uoc / len(R), thuc / len(R)
        L.append(f"| {t} | {R[0]['nguong']} | {uoc:.3f} | {thuc:.3f} | {uoc - thuc:+.3f} |")
    L += ["", "Đọc bảng: CBPE chỉ đúng khi quan hệ giữa điểm và nhãn không đổi so với tham chiếu (không trôi khái niệm) "
          "và dữ liệu mới không rơi vào vùng mô hình chưa thấy. Tháng nào chênh lớn là tháng giả định đó bị vi phạm."]
    ghi("cbpe", L)


# ---------- 2. Conformal ----------
def diem_khong_phu_hop(r, y):
    p = float(r["diem"])
    return 1 - (p if y == 1 else 1 - p)


def conformal(alpha):
    T, M = theo_thang(doc_nhat_ky())
    ref = M[THAM_CHIEU]
    s = sorted(diem_khong_phu_hop(r, nhan(r)) for r in ref)
    n = len(s)
    k = math.ceil((n + 1) * (1 - alpha))
    q = s[min(k, n) - 1]
    L = ["# Phần C · 2. Dự đoán tuân thủ (split conformal)", "",
         f"> Hiệu chuẩn trên {THAM_CHIEU}, n = {n}, α = {alpha}. Điểm không phù hợp s = 1 − p(nhãn đúng). "
         f"q̂ = giá trị thứ ⌈(n+1)(1−α)⌉ = {k} của s đã sắp xếp = **{q:.4f}**.",
         "> Tập dự đoán của một hồ sơ = mọi nhãn có s ≤ q̂. Tập {DUYET, TU_CHOI} nghĩa là mô hình không đủ chắc: chuyển người xét.",
         f"> Bảo đảm lý thuyết: độ phủ ≥ {1 - alpha:.2f} NẾU dữ liệu mới hoán đổi được (exchangeable) với dữ liệu hiệu chuẩn.", "",
         "| Tháng | Độ phủ | Số ca tập hai nhãn (chuyển người) | Số ca tập rỗng | Độ phủ Nam | Độ phủ Nữ |",
         "|---|---:|---:|---:|---:|---:|"]
    for t in T:
        R = M[t]
        phu = hai = rong = 0
        g = defaultdict(lambda: [0, 0])
        for r in R:
            tap = [y for y in (1, 0) if diem_khong_phu_hop(r, y) <= q]
            dung = nhan(r) in tap
            phu += dung
            hai += len(tap) == 2
            rong += len(tap) == 0
            g[r["gioi_tinh"]][0] += dung
            g[r["gioi_tinh"]][1] += 1
        gt = {k_: v[0] / v[1] for k_, v in g.items()}
        L.append(f"| {t} | {phu / len(R):.3f} | {hai} | {rong} | {gt.get('Nam', float('nan')):.3f} | {gt.get('Nữ', float('nan')):.3f} |")
    L += ["", "Đọc bảng: độ phủ tháng nào rơi rõ dưới 1 − α là tháng dữ liệu không còn hoán đổi được với tham chiếu. "
          "Độ phủ chỉ đo được khi nhãn về; số ca chuyển người thì biết ngay lúc ra quyết định."]
    ghi("conformal", L)


# ---------- 3. Ký số cấu hình ----------
FILE_KY = ["ket-qua/v2-mo-hinh.json", "du-lieu/driverfast-v2.txt"]


def bam_file(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def khoa():
    k = os.environ.get("KHOA_KY_LAB11")
    if k:
        return k.encode(), False
    return b"khoa-minh-hoa-lab11-KHONG-dung-that", True


def tuyen_bo(cau_hinh):
    """Tuyên bố kiểu in-toto Statement v1: danh sách file + digest, kèm cấu hình vận hành được duyệt."""
    chu_the = []
    for rel in FILE_KY:
        p = GOC / rel
        if not p.is_file():
            raise SystemExit(f"✗ thiếu {rel}: chạy python3 scripts/huan_luyen.py --ten v2 --cau-hinh du-lieu/driverfast-v2.txt trước")
        chu_the.append({"name": rel, "digest": {"sha256": bam_file(p)}})
    return {"_type": "https://in-toto.io/Statement/v1", "subject": chu_the,
            "predicateType": "https://model_signing/signature/v1.0",
            "predicate": {"cau_hinh_van_hanh": cau_hinh, "nguoi_duyet": "UB_AI", "cong": "VAN_HANH"}}


def ma_hoa_chuan(obj):
    return json.dumps(obj, ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode()


def ky():
    k, minh_hoa = khoa()
    p_ky = KET_QUA / "chu-ky-van-hanh.json"
    if not p_ky.is_file():
        tb = tuyen_bo({"nguong_duyet": NGUONG_DUYET, "dac_trung": "du-lieu/driverfast-v2.txt"})
        sig = hmac.new(k, ma_hoa_chuan(tb), hashlib.sha256).hexdigest()
        p_ky.write_text(json.dumps({"statement": tb, "hmac_sha256": sig}, ensure_ascii=False, indent=1), encoding="utf-8")
        print(f"Đã ký và ghi {p_ky.relative_to(GOC)} (lúc qua cổng VAN_HANH).")
    goi = json.loads(p_ky.read_text(encoding="utf-8"))
    tb = goi["statement"]
    L = ["# Phần C · 3. Ký số cấu hình vận hành", "",
         "> Mô phỏng OpenSSF Model Signing (OMS): một tuyên bố in-toto liệt kê đường dẫn + SHA-256 của từng file mô hình, "
         "kèm cấu hình vận hành được duyệt, rồi ký. Lab dùng HMAC-SHA256 với khóa bí mật chung; "
         "OMS thật dùng Sigstore (chứng thư ngắn hạn Fulcio + nhật ký minh bạch Rekor) hoặc khóa bất đối xứng.", ""]
    if minh_hoa:
        L.append("> ⚠ Đang dùng khóa minh họa vì chưa đặt biến môi trường KHOA_KY_LAB11. Khóa thật không bao giờ nằm trong mã nguồn.\n")
    ok_sig = hmac.compare_digest(hmac.new(k, ma_hoa_chuan(tb), hashlib.sha256).hexdigest(), goi["hmac_sha256"])
    L.append(f"- Chữ ký trên tuyên bố: {'HỢP LỆ' if ok_sig else 'SAI (tuyên bố bị sửa sau khi ký, hoặc sai khóa)'}")
    for c in tb["subject"]:
        p = GOC / c["name"]
        thuc = bam_file(p) if p.is_file() else "không có file"
        L.append(f"- {c['name']}: {'khớp' if thuc == c['digest']['sha256'] else 'KHÔNG KHỚP'} (đã ký {c['digest']['sha256'][:12]}…, hiện tại {thuc[:12]}…)")
    duyet = tb["predicate"]["cau_hinh_van_hanh"]["nguong_duyet"]
    T, M = theo_thang(doc_nhat_ky())
    L += ["", f"Kiểm cấu hình đang chạy với cấu hình đã ký (ngưỡng {duyet}):", "",
          "| Tháng | Ngưỡng trong nhật ký | Kết quả | Số quyết định bị lật so với ngưỡng đã ký |", "|---|---|---|---:|"]
    for t in T:
        R = M[t]
        ng = sorted({r["nguong"] for r in R})
        lat = sum((float(r["diem"]) >= float(duyet)) != (r["de_xuat"] == "DUYET") for r in R)
        kq = "chấp nhận" if ng == [duyet] and ok_sig else "TỪ CHỐI chạy"
        L.append(f"| {t} | {', '.join(ng)} | {kq} | {lat} |")
    L += ["", "Đọc bảng: nếu hệ thống chỉ nạp cấu hình có chữ ký hợp lệ, tháng có ngưỡng khác ngưỡng đã ký sẽ không chạy được, "
          "thay vì được phát hiện sau một tháng qua chỉ số giám sát."]
    ghi("ky", L)


def main():
    utf8()
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("lenh", choices=["cbpe", "conformal", "ky", "tat-ca"])
    ap.add_argument("--alpha", type=float, default=0.1)
    a = ap.parse_args()
    if a.lenh in ("cbpe", "tat-ca"):
        cbpe()
    if a.lenh in ("conformal", "tat-ca"):
        conformal(a.alpha)
    if a.lenh in ("ky", "tat-ca"):
        ky()


if __name__ == "__main__":
    main()
