#!/usr/bin/env python3
"""Sổ đăng ký mô hình của CaseCo (bản thư viện chuẩn, làm việc của một model registry như MLflow).

Cách dùng:
  python3 scripts/dang_ky.py dang-ky --ten v2 --phien-ban 2.0 --nguoi NHOM_PT
  python3 scripts/dang_ky.py chuyen --phien-ban 2.0 --sang KIEM_DINH --nguoi-duyet RR_AI --bang-chung "EV-DS;EV-CB;EV-MC" --ghi-chu "..."
  python3 scripts/dang_ky.py chuyen --phien-ban 2.0 --sang VAN_HANH --nguoi-duyet UB_AI --bang-chung "EV-KD;EV-GS;EV-CN" --ghi-chu "..."
  python3 scripts/dang_ky.py xem

Đăng ký ghi lại mã băm (SHA-256) của dữ liệu huấn luyện, danh sách đặc trưng, mã nguồn mô hình và trọng số: bốn thứ cần
để tái hiện một kết quả. Mỗi lần chuyển giai đoạn, kể cả lần bị từ chối, đều được ghi vào lịch sử: đó là vết kiểm toán.

Quy tắc của cổng:
  PHAT_TRIEN -> KIEM_DINH   người duyệt CHU_HT hoặc RR_AI; cần EV-DS, EV-CB, EV-MC
  KIEM_DINH  -> VAN_HANH    người duyệt UB_AI (DriverFast là cấp 3); cần EV-KD, EV-GS, EV-CN
  VAN_HANH   -> NGUNG       người duyệt RR_AI hoặc UB_AI
  Không nhảy cóc giai đoạn. Người đăng ký (nhóm phát triển) không tự duyệt. Mọi lần chuyển phải có ghi chú."""
import argparse
import hashlib
import json
import sys
from datetime import date

from _mo_hinh import DU_LIEU, GOC, KET_QUA, utf8

SO = KET_QUA / "so-mo-hinh.json"
THU_TU = ["PHAT_TRIEN", "KIEM_DINH", "VAN_HANH", "NGUNG"]
CONG = {
    "KIEM_DINH": ({"CHU_HT", "RR_AI"}, {"EV-DS", "EV-CB", "EV-MC"}),
    "VAN_HANH": ({"UB_AI"}, {"EV-KD", "EV-GS", "EV-CN"}),
    "NGUNG": ({"RR_AI", "UB_AI"}, set()),
}


def bam_file(p):
    return hashlib.sha256(p.read_bytes().replace(b"\r\n", b"\n")).hexdigest()


def bam_mo_hinh(mh):
    """Mã băm của trọng số, làm tròn 6 chữ số để máy nào cũng ra cùng kết quả."""
    goi = {"cot": mh["cot"], "chan": round(mh["chan"], 6), "trong_so": {k: round(v, 6) for k, v in sorted(mh["trong_so"].items())}}
    return hashlib.sha256(json.dumps(goi, sort_keys=True, ensure_ascii=False).encode("utf-8")).hexdigest()


def doc_so():
    return json.loads(SO.read_text(encoding="utf-8")) if SO.is_file() else {"mo_hinh": {}}


def ghi_so(so):
    KET_QUA.mkdir(exist_ok=True)
    SO.write_text(json.dumps(so, ensure_ascii=False, indent=1), encoding="utf-8")


def vai_tro():
    import csv
    with open(GOC / "du-lieu" / "vai-tro.csv", encoding="utf-8-sig", newline="") as f:
        return {r["ma"] for r in csv.DictReader(f)}


def dang_ky(a):
    p = KET_QUA / f"{a.ten}-mo-hinh.json"
    if not p.is_file():
        raise SystemExit(f"✗ chưa có ket-qua/{a.ten}-mo-hinh.json: chạy python3 scripts/huan_luyen.py --ten {a.ten} --cau-hinh du-lieu/driverfast-v2.txt trước")
    if a.nguoi not in vai_tro():
        raise SystemExit("✗ --nguoi phải là một mã trong du-lieu/vai-tro.csv, ví dụ NHOM_PT")
    mh = json.loads(p.read_text(encoding="utf-8"))
    so = doc_so()
    if a.phien_ban in so["mo_hinh"]:
        raise SystemExit(f"✗ phiên bản {a.phien_ban} đã có trong sổ. Một phiên bản đã đăng ký thì không ghi đè: đổi mô hình là đăng ký phiên bản mới")
    so["mo_hinh"][a.phien_ban] = {
        "ten": a.ten, "nguoi_dang_ky": a.nguoi, "ngay": date.today().isoformat(), "giai_doan": "PHAT_TRIEN",
        "dac_trung": mh["cot"], "nguong": mh["nguong"]["mac_dinh"], "do_chinh_xac": mh["do_chinh_xac"], "ty_le_duyet": mh["ty_le_duyet"],
        "bam": {"du_lieu": bam_file(DU_LIEU), "ma_nguon": bam_file(GOC / "scripts" / "_mo_hinh.py"),
                "cau_hinh": hashlib.sha256("\n".join(mh["cot"]).encode()).hexdigest(), "mo_hinh": bam_mo_hinh(mh)},
        "lich_su": [{"buoc": 1, "viec": "DANG_KY", "nguoi": a.nguoi, "ket_qua": "GHI_NHAN"}],
    }
    ghi_so(so)
    b = so["mo_hinh"][a.phien_ban]["bam"]
    print(f"Đã đăng ký DriverFast {a.phien_ban} ở giai đoạn PHAT_TRIEN, ngưỡng {mh['nguong']['mac_dinh']:.2f}.")
    for k, v in b.items():
        print(f"  mã băm {k:9s} {v[:8]}…")
    print("Sổ: ket-qua/so-mo-hinh.json")


