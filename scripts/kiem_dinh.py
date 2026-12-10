#!/usr/bin/env python3
"""Phần B · Kỹ thuật kiểm định giả thuyết cho giám sát mô hình (chỉ dùng thư viện chuẩn, hạt giống cố định).

Cách dùng:
  python3 scripts/kiem_dinh.py psi-null   [--lap 2000]   phân phối PSI khi KHÔNG có trôi (bootstrap từ dữ liệu kiểm định)
  python3 scripts/kiem_dinh.py da-kiem    [--alpha 0.05] kiểm định chi bình phương 24 phép (6 tháng × 4 đặc trưng), so Bonferroni và BH
  python3 scripts/kiem_dinh.py cusum      [--k 0.5 --h 5] CUSUM hai phía trên chuỗi đề xuất duyệt, tìm điểm đổi
  python3 scripts/kiem_dinh.py co-mau     [--lap 2000]   độ nhiễu của DI theo cỡ mẫu nữ, cỡ mẫu cần để thấy DI giảm
  python3 scripts/kiem_dinh.py tat-ca                      chạy cả bốn

Mỗi lệnh ghi ket-qua/phan-b-<lenh>.md. Không sửa file này; ghi giả thuyết vào ngay-11/lab-11-phan-b/tra-loi.md TRƯỚC khi chạy."""
import argparse
import math
import random
from collections import Counter

from _mo_hinh import KET_QUA, doc_ho_so, utf8
from theo_doi import DAC_TRUNG, TEN, doc_nhat_ky, khoang, psi

HAT = 11


def ghi(ten, dong):
    KET_QUA.mkdir(exist_ok=True)
    p = KET_QUA / f"phan-b-{ten}.md"
    p.write_text("\n".join(dong) + "\n", encoding="utf-8")
    print("\n".join(dong))
    print(f"\n→ đã ghi {p.relative_to(KET_QUA.parent)}")


def theo_thang(nk):
    T = sorted({r["thang"] for r in nk})
    return T, {t: [r for r in nk if r["thang"] == t] for t in T}


def phan_vi(xs, q):
    s = sorted(xs)
    return s[min(len(s) - 1, int(q * len(s)))]


