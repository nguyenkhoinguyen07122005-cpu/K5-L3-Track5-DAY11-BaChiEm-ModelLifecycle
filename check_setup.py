#!/usr/bin/env python3
"""Kiểm máy trước buổi Ngày 11: Python, các file của lab, chạy thử các script. In "Sẵn sàng" là xong."""
import subprocess
import sys
from pathlib import Path

try:
    sys.stdout.reconfigure(encoding="utf-8")
except (AttributeError, ValueError):
    pass
G = Path(__file__).resolve().parent
ok = True
if sys.version_info < (3, 9):
    print(f"✗ Cần Python 3.9 trở lên, máy đang có {sys.version.split()[0]}"); ok = False
else:
    print(f"✓ Python {sys.version.split()[0]}")
for f in ["du-lieu/ho-so-huan-luyen.csv", "du-lieu/nhat-ky-van-hanh.csv", "du-lieu/nhat-ky-thay-doi.csv", "du-lieu/driverfast-v2.txt",
          "du-lieu/vai-tro.csv", "du-lieu/bang-chung.csv", "du-lieu/tranh-chap.md", "du-lieu/ba-bieu-do.md",
          "du-lieu/tom-tat-vong-doi-mo-hinh.md", "ngay-11/cong-phe-duyet.csv", "ngay-11/tai-hien.csv", "ngay-11/nguong.csv",
          "ngay-11/nhat-ky-giam-sat.csv", "ngay-11/bao-cao-vong-doi.md", "capstone/khung-ai/ma-tran-kiem-soat.csv"]:
    if not (G / f).exists():
        print(f"✗ Thiếu {f}"); ok = False
for s in ["kiem_cong.py", "kiem_tai_hien.py", "kiem_nguong.py", "kiem_vong_doi.py", "kiem_ma_tran.py"]:
    r = subprocess.run([sys.executable, "-X", "utf8", str(G / "scripts" / s)], cwd=G, capture_output=True, encoding="utf-8")
    if "Traceback" in (r.stdout + r.stderr):
        print(f"✗ scripts/{s} lỗi:\n{r.stderr[-400:]}"); ok = False
    else:
        print(f"✓ scripts/{s} chạy được")
r = subprocess.run([sys.executable, "-X", "utf8", str(G / "scripts" / "huan_luyen.py"), "--ten", "kiemtra", "--cau-hinh", "du-lieu/driverfast-v2.txt"],
                   cwd=G, capture_output=True, encoding="utf-8", timeout=120)
if r.returncode:
    print(f"✗ scripts/huan_luyen.py lỗi:\n{(r.stdout + r.stderr)[-400:]}"); ok = False
else:
    print("✓ scripts/huan_luyen.py huấn luyện thử được (khoảng 5 giây)")
for f in ("kiemtra-du-doan.csv", "kiemtra-mo-hinh.json"):
    try:
        (G / "ket-qua" / f).unlink()
    except OSError:
        pass
print("\nSẵn sàng" if ok else "\nChưa sẵn sàng: xem các dòng ✗ ở trên.")
sys.exit(0 if ok else 1)
