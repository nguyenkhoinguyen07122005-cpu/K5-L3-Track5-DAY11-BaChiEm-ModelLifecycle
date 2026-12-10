"""Mô hình DriverFast và các phép đo dùng chung (Ngày 10, 11) (chỉ thư viện chuẩn Python).

Mô hình là hồi quy logistic huấn luyện bằng gradient descent. Vì mô hình tuyến tính, phần đóng góp của mỗi đặc trưng
vào một quyết định là trọng số × (giá trị − trung bình) trên thang log-odds: đây đúng là giá trị SHAP của mô hình
tuyến tính khi coi các đặc trưng độc lập, nên lớp không cần cài thư viện shap."""
import csv
import json
import math
import sys
from pathlib import Path

GOC = Path(__file__).resolve().parent.parent
DU_LIEU = GOC / "du-lieu" / "ho-so-huan-luyen.csv"
KET_QUA = GOC / "ket-qua"

COT_DUOC_DUNG = ["diem_bai_test", "so_vi_pham", "nam_kinh_nghiem", "loai_xe", "gioi_tinh", "tuoi", "hon_nhan", "khu_vuc", "thiet_bi"]
NHOM = {
    "gioi_tinh": lambda r: r["gioi_tinh"],
    "nhom_tuoi": lambda r: "50 trở lên" if int(r["tuoi"]) >= 50 else "dưới 50",
    "khu_vuc": lambda r: r["khu_vuc"],
}
TEN_DE_DOC = {
    "diem_bai_test": "điểm bài kiểm tra", "so_vi_pham": "số lần vi phạm giao thông", "nam_kinh_nghiem": "số năm kinh nghiệm",
    "loai_xe": "loại xe", "gioi_tinh": "giới tính", "tuoi": "tuổi", "hon_nhan": "tình trạng hôn nhân",
    "khu_vuc": "khu vực sống", "thiet_bi": "loại điện thoại",
}
SO_LUOT, TOC_DO = 600, 0.5


def utf8():
    for s in (sys.stdout, sys.stderr):
        try:
            s.reconfigure(encoding="utf-8")
        except (AttributeError, ValueError):
            pass


