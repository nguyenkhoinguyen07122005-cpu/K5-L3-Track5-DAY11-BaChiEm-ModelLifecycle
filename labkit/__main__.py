"""``python3 -m labkit [--capstone] [ĐƯỜNG_DẪN]``: kiểm hình thức bài Lab 11 trước khi đẩy lên fork.

Chỉ soát hình thức: đủ file, giá trị hợp lệ, script chạy không lỗi, không còn ô "…". Nội dung đúng hay sai do giảng viên chấm."""
from __future__ import annotations

import argparse
import re
import subprocess
import sys
from pathlib import Path


class KQ:
    def __init__(self):
        self.loi, self.canh_bao, self.dat = [], [], []


def chay(g: Path, script: str, *args):
    r = subprocess.run([sys.executable, "-X", "utf8", str(g / "scripts" / script), *args],
                       cwd=g, capture_output=True, encoding="utf-8", timeout=60)
    return r.returncode, r.stdout + r.stderr


def dong_loi(out: str, n=3):
    ds = [d.strip() for d in out.splitlines() if d.strip().startswith("✗")]
    return "; ".join(d[2:] for d in ds[:n]) + (f"; … và {len(ds) - n} lỗi khác" if len(ds) > n else "")


def kiem_script(g, k, script, ten, ok_msg, *args):
    ma, out = chay(g, script, *args)
    if "Traceback" in out:
        k.loi.append(f"{ten}: script {script} lỗi khi chạy; chạy riêng để xem chi tiết")
    elif ma:
        k.loi.append(f"{ten}: {dong_loi(out) or 'chạy python3 scripts/' + script + ' để xem'}")
    else:
        k.dat.append(ok_msg)
    return out


def kiem_trong(g: Path, k: KQ, rel: str):
    p = g / rel
    if not p.is_file():
        k.loi.append(f"thiếu {rel}")
        return
    # Dòng trích dẫn (">") là hướng dẫn của mẫu, có thể nhắc tới "…"; không tính là ô trống.
    s = "\n".join(d for d in p.read_text(encoding="utf-8").splitlines() if not d.lstrip().startswith(">"))
    n = s.count("…") + len(re.findall(r"<\.\.\.>|Điền ở Ngày (?:[1-9]|1[01])\b", s))
    if n:
        k.loi.append(f"{rel}: còn {n} chỗ chưa điền (…, <...> hoặc 'Điền ở Ngày')")
    else:
        k.dat.append(f"{rel}: đã điền đủ")


def kiem_charter(g: Path, k: KQ, ten="Vòng đời mô hình"):
    p = g / "capstone/van-hanh/charter-v0.md"
    if not p.is_file():
        k.loi.append("thiếu capstone/van-hanh/charter-v0.md")
        return
    s = p.read_text(encoding="utf-8")
    a = s.find("## " + ten)
    if a < 0:
        k.loi.append(f"charter-v0.md thiếu mục '{ten}'")
        return
    b = s.find("\n## ", a + 3)
    doan = "\n".join(d for d in s[a:b if b > 0 else None].splitlines() if not d.lstrip().startswith(">"))
    if re.search(r"Điền ở Ngày|…|<\.\.\.>|<link ", doan):
        k.loi.append(f"charter-v0.md: mục '{ten}' chưa điền xong")
    else:
        k.dat.append(f"charter-v0.md: mục '{ten}' đã điền")


def canh_bao(k, out, nhan):
    for d in out.splitlines():
        if d.startswith("! "):
            k.canh_bao.append(f"{nhan}: " + d[2:])


def main(argv=None):
    for s in (sys.stdout, sys.stderr):
        try:
            s.reconfigure(encoding="utf-8")
        except (AttributeError, ValueError):
            pass
    ap = argparse.ArgumentParser(prog="python3 -m labkit", description="Kiểm hình thức bài Lab Ngày 11.")
    ap.add_argument("path", nargs="?", default=".")
    ap.add_argument("--capstone", action="store_true", help="kiểm thêm ma trận kiểm soát vòng đời và mục Ngày 11 của Charter")
    ap.add_argument("--phan-b", action="store_true", help="kiểm thêm Phần B: tra-loi.md và ket-qua/phan-b-*.md")
    a = ap.parse_args(argv)
    g = Path(a.path).resolve()
    k = KQ()
    try:
        out = kiem_script(g, k, "kiem_cong.py", "cong-phe-duyet.csv", "cong-phe-duyet.csv: năm cổng có bằng chứng và người ký hợp lệ")
        canh_bao(k, out, "cổng")
        out = kiem_script(g, k, "kiem_tai_hien.py", "tai-hien.csv", "tai-hien.csv: đủ tám dòng")
        canh_bao(k, out, "tái hiện")
        out = kiem_script(g, k, "kiem_vong_doi.py", "Lab 11", "nguong.csv, nhat-ky-giam-sat.csv, bao-cao-vong-doi.md: đủ, khớp ket-qua/")
        canh_bao(k, out, "Lab 11")
        kiem_trong(g, k, "ngay-11/lab-11.md")
        if a.phan_b:
            kiem_trong(g, k, "ngay-11/lab-11-phan-b/tra-loi.md")
            for ten in ("psi-null", "da-kiem", "cusum", "co-mau"):
                if not (g / "ket-qua" / f"phan-b-{ten}.md").is_file():
                    k.loi.append(f"thiếu ket-qua/phan-b-{ten}.md: chạy python3 scripts/kiem_dinh.py tat-ca")
        if a.capstone:
            kiem_charter(g, k)
            out = kiem_script(g, k, "kiem_ma_tran.py", "ma-tran-kiem-soat.csv", "ma-tran-kiem-soat.csv: tám kiểm soát có chủ, bằng chứng, tần suất")
            canh_bao(k, out, "ma trận")
    except (OSError, UnicodeError, subprocess.TimeoutExpired) as e:
        k.loi.append(f"Không chạy được bước kiểm tra: {e}")
    for s in k.dat:
        print("  ✓ " + s)
    for s in k.canh_bao:
        print("  ! " + s)
    for s in k.loi:
        print("  ✗ " + s)
    if k.loi:
        print(f"\nChưa đủ: {len(k.loi)} lỗi hình thức.")
        return 1
    print("\nSẵn sàng nộp" + (" cả phần capstone." if a.capstone else "."))
    return 0


if __name__ == "__main__":
    sys.exit(main())