# ---------- 1. PSI dưới giả thuyết không ----------
def psi_null(lap):
    goc = doc_ho_so()
    T, M = theo_thang(doc_nhat_ky())
    n = len(M[T[0]])
    rd = random.Random(HAT)
    null = {c: [] for c in DAC_TRUNG}
    null_max = []
    for _ in range(lap):
        mau = [rd.choice(goc) for _ in range(n)]
        v = {c: psi(goc, mau, c) for c in DAC_TRUNG}
        for c in DAC_TRUNG:
            null[c].append(v[c])
        null_max.append(max(v.values()))
    L = ["# Phần B · 1. PSI khi không có trôi", "",
         f"H0: tháng vận hành là mẫu ngẫu nhiên n={n} rút từ cùng phân phối với {len(goc)} hồ sơ kiểm định.",
         f"Phân phối không: {lap} mẫu bootstrap (rút có hoàn lại), hạt giống {HAT}.", "",
         "| Đặc trưng | trung vị | phân vị 95 | phân vị 99 | lớn nhất |", "|---|---:|---:|---:|---:|"]
    for c in DAC_TRUNG:
        L.append(f"| {TEN[c]} | {phan_vi(null[c], .5):.3f} | {phan_vi(null[c], .95):.3f} | {phan_vi(null[c], .99):.3f} | {max(null[c]):.3f} |")
    L.append(f"| **PSI lớn nhất trong 4 đặc trưng** | {phan_vi(null_max, .5):.3f} | {phan_vi(null_max, .95):.3f} | {phan_vi(null_max, .99):.3f} | {max(null_max):.3f} |")
    # Kiểm tra chéo bằng xấp xỉ tiệm cận (Yurdakul & Naranjo 2020): PSI ≈ (1/M + 1/N)·χ²(B−1)
    Mg = len(goc)
    L += ["", "## Kiểm tra chéo: xấp xỉ χ² (Yurdakul & Naranjo 2020)", "",
          f"Khi H0 đúng và n lớn: PSI ≈ (1/M + 1/N)·χ²(B−1), M={Mg}, N={n}, B = số khoảng.",
          "Ngưỡng 99% một đặc trưng dùng α=0.01; ngưỡng cho PSI lớn nhất của 4 đặc trưng dùng α=0.01/4 (Bonferroni).", "",
          "Bootstrap ở trên giữ cố định tập gốc và chỉ rút lại tháng, nên hệ số đúng là 1/N; (1/M + 1/N) dành cho trường hợp cả hai đều là mẫu.", "",
          "| Đặc trưng | B | χ² 99%, hệ số 1/N | χ² 99.75%, hệ số 1/N | χ² 99%, hệ số 1/M+1/N | p99 bootstrap |", "|---|---:|---:|---:|---:|---:|"]
    for c in DAC_TRUNG:
        B = len({khoang(c, r.get(c, "")) for r in goc})
        q1, q2 = chi2_nguoc(.01, B - 1), chi2_nguoc(.0025, B - 1)
        L.append(f"| {TEN[c]} | {B} | {q1 / n:.3f} | {q2 / n:.3f} | {q1 * (1 / Mg + 1 / n):.3f} | {phan_vi(null[c], .99):.3f} |")
    L += ["", "Hai cách gần nhau thì ngưỡng đáng tin. Lệch nhiều thường do: khoảng gần rỗng, sàn tỉ lệ 0.001 trong psi(),",
          "hoặc N nhỏ khiến xấp xỉ tiệm cận chưa đúng. Khi lệch, tin bootstrap (không cần giả định tiệm cận)."]
    L += ["", "## Tháng quan sát so với phân phối không", "",
          "p = (số mẫu không có PSI lớn nhất ≥ quan sát + 1) / (số mẫu + 1)", "",
          "| Tháng | PSI lớn nhất | đặc trưng | p bootstrap | ≥ 0.10? | ≥ 0.25? |", "|---|---:|---|---:|---|---|"]
    for t in T:
        v = {c: psi(goc, M[t], c) for c in DAC_TRUNG}
        c = max(v, key=v.get)
        p = (sum(x >= v[c] for x in null_max) + 1) / (lap + 1)
        L.append(f"| {t} | {v[c]:.3f} | {TEN[c]} | {p:.4f} | {'có' if v[c] >= .10 else 'không'} | {'có' if v[c] >= .25 else 'không'} |")
    L += ["", "Ghi chú: PSI có độ chệch dương khi n nhỏ (khoảng trống chia nhỏ làm PSI > 0 ngay cả khi không trôi).",
          "Ngưỡng 0.10/0.25 là kinh nghiệm ngành, không gắn với cỡ mẫu; phân vị 99 ở trên mới là ngưỡng cho n này."]
    ghi("psi-null", L)


# ---------- 2. Đa kiểm định ----------
def q_chi2(x, k):
    """P(X ≥ x) với X ~ chi bình phương k bậc tự do (hàm gamma không đầy đủ, chuỗi/phân số liên tục)."""
    if x <= 0:
        return 1.0
    a, z = k / 2, x / 2
    if z < a + 1:
        s = t = 1 / a
        n = a
        for _ in range(500):
            n += 1
            t *= z / n
            s += t
            if t < s * 1e-14:
                break
        return max(0.0, 1 - s * math.exp(-z + a * math.log(z) - math.lgamma(a)))
    b = z + 1 - a
    c, d = 1e300, 1 / b
    h = d
    for i in range(1, 500):
        an = -i * (i - a)
        b += 2
        d = an * d + b
        d = 1 / (d if abs(d) > 1e-300 else 1e-300)
        c = b + an / c
        c = c if abs(c) > 1e-300 else 1e-300
        h *= d * c
        if abs(d * c - 1) < 1e-14:
            break
    return math.exp(-z + a * math.log(z) - math.lgamma(a)) * h


def chi2_nguoc(alpha, k):
    """x sao cho P(X ≥ x) = alpha, X ~ χ²(k); chia đôi trên q_chi2."""
    lo, hi = 0.0, 1.0
    while q_chi2(hi, k) > alpha:
        hi *= 2
    for _ in range(100):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if q_chi2(mid, k) > alpha else (lo, mid)
    return (lo + hi) / 2


def chi2(goc, moi, c):
    a, b = Counter(khoang(c, r[c]) for r in goc), Counter(khoang(c, r[c]) for r in moi)
    K = sorted(set(a) | set(b))
    N = len(goc) + len(moi)
    x = 0.0
    for k in K:
        tong = a[k] + b[k]
        for o, n in ((a[k], len(goc)), (b[k], len(moi))):
            e = tong * n / N
            x += (o - e) ** 2 / e
    return x, len(K) - 1