def doc_ho_so():
    with open(DU_LIEU, encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def doc_cau_hinh(p):
    cot = []
    for d in Path(p).read_text(encoding="utf-8").splitlines():
        d = d.split("#", 1)[0].strip()
        if d:
            if d not in COT_DUOC_DUNG:
                raise SystemExit(f"✗ {p}: “{d}” không phải cột dùng được. Chọn trong: {', '.join(COT_DUOC_DUNG)}")
            cot.append(d)
    if not cot:
        raise SystemExit(f"✗ {p}: chưa có đặc trưng nào")
    return cot


def ma_hoa(r, cot):
    """Trả về {tên đặc trưng: (cột gốc, giá trị số)}."""
    f = {}
    for c in cot:
        v = r[c]
        if c == "diem_bai_test":
            f["diem_bai_test"] = (c, (int(v) - 74) / 10)
        elif c == "so_vi_pham":
            f["so_vi_pham"] = (c, float(v))
        elif c == "nam_kinh_nghiem":
            f["nam_kinh_nghiem"] = (c, min(int(v), 15) / 5 if v else 0.0)
            f["kinh_nghiem_trong"] = (c, 0.0 if v else 1.0)
        elif c == "loai_xe":
            f["o_to"] = (c, 0.0 if v == "XE_MAY" else 1.0)
        elif c == "gioi_tinh":
            f["nu"] = (c, 1.0 if v == "Nữ" else 0.0)
        elif c == "tuoi":
            f["tuoi"] = (c, (int(v) - 35) / 10)
        elif c == "hon_nhan":
            f["ket_hon"] = (c, 1.0 if v == "KET_HON" else 0.0)
            f["hon_nhan_khac"] = (c, 1.0 if v == "KHAC" else 0.0)
        elif c == "khu_vuc":
            f["ngoai_thanh"] = (c, 1.0 if v == "NGOAI_THANH" else 0.0)
            f["tinh_lan_can"] = (c, 1.0 if v == "TINH_LAN_CAN" else 0.0)
        elif c == "thiet_bi":
            f["ios"] = (c, 1.0 if v == "IOS" else 0.0)
            f["android_thap"] = (c, 1.0 if v == "ANDROID_THAP" else 0.0)
    return f


def nhan(r):
    return 1 if r["ket_qua"] == "DUYET" else 0


def sigmoid(z):
    return 1 / (1 + math.exp(-max(-30, min(30, z))))


def trong_so_can_bang(rows, cot_nhom):
    """Trọng số Kamiran–Calders: w(g, y) = P(g)·P(y) / P(g, y)."""
    n = len(rows)
    pg, py, pgy = {}, {}, {}
    for r in rows:
        g, y = NHOM[cot_nhom](r), nhan(r)
        pg[g] = pg.get(g, 0) + 1
        py[y] = py.get(y, 0) + 1
        pgy[(g, y)] = pgy.get((g, y), 0) + 1
    return [(pg[NHOM[cot_nhom](r)] / n) * (py[nhan(r)] / n) / (pgy[(NHOM[cot_nhom](r), nhan(r))] / n) for r in rows]


def huan_luyen(rows, cot, trong_so=None):
    X = [ma_hoa(r, cot) for r in rows]
    y = [nhan(r) for r in rows]
    ten = list(X[0])
    tb = {k: sum(x[k][1] for x in X) / len(X) for k in ten}
    w = {k: 0.0 for k in ten}
    b = 0.0
    s = trong_so or [1.0] * len(rows)
    tong = sum(s)
    for _ in range(SO_LUOT):
        gw = {k: 0.0 for k in ten}
        gb = 0.0
        for x, t, si in zip(X, y, s):
            e = (sigmoid(b + sum(w[k] * x[k][1] for k in ten)) - t) * si
            gb += e
            for k in ten:
                gw[k] += e * x[k][1]
        b -= TOC_DO * gb / tong
        for k in ten:
            w[k] -= TOC_DO * gw[k] / tong
    return {"cot": cot, "trong_so": w, "chan": b, "trung_binh": tb}


def diem(mh, r):
    x = ma_hoa(r, mh["cot"])
    return sigmoid(mh["chan"] + sum(mh["trong_so"][k] * x[k][1] for k in mh["trong_so"]))


def dong_gop(mh, r):
    """Đóng góp của mỗi cột gốc vào log-odds so với hồ sơ trung bình (SHAP của mô hình tuyến tính)."""
    x = ma_hoa(r, mh["cot"])
    out = {}
    for k, w in mh["trong_so"].items():
        c, v = x[k]
        out[c] = out.get(c, 0.0) + w * (v - mh["trung_binh"][k])
    return out


def nguong_cho(r, nguong):
    """nguong: {'mac_dinh': 0.5, 'nhom': (cột nhóm, giá trị, ngưỡng) hoặc None}."""
    nh = nguong.get("nhom")
    if nh and NHOM[nh[0]](r) == nh[1]:
        return nh[2]
    return nguong["mac_dinh"]


def chi_so(rows, cot_nhom):
    """rows có 'duyet' (0/1) và nhãn. Trả về {nhóm: dict chỉ số}."""
    g = {}
    for r in rows:
        g.setdefault(NHOM[cot_nhom](r), []).append(r)
    out = {}
    for k, v in sorted(g.items()):
        pos = [r for r in v if nhan(r) == 1]
        neg = [r for r in v if nhan(r) == 0]
        duyet = [r for r in v if r["duyet"] == 1]
        out[k] = {
            "n": len(v),
            "ty_le_nhan": len(pos) / len(v),
            "ty_le_duyet": len(duyet) / len(v),
            "tpr": sum(r["duyet"] for r in pos) / len(pos) if pos else float("nan"),
            "fpr": sum(r["duyet"] for r in neg) / len(neg) if neg else float("nan"),
            "ppv": sum(nhan(r) for r in duyet) / len(duyet) if duyet else float("nan"),
        }
    return out


def chenh(m):
    sel = [x["ty_le_duyet"] for x in m.values()]
    tpr = [x["tpr"] for x in m.values() if x["tpr"] == x["tpr"]]
    fpr = [x["fpr"] for x in m.values() if x["fpr"] == x["fpr"]]
    ppv = [x["ppv"] for x in m.values() if x["ppv"] == x["ppv"]]
    return {
        "dp": max(sel) - min(sel),
        "di": (min(sel) / max(sel)) if max(sel) else float("nan"),
        "eo": max(tpr) - min(tpr),
        "eodds": max(max(tpr) - min(tpr), max(fpr) - min(fpr)),
        "pp": max(ppv) - min(ppv),
    }


def doc_ket_qua(ten):
    p = KET_QUA / f"{ten}-du-doan.csv"
    if not p.is_file():
        raise SystemExit(f"✗ chưa có {p.relative_to(GOC)}: chạy python3 scripts/huan_luyen.py --ten {ten} trước")
    with open(p, encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f))
    for r in rows:
        r["duyet"] = int(r["duyet"])
    mh = json.loads((KET_QUA / f"{ten}-mo-hinh.json").read_text(encoding="utf-8"))
    return rows, mh
