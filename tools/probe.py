"""交互态探针：给已构建的工具页注入一段脚本（改值 / 点按钮），再 dump 渲染结果。

用途：对计算类工具做回归校验 —— 默认态已由 dumpdom.py 覆盖，本脚本覆盖交互态
（切换国家预���、填入额外还款、输入非法 JSON 等）。

用法：
    python tools/probe.py vat-calculator --set vat-rate=19 --set vat-country=19 \
        --ids vat-gross,vat-net,vat-tax,vat-share

    python tools/probe.py json-formatter --set json-input={"a":1,} --click json-format \
        --ids json-valid,json-status

参数：
    --set  id=value    设置输入框/下拉框的值并派发 input + change 事件
    --click id         点击按钮
    --ids  a,b,c       收集这些 id 的文本
    --sel  css         收集匹配元素的文本（可重复）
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
DIST = ROOT / "dist"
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


def js_str(v: str) -> str:
    return json.dumps(v, ensure_ascii=False)


def build_probe_html(page: Path, sets: list[tuple[str, str]], clicks: list[str],
                     ids: list[str], sels: list[str]) -> Path:
    html = page.read_text(encoding="utf-8")
    acts = []
    for eid, val in sets:
        acts.append(
            "try{var el=document.getElementById(%s);"
            "if(!el){throw new Error('missing element '+%s);}"
            "el.value=%s;"
            "el.dispatchEvent(new Event('input',{bubbles:true}));"
            "el.dispatchEvent(new Event('change',{bubbles:true}));"
            "}catch(e){window.__probeErr=(window.__probeErr||[]);window.__probeErr.push(String(e));}"
            % (js_str(eid), js_str(eid), js_str(val)))
    for eid in clicks:
        acts.append(
            "try{var b=document.getElementById(%s);if(!b)throw new Error('missing button '+%s);"
            "b.click();}catch(e){window.__probeErr=(window.__probeErr||[]);window.__probeErr.push(String(e));}"
            % (js_str(eid), js_str(eid)))

    probe_js = """
<script>
(function(){
  function collect(){
    var out = {};
    try{
      /*__IDS__*/
      /*__SELS__*/
      out.__errors = window.__probeErr || [];
    }catch(e){ out.__fatal = String(e); }
    var pre=document.createElement('pre');
    pre.id='__probe';
    pre.textContent=JSON.stringify(out,null,2);
    document.body.appendChild(pre);
  }
  window.addEventListener('load', function(){
    setTimeout(function(){
      try{ /*__ACTS__*/ }catch(e){ window.__probeErr=(window.__probeErr||[]);window.__probeErr.push(String(e)); }
      setTimeout(collect, 200);
    }, 150);
  });
})();
</script>
"""
    probe_js = probe_js.replace(
        "/*__IDS__*/",
        "\n      ".join(
            "out[%s]=(document.getElementById(%s)||{textContent:'<missing>'}).textContent.trim();"
            % (js_str(i), js_str(i)) for i in ids),
    )
    probe_js = probe_js.replace(
        "/*__SELS__*/",
        "\n      ".join(
            "document.querySelectorAll(%s).forEach(function(n,i){out[%s+'#'+i]=n.textContent.trim().replace(/\\s+/g,' ');});"
            % (js_str(s), js_str(s)) for s in sels),
    )
    probe_js = probe_js.replace("/*__ACTS__*/", "\n      ".join(acts))

    out = html.replace("</body>", probe_js + "\n</body>")
    target = DIST / "_probe" / (page.parent.name + ".html")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(out, encoding="utf-8")
    return target


def dump_dom(url: str, budget: int = 6000) -> str:
    edge = find_edge()
    if not edge:
        raise SystemExit("找不到 Edge/Chrome")
    profile = ROOT / ".edge-profile" / f"probe-{int(time.time() * 1000)}"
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


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("slug")
    ap.add_argument("--set", action="append", default=[], dest="sets")
    ap.add_argument("--setfile", action="append", default=[], dest="setfiles")
    ap.add_argument("--click", action="append", default=[], dest="clicks")
    ap.add_argument("--ids", default="")
    ap.add_argument("--sel", action="append", default=[], dest="sels")
    ap.add_argument("--port", default="8080")
    args = ap.parse_args()

    page = DIST / "tools" / args.slug / "index.html"
    if not page.exists():
        print(f"找不到页面 {page}")
        return 1

    sets = []
    for s in args.sets:
        if "=" not in s:
            print(f"--set 需要 id=value 形式：{s}")
            return 1
        k, v = s.split("=", 1)
        sets.append((k.strip(), v))
    for s in args.setfiles:
        if "=" not in s:
            print(f"--setfile 需要 id=path 形式：{s}")
            return 1
        k, p = s.split("=", 1)
        fp = Path(p)
        if not fp.exists():
            print(f"找不到文件 {fp}")
            return 1
        sets.append((k.strip(), fp.read_text(encoding="utf-8")))
    ids = [i.strip() for i in args.ids.split(",") if i.strip()]

    target = build_probe_html(page, sets, args.clicks, ids, args.sels)
    url = f"http://127.0.0.1:{args.port}/_probe/{args.slug}.html"
    html = dump_dom(url)
    m = re.search(r'id="__probe"[^>]*>(.*?)</pre>', html, re.S)
    if not m:
        print("探针未输出（页面可能没跑起来）")
        return 1
    text = m.group(1)
    text = text.replace("&quot;", '"').replace("&lt;", "<").replace("&gt;", ">").replace("&amp;", "&")
    try:
        data = json.loads(text)
    except json.JSONDecodeError:
        print(text[:2000])
        return 1
    for k, v in data.items():
        if k.startswith("__"):
            continue
        print(f"{k} = {v}")
    if data.get("__errors"):
        print(f"ERRORS: {data['__errors']}")
    if data.get("__fatal"):
        print(f"FATAL: {data['__fatal']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