def bh(ps, alpha):
    m = len(ps)
    thu_tu = sorted(range(m), key=lambda i: ps[i])
    lon = -1
    for j, i in enumerate(thu_tu, 1):
        if ps[i] <= alpha * j / m:
            lon = j
    return {thu_tu[j] for j in range(lon)} if lon > 0 else set()


def da_kiem(alpha):
    goc = doc_ho_so()
    T, M = theo_thang(doc_nhat_ky())
    ds = []
    for t in T:
        for c in DAC_TRUNG:
            x, k = chi2(goc, M[t], c)
            ds.append((t, c, x, k, q_chi2(x, k)))
    ps = [d[4] for d in ds]
    m = len(ds)
    bh_set = bh(ps, alpha)
    L = ["# Phần B · 2. Đa kiểm định: 6 tháng × 4 đặc trưng", "",
         f"Mỗi ô: H0 phân phối đặc trưng trong tháng giống lúc kiểm định; kiểm định chi bình phương độc lập (bảng 2 × số khoảng), α = {alpha}.",
         f"Bonferroni: bác bỏ khi p ≤ α/m = {alpha / m:.5f}. Benjamini–Hochberg: kiểm soát tỷ lệ phát hiện sai (FDR) ở {alpha}.", "",
         "| Tháng | Đặc trưng | χ² | bậc tự do | p | chưa hiệu chỉnh | Bonferroni | BH |", "|---|---|---:|---:|---:|---|---|---|"]
    dem = Counter()
    for i, (t, c, x, k, p) in enumerate(ds):
        a, b_, h = p <= alpha, p <= alpha / m, i in bh_set
        dem["tho"] += a
        dem["bon"] += b_
        dem["bh"] += h
        L.append(f"| {t} | {TEN[c]} | {x:.1f} | {k} | {p:.2e} | {'BÁO' if a else '·'} | {'BÁO' if b_ else '·'} | {'BÁO' if h else '·'} |")
    L += ["", f"Số cảnh báo: chưa hiệu chỉnh {dem['tho']}/{m}, Bonferroni {dem['bon']}/{m}, BH {dem['bh']}/{m}.",
          f"Nếu cả {m} H0 đều đúng, kỳ vọng số báo động sai chưa hiệu chỉnh là α·m = {alpha * m:.1f}; xác suất ít nhất một báo sai ≈ {1 - (1 - alpha) ** m:.2f}."]
    ghi("da-kiem", L)


# ---------- 3. CUSUM ----------
def cusum(k, h):
    nk = sorted(doc_nhat_ky(), key=lambda r: r["ma_quyet_dinh"])
    x = [r["de_xuat"] == "DUYET" for r in nk]
    goc_n = sum(r["thang"] in ("T1", "T2") for r in nk)
    p0 = sum(x[:goc_n]) / goc_n
    sd = math.sqrt(p0 * (1 - p0))
    L = ["# Phần B · 3. CUSUM trên chuỗi đề xuất duyệt", "",
         f"Chuỗi: {len(x)} quyết định xếp theo mã. Mốc p0 = tỷ lệ duyệt T1–T2 = {p0:.3f} (giai đoạn I, coi là ổn định).",
         f"z_i = (x_i − p0)/{sd:.3f}. S⁺ = max(0, S⁺ + z − k), S⁻ = max(0, S⁻ − z − k); báo khi S > h. k = {k}, h = {h}; đặt lại về 0 sau mỗi báo.", "",
         "| Lần báo | Phía | Mã quyết định | Tháng | Ước lượng điểm bắt đầu (lần cuối S = 0) | Tháng bắt đầu |", "|---|---|---|---|---|---|"]
    sp = sm = 0.0
    bd_p = bd_m = 0
    bao = []
    for i, xi in enumerate(x):
        z = (xi - p0) / sd
        sp, sm = max(0.0, sp + z - k), max(0.0, sm - z - k)
        if sp == 0:
            bd_p = i + 1
        if sm == 0:
            bd_m = i + 1
        for phia, s, bd in (("tăng", sp, bd_p), ("giảm", sm, bd_m)):
            if s > h:
                bao.append((phia, i, bd))
        if sp > h:
            sp, bd_p = 0.0, i + 1
        if sm > h:
            sm, bd_m = 0.0, i + 1
    thang_cuoi = {}
    for phia, i, bd in bao:
        thang_cuoi.setdefault((phia, nk[i]["thang"]), (i, bd))
    for j, ((phia, t), (i, bd)) in enumerate(sorted(thang_cuoi.items(), key=lambda kv: kv[1][0]), 1):
        L.append(f"| {j} | {phia} | {nk[i]['ma_quyet_dinh']} | {t} | {nk[min(bd, len(nk) - 1)]['ma_quyet_dinh']} | {nk[min(bd, len(nk) - 1)]['thang']} |")
    L += ["", f"Tổng số lần báo (kể cả báo lặp sau khi đặt lại): {len(bao)}. Bảng chỉ giữ lần báo đầu tiên của mỗi (phía, tháng).",
          "Lưu ý: CUSUM chỉ nói chuỗi đã đổi và đổi khoảng từ đâu; nó không nói vì sao. Phải nối với nhật ký thay đổi và cột nguong."]
    ghi("cusum", L)


