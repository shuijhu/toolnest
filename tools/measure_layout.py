"""量取各页面的实际布局盒子，找出「看起来怪」的地方到底有多怪。

为什么需要它
------------
肉眼截图只能看出"哪儿怪"，看不出"怪多少"。
AdSense 审核时人眼看到的是效果，但决定要不要改的是数值：
标题上方空了 370px、和正文左边线差 100px、某个块超出了容器 ——
这些都能量出来，就不该靠猜。

做法
----
1. 起一个本地静态服务器伺服 dist/（file:// 下 /styles.css 会 404）。
2. 在 dist/ 里临时写一个 _measure.html：它用 iframe 同源加载目标页，
   读完 iframe 里的 getBoundingClientRect 后把 JSON 写进 <pre id="out">。
3. 用 Edge 无头 --dump-dom 把这一页的 DOM 打印出来，从 <pre> 里抠 JSON。
4. 删掉临时的 _measure.html。

用法
----
    python tools/measure_layout.py                      # 量默认的几个页面
    python tools/measure_layout.py /tools/ /guides/     # 量指定路径
"""

from __future__ import annotations

import argparse
import http.server
import json
import re
import shutil
import socketserver
import subprocess
import sys
import threading
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DIST = ROOT / "dist"
EDGE_CANDIDATES = [
    r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
    r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
    r"C:\Program Files\Google\Chrome\Application\chrome.exe",
]

# 量这些元素：选择器 -> 报告里显示的名字
PROBES = [
    (".site-header", "header"),
    ("main", "main"),
    ("h1", "h1"),
    (".lede", "lede"),
    (".byline", "byline"),
    (".shot", "shot"),
    (".sources", "sources"),
    (".tool", "tool"),
    (".ad-slot", "ad-slot"),
    (".prose", "prose"),
    (".article-body", "article-body"),
    (".page-head", "page-head"),
    (".tool-grid", "tool-grid"),
    (".post-grid", "post-grid"),
    (".footer-grid", "footer-grid"),
    # 第十轮新增的索引页两栏：主列 / 右栏（署名卡）/ 出处块
    (".article-layout", "art-layout"),
    (".article-main", "art-main"),
    (".article-side", "art-side"),
    (".index-sources", "idx-sources"),
    (".tool-groups", "tool-groups"),
]

MEASURE_JS = r"""
const pre = document.getElementById("out");
const frame = document.getElementById("f");

function collect() {
  const doc = frame.contentDocument;
  const win = frame.contentWindow;
  if (!doc || !doc.body) {
    pre.textContent = "JSON_START" + JSON.stringify({error: "no document"}) + "JSON_END";
    return;
  }
  const wrap = doc.querySelector(".wrap");
  const wrapBox = wrap ? wrap.getBoundingClientRect() : null;
  const header = doc.querySelector(".site-header");
  const h1 = doc.querySelector("h1");

  // 1) 标题上方被什么东西顶下去了
  const gapTop = (header && h1)
    ? Math.round(h1.getBoundingClientRect().top - header.getBoundingClientRect().bottom)
    : null;

  // 2) 每个探针的盒子
  const boxes = {};
  for (const pair of PROBES) {
    const el = doc.querySelector(pair[0]);
    if (!el) continue;
    const r = el.getBoundingClientRect();
    boxes[pair[1]] = {
      left: Math.round(r.left), right: Math.round(r.right),
      top: Math.round(r.top + win.scrollY), h: Math.round(r.height),
    };
  }

  // 3) 谁跑出了 .wrap 的内容盒子（.wrap 有 20px 内边距）
    const bleed = [];
    if (wrapBox) {
      const inner = { l: wrapBox.left + 20, r: wrapBox.right - 20 };
      for (const el of doc.querySelectorAll("main *")) {
        const r = el.getBoundingClientRect();
        if (r.width === 0 || r.height === 0) continue;
        // .wrap 元素自己就是盒子，别拿它跟自己的内框比（里面可能有多个 .wrap）
        if (el.classList && el.classList.contains("wrap")) continue;
        if (r.left < inner.l - 1 || r.right > inner.r + 1) {
        const cs = win.getComputedStyle(el);
        if (cs.position === "absolute" || cs.position === "fixed") continue;
        bleed.push({
          tag: el.tagName.toLowerCase(),
          cls: (el.className || "").toString().slice(0, 48),
          left: Math.round(r.left), right: Math.round(r.right),
          over_left: Math.round(inner.l - r.left),
          over_right: Math.round(r.right - inner.r),
        });
      }
    }
  }

  const overflowX = doc.documentElement.scrollWidth - doc.documentElement.clientWidth;

  const result = {
    path: LOC,
    title: doc.title,
    docH: doc.documentElement.scrollHeight,
    gap_header_to_h1: gapTop,
    wrap: wrapBox ? {left: Math.round(wrapBox.left), right: Math.round(wrapBox.right)} : null,
    boxes: boxes,
    bleed: bleed.slice(0, 24),
    bleed_count: bleed.length,
    overflow_x: overflowX,
  };
  pre.textContent = "JSON_START" + JSON.stringify(result) + "JSON_END";
}

frame.addEventListener("load", function () { setTimeout(collect, 500); });
frame.src = LOC;
"""

