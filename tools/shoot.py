"""用 Edge 无头浏览器给站点截图（本地 http 服务下），用于排版自检。

用法：
    python tools/shoot.py http://127.0.0.1:8099/ --out _preview/home.png --height 1400

注意：Edge/Chrome 在 Windows 上的**最小窗口宽度约 500px**，小于这个值的 --window-size
会被裁切而不是真正缩小视口 —— 用 390 截图会看到"右边被切断"的假象。
要验窄屏，请用 500 及以上宽度。
"""

from __future__ import annotations

import argparse
import re
import shutil
import subprocess
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
EDGE_CANDIDATES = [
    r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
    r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
    r"C:\Program Files\Google\Chrome\Application\chrome.exe",
]


def find_edge() -> str | None:
    for p in EDGE_CANDIDATES:
        if Path(p).exists():
            return p
    return None


def shoot(url: str, out: Path, height: int, width: int) -> bool:
    edge = find_edge()
    if not edge:
        print("找不到 Edge/Chrome")
        return False
    profile = ROOT / ".edge-profile" / f"run-{int(time.time() * 1000)}"
    profile.mkdir(parents=True, exist_ok=True)
    cmd = [
        edge, "--headless=new", "--disable-gpu", "--no-sandbox", "--hide-scrollbars",
        "--disable-crash-reporter", "--no-first-run", "--virtual-time-budget=4000",
        f"--user-data-dir={profile}",
        f"--window-size={width},{height}",
        f"--screenshot={out}",
        url,
    ]
    try:
        subprocess.run(cmd, check=False, timeout=90,
                       stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    except subprocess.TimeoutExpired:
        print("截图超时")
        return False
    finally:
        shutil.rmtree(profile, ignore_errors=True)
    # 0 字节 = 写进了 NTFS 备用数据流（文件名带冒号）或者真的截屏失败
    return out.exists() and out.stat().st_size > 1024


def slugify(url: str, index: int) -> str:
    """把 URL 变成安全的文件名。

    注意：Windows 文件名不能含 `:` —— `http://127.0.0.1:8080/` 的端口号会写进
    NTFS 备用数据流，结果是一个 0 字节的假 PNG。所以这里必须把端口和非法字符换掉。
    """
    tail = url.rstrip("/").split("/")[-1]
    tail = tail.split(":")[-1] or tail          # 去掉 :8080 端口
    tail = re.sub(r"[^\w\-.]+", "-", tail).strip("-.")
    return tail or f"page{index}"


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("urls", nargs="+")
    ap.add_argument("--out", default="_preview")
    ap.add_argument("--name", default="", help="单 URL 时指定输出文件名（不含扩展名）")
    ap.add_argument("--height", type=int, default=1400)
    ap.add_argument("--width", type=int, default=1280)
    args = ap.parse_args()

    out_dir = Path(args.out)
    if not out_dir.is_absolute():
        out_dir = ROOT / out_dir
    out_dir.mkdir(parents=True, exist_ok=True)

    for i, url in enumerate(args.urls):
        name = args.name if (args.name and len(args.urls) == 1) else slugify(url, i)
        out = out_dir / f"{name}.png"
        ok = shoot(url, out, args.height, args.width)
        print(("OK   " if ok else "FAIL ") + f"{url} -> {out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