# ---------- 4. Cỡ mẫu và độ nhiễu của DI ----------
def di(rows):
    tl = {}
    for g in ("Nam", "Nữ"):
        v = [r for r in rows if r["gioi_tinh"] == g]
        tl[g] = sum(r["de_xuat"] == "DUYET" for r in v) / len(v)
    return min(tl.values()) / max(tl.values()), tl


def co_mau(lap):
    T, M = theo_thang(doc_nhat_ky())
    rd = random.Random(HAT)
    L = ["# Phần B · 4. DI giới tính nhiễu đến đâu?", "",
         f"Khoảng tin cậy 95% bootstrap theo phân tầng giới ({lap} lần, hạt giống {HAT}).", "",
         "| Tháng | n nữ | DI | KTC 95% | KTC chứa 0.80? |", "|---|---:|---:|---|---|"]
    for t in T:
        rows = M[t]
        nam = [r for r in rows if r["gioi_tinh"] == "Nam"]
        nu = [r for r in rows if r["gioi_tinh"] == "Nữ"]
        bs = [di([rd.choice(nam) for _ in nam] + [rd.choice(nu) for _ in nu])[0] for _ in range(lap)]
        lo, hi = phan_vi(bs, .025), phan_vi(bs, .975)
        L.append(f"| {t} | {len(nu)} | {di(rows)[0]:.2f} | [{lo:.2f}, {hi:.2f}] | {'có' if lo <= .8 <= hi else 'không'} |")
    # cỡ mẫu: kiểm định một phía hai tỷ lệ, nhóm nam lớn (coi p_nam đã biết)
    goc = M["T1"] + M["T2"]
    _, tl = di(goc)
    pn = tl["Nam"]
    z_a, z_b = 1.645, 0.842
    L += ["", f"## Cỡ mẫu nữ cần để phát hiện DI giảm (một phía, α = 0.05, lực 0.80, p_nam = {pn:.2f} lấy từ T1–T2)", "",
          "| DI thật | p_nữ | n nữ cần | ≈ số tháng gộp (≈100 nữ/tháng) |", "|---:|---:|---:|---:|"]
    p0 = 0.91 * pn
    for d in (0.85, 0.80, 0.75, 0.70):
        p1 = d * pn
        n = ((z_a * math.sqrt(p0 * (1 - p0)) + z_b * math.sqrt(p1 * (1 - p1))) / (p0 - p1)) ** 2
        L.append(f"| {d:.2f} | {p1:.3f} | {math.ceil(n)} | {math.ceil(n / 100)} |")
    L += ["", "H0: DI = 0.91 (mức lúc kiểm định). Công thức xấp xỉ chuẩn cho một tỷ lệ so với giá trị cho trước;",
          "bỏ qua nhiễu của p_nam, nên con số là cận dưới."]
    ghi("co-mau", L)


def main():
    utf8()
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("lenh", choices=["psi-null", "da-kiem", "cusum", "co-mau", "tat-ca"])
    ap.add_argument("--lap", type=int, default=2000)
    ap.add_argument("--alpha", type=float, default=0.05)
    ap.add_argument("--k", type=float, default=0.5)
    ap.add_argument("--h", type=float, default=5.0)
    a = ap.parse_args()
    if a.lenh in ("psi-null", "tat-ca"):
        psi_null(a.lap)
    if a.lenh in ("da-kiem", "tat-ca"):
        da_kiem(a.alpha)
    if a.lenh in ("cusum", "tat-ca"):
        cusum(a.k, a.h)
    if a.lenh in ("co-mau", "tat-ca"):
        co_mau(a.lap)


if __name__ == "__main__":
    main()
