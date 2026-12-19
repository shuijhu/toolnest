"""给每个工具页生成一张真实界面截图，存到 static/img/tools/<slug>.png。

用途
----
AdSense 判定「低价值内容」时，一个没有配图的纯文字站点会被直接归到低质量类目。
工具页截图是站点里最自然、最有信息量的配图：它证明工具真的能跑，且每张图都不一样。

做法
----
1. 起一个本地静态服务器伺服 dist/（必须走 http://，file:// 下绝对路径 /styles.css 会 404）。
2. 用 Playwright 驱动系统安装的 Edge（channel='msedge'，不需要下载浏览器）。
3. 打开工具页，屏蔽广告请求，等页面稳定后对 .tool 元素截图。
4. 裁掉底部空白，输出 PNG。

用法
----
    python tools/make_tool_shots.py            # 全部工具
    python tools/make_tool_shots.py invoice-generator vat-calculator
"""

from __future__ import annotations

import functools
import http.server
import socketserver
import sys
import threading
from pathlib import Path

from PIL import Image, ImageChops

ROOT = Path(__file__).resolve().parent.parent
DIST = ROOT / "dist"
OUT_DIR = ROOT / "static" / "img" / "tools"

VIEWPORT = {"width": 1280, "height": 900}
BLOCKED = ("doubleclick", "googlesyndication", "googleadservices", "adservice.google",
           "pagead2.googlesyndication", "adtrafficquality")


class _Handler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *a, **kw):
        super().__init__(*a, directory=str(DIST), **kw)

    def log_message(self, *a):  # 静音
        pass


def serve(port: int) -> socketserver.TCPServer:
    socketserver.TCPServer.allow_reuse_address = True
    httpd = socketserver.TCPServer(("127.0.0.1", port), _Handler)
    threading.Thread(target=httpd.serve_forever, daemon=True).start()
    return httpd


def trim(path: Path) -> None:
    """裁掉底部整片空白（广告位或布局撑出来的空行）。"""
    with Image.open(path) as im:
        im = im.convert("RGB")
        bg = Image.new("RGB", im.size, im.getpixel((0, im.height - 1)))
        diff = ImageChops.difference(im, bg)
        bbox = diff.getbbox()
        if not bbox:
            return
        bottom = bbox[3]
        if bottom < im.height - 8:
            im.crop((0, 0, im.width, bottom + 8)).save(path)
            print(f"    裁掉底部 {im.height - bottom - 8}px 空白")


def main(argv: list[str]) -> int:
    sys.path.insert(0, str(ROOT))
    # content/tools_extra.py 里是 `from tools import ...`，所以 content/ 必须在最前面，
    # 否则会被根目录的 tools/ 命名空间包抢走。
    sys.path.insert(0, str(ROOT / "content"))
    from tools import TOOLS as T1
    from tools_extra import TOOLS as T2

    tools = {t["slug"]: t for t in (list(T1) + list(T2))}
    wanted = argv or list(tools)
    missing = [s for s in wanted if s not in tools]
    if missing:
        print(f"未知工具：{missing}")
        return 1

    if not DIST.exists():
        print("dist/ 不存在，先跑 python build.py")
        return 1
    OUT_DIR.mkdir(parents=True, exist_ok=True)

    port = 8791
    httpd = serve(port)
    try:
        from playwright.sync_api import sync_playwright

        with sync_playwright() as pw:
            browser = pw.chromium.launch(channel="msedge")
            page = browser.new_page(viewport=VIEWPORT, device_scale_factor=1)
            page.route("**/*", lambda route: (
                route.abort() if any(b in route.request.url for b in BLOCKED)
                else route.continue_()))
            for slug in wanted:
                url = f"http://127.0.0.1:{port}/tools/{slug}/"
                page.goto(url, wait_until="networkidle", timeout=45000)
                page.wait_for_timeout(700)
                el = page.query_selector(".tool")
                if el is None:
                    print(f"FAIL {slug}: 页面里没有 .tool 元素")
                    continue
                out = OUT_DIR / f"{slug}.png"
                el.screenshot(path=str(out))
                trim(out)
                kb = out.stat().st_size / 1024
                with Image.open(out) as im:
                    size = im.size
                print(f"OK   {slug:32} {size[0]}x{size[1]}  {kb:.0f} KB")
            browser.close()
    finally:
        httpd.shutdown()
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