def chuyen(a):
    so = doc_so()
    m = so["mo_hinh"].get(a.phien_ban)
    if not m:
        raise SystemExit(f"✗ chưa có phiên bản {a.phien_ban} trong sổ: chạy dang-ky trước")
    bc = {x.strip() for x in (a.bang_chung or "").split(";") if x.strip()}
    loi = []
    ht = m["giai_doan"]
    if a.sang not in CONG:
        loi.append("giai đoạn đích phải là KIEM_DINH, VAN_HANH hoặc NGUNG")
    else:
        duoc, can = CONG[a.sang]
        if THU_TU.index(a.sang) != THU_TU.index(ht) + 1 and not (a.sang == "NGUNG" and ht == "VAN_HANH"):
            loi.append(f"không nhảy cóc: đang ở {ht}, bước kế tiếp là {THU_TU[min(THU_TU.index(ht) + 1, 3)]}")
        if a.nguoi_duyet == m["nguoi_dang_ky"] or a.nguoi_duyet == "NHOM_PT":
            loi.append("người phát triển không tự duyệt mô hình của mình (phân tách nhiệm vụ)")
        elif a.nguoi_duyet not in duoc:
            loi.append(f"cổng {a.sang} do {' hoặc '.join(sorted(duoc))} duyệt, không phải {a.nguoi_duyet}")
        if can - bc:
            loi.append(f"thiếu bằng chứng: {', '.join(sorted(can - bc))}")
        if len((a.ghi_chu or "").strip()) < 10:
            loi.append("cần --ghi-chu nêu căn cứ của quyết định (ít nhất một câu)")
    m["lich_su"].append({"buoc": len(m["lich_su"]) + 1, "viec": f"{ht}->{a.sang}", "nguoi": a.nguoi_duyet, "bang_chung": sorted(bc),
                         "ghi_chu": a.ghi_chu or "", "ket_qua": "TU_CHOI" if loi else "DUYET", "ly_do": loi})
    if not loi:
        m["giai_doan"] = a.sang
    ghi_so(so)
    if loi:
        for x in loi:
            print("✗ " + x)
        print(f"Cổng từ chối. Lần thử này đã được ghi vào lịch sử (bước {len(m['lich_su'])}).")
        return 1
    print(f"Đã chuyển DriverFast {a.phien_ban}: {ht} -> {a.sang}, người duyệt {a.nguoi_duyet} (bước {len(m['lich_su'])}).")
    return 0


def xem(_):
    so = doc_so()
    if not so["mo_hinh"]:
        print("Sổ còn trống.")
    for pb, m in so["mo_hinh"].items():
        print(f"DriverFast {pb} · giai đoạn {m['giai_doan']} · ngưỡng {m['nguong']:.2f} · mã băm mô hình {m['bam']['mo_hinh'][:8]}")
        for h in m["lich_su"]:
            print(f"  {h['buoc']}. {h['viec']:22s} {h['nguoi']:8s} {h['ket_qua']}" + (": " + "; ".join(h["ly_do"]) if h.get("ly_do") else ""))


def main():
    utf8()
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="lenh", required=True)
    p = sub.add_parser("dang-ky"); p.add_argument("--ten", required=True); p.add_argument("--phien-ban", required=True); p.add_argument("--nguoi", required=True)
    p = sub.add_parser("chuyen"); p.add_argument("--phien-ban", required=True); p.add_argument("--sang", required=True)
    p.add_argument("--nguoi-duyet", required=True); p.add_argument("--bang-chung"); p.add_argument("--ghi-chu")
    sub.add_parser("xem")
    a = ap.parse_args()
    return {"dang-ky": dang_ky, "chuyen": chuyen, "xem": xem}[a.lenh](a)


if __name__ == "__main__":
    sys.exit(main())