HARNESS = (
    "<!doctype html><meta charset=utf-8>"
    "<pre id=out>pending</pre>"
    "<iframe id=f style='width:1280px;height:900px;border:0'></iframe>"
    "<script>\n"
    "const LOC = __LOC__;\n"
    "const PROBES = __PROBES__;\n"
    + MEASURE_JS +
    "\n</script>\n"
)


class _Handler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *a, **kw):
        super().__init__(*a, directory=str(DIST))

    def log_message(self, *a):  # 静音
        pass


def serve(port: int) -> socketserver.TCPServer:
    socketserver.TCPServer.allow_reuse_address = True
    httpd = socketserver.TCPServer(("127.0.0.1", port), _Handler)
    threading.Thread(target=httpd.serve_forever, daemon=True).start()
    return httpd


def find_edge() -> str | None:
    for p in EDGE_CANDIDATES:
        if Path(p).exists():
            return p
    return None


def dump_dom(edge: str, url: str, profile: Path, timeout: int = 90) -> str:
    cmd = [
        edge, "--headless=new", "--disable-gpu", "--no-sandbox",
        "--disable-crash-reporter", "--no-first-run", "--virtual-time-budget=9000",
        f"--user-data-dir={profile}", "--dump-dom", url,
    ]
    try:
        r = subprocess.run(cmd, check=False, timeout=timeout,
                           stdout=subprocess.PIPE, stderr=subprocess.DEVNULL)
        return r.stdout.decode("utf-8", "replace")
    except subprocess.TimeoutExpired:
        return ""


def measure(paths: list[str], port: int = 8799) -> list[dict]:
    edge = find_edge()
    if not edge:
        raise SystemExit("找不到 Edge/Chrome")
    if not DIST.exists():
        raise SystemExit("dist/ 不存在，先跑 python build.py")

    harness = DIST / "_measure.html"
    results: list[dict] = []
    httpd = serve(port)
    try:
        for p in paths:
            page = (HARNESS
                    .replace("__LOC__", json.dumps(p))
                    .replace("__PROBES__", json.dumps(PROBES)))
            harness.write_text(page, encoding="utf-8")
            profile = ROOT / ".edge-profile" / f"m-{int(time.time()*1000)}"
            profile.mkdir(parents=True, exist_ok=True)
            dom = dump_dom(edge, f"http://127.0.0.1:{port}/_measure.html", profile)
            shutil.rmtree(profile, ignore_errors=True)
            m = re.search(r"JSON_START(.*?)JSON_END", dom, re.S)
            if not m:
                results.append({"path": p, "error": "no measurement (页面没输出)"})
                continue
            raw = m.group(1)
            try:
                data = json.loads(raw)
            except json.JSONDecodeError:
                results.append({"path": p, "error": "bad json", "raw": raw[:200]})
                continue
            if isinstance(data, dict):
                results.append(data)
            else:
                results.append({"path": p, "error": f"unexpected {type(data).__name__}"})
    finally:
        httpd.shutdown()
        harness.unlink(missing_ok=True)
    return results


DEFAULT_PAGES = [
    "/", "/tools/", "/tools/invoice-generator/", "/guides/invoice-late-payment-guide/",
    "/compare/", "/categories/", "/about/", "/sources/",
]


def main(argv: list[str]) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("paths", nargs="*", default=[])
    args = ap.parse_args()
    pages = args.paths or DEFAULT_PAGES
    results = measure(pages)
    for r in results:
        if not isinstance(r, dict):
            continue
        if r.get("error"):
            print(f"\n=== {r.get('path')}  ERROR: {r['error']} {r.get('raw','')}")
            continue
        print(f"\n=== {r['path']}   {r['title'][:60]}")
        print(f"    页高 {r['docH']}px   横向溢出 {r['overflow_x']}px")
        print(f"    header 底 → h1 顶：{r['gap_header_to_h1']}px")
        w = r.get("wrap") or {}
        print(f"    .wrap 左边线 {w.get('left')} 右边线 {w.get('right')}")
        for name, b in r["boxes"].items():
            print(f"      {name:14s} left={b['left']:5d} right={b['right']:5d} h={b['h']:5d}")
        if r["bleed_count"]:
            print(f"    超出 .wrap 内容盒的元素：{r['bleed_count']} 个")
            for b in r["bleed"][:10]:
                print(f"      {b['tag']}.{b['cls'][:32]:32s} 越左 {b['over_left']:5d} 越右 {b['over_right']:5d}")
        else:
            print("    超出 .wrap 内容盒的元素：0")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
