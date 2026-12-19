"""用 Edge 无头浏览器 dump 渲染后的 DOM（JS 已执行），用于快速校验工具计算结果。

用法：
    python tools/dumpdom.py http://127.0.0.1:8080/tools/vat-calculator/ --grep "vat-"
输出：命中的元素 id 及其文本。

比截图快得多，适合回归校验每个工具的默认状态与交互状态。
"""

from __future__ import annotations

import argparse
import json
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


def dump_dom(url: str, budget: int = 5000) -> str:
    edge = find_edge()
    if not edge:
        raise SystemExit("找不到 Edge/Chrome")
    profile = ROOT / ".edge-profile" / f"dump-{int(time.time() * 1000)}"
    profile.mkdir(parents=True, exist_ok=True)
    cmd = [
        edge, "--headless=new", "--disable-gpu", "--no-sandbox",
        "--disable-crash-reporter", "--no-first-run",
        f"--virtual-time-budget={budget}",
        f"--user-data-dir={profile}",
        "--dump-dom", url,
    ]
    try:
        out = subprocess.run(cmd, check=False, timeout=120,
                             stdout=subprocess.PIPE, stderr=subprocess.DEVNULL)
        return out.stdout.decode("utf-8", "replace")
    except subprocess.TimeoutExpired:
        return ""
    finally:
        shutil.rmtree(profile, ignore_errors=True)


def grab(html: str, ids: list[str]) -> dict[str, str]:
    out: dict[str, str] = {}
    for i in ids:
        m = re.search(r'id="' + re.escape(i) + r'"[^>]*>(.*?)</', html, re.S)
        out[i] = re.sub(r"<[^>]+>", "", m.group(1)).strip() if m else "<missing>"
    return out


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("url")
    ap.add_argument("--ids", default="", help="逗号分隔的元素 id")
    ap.add_argument("--grep", default="", help="正则：抓取匹配到的元素 id=值")
    ap.add_argument("--text", default="", help="正则：抓取匹配到的整段文本")
    ap.add_argument("--script", default="", help="JSON: 在页面加载前执行的 JS（用于交互态）")
    ap.add_argument("--dump", action="store_true", help="输出完整 DOM")
    args = ap.parse_args()

    html = dump_dom(args.url)
    if not html:
        print("DOM dump 失败")
        return 1

    if args.ids:
        print(json.dumps(grab(html, [s.strip() for s in args.ids.split(",") if s.strip()]),
                         ensure_ascii=False, indent=2))
    if args.grep:
        pat = re.compile(args.grep)
        for m in re.finditer(r'id="([^"]+)"[^>]*>([^<]{0,200})<', html):
            if pat.search(m.group(1)):
                print(f"{m.group(1)} = {m.group(2).strip()}")
    if args.text:
        pat = re.compile(args.text, re.S)
        for m in pat.finditer(html):
            t = re.sub(r"<[^>]+>", " ", m.group(0))
            t = re.sub(r"\s+", " ", t).strip()
            print(t[:400])
    if args.dump:
        print(html)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
