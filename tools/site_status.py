#!/usr/bin/env python3
"""生产站全量状态体检：抓 sitemap 里所有 URL，检查状态码、标题重复、h1、canonical、description。

用法：python tools/site_status.py [--url https://toolsnest.site] [--limit N]
"""
import argparse
import collections
import concurrent.futures
import re
import sys
import urllib.request

UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/131 Safari/537.36"


def fetch(url, timeout=25):
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "text/html,*/*"})
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            return url, resp.status, resp.read().decode("utf-8", "ignore")
    except urllib.error.HTTPError as exc:
        return url, exc.code, ""
    except Exception:
        return url, 0, ""


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--url", default="https://toolsnest.site")
    ap.add_argument("--limit", type=int, default=0)
    args = ap.parse_args()

    base = args.url.rstrip("/")
    _, _, xml = fetch(base + "/sitemap.xml")
    urls = re.findall(r"<loc>(.*?)</loc>", xml)
    if args.limit:
        urls = urls[: args.limit]
    print(f"site: {base}")
    print(f"sitemap urls: {len(urls)}")

    rows = []
    with concurrent.futures.ThreadPoolExecutor(max_workers=10) as ex:
        for u, s, h in ex.map(fetch, urls):
            rows.append((u, s, h))

    bad = [(u, s) for u, s, h in rows if s != 200]
    print(f"非 200: {len(bad)} {bad[:8]}")

    titles = collections.Counter()
    no_h1, multi_h1, no_canon, thin_desc, no_adsense = [], [], [], [], []
    for u, s, h in rows:
        if s != 200:
            continue
        t = re.search(r"<title>(.*?)</title>", h, re.S)
        titles[t.group(1).strip() if t else "(no title)"] += 1
        n = len(re.findall(r"<h1[\s>]", h))
        if n == 0:
            no_h1.append(u)
        elif n > 1:
            multi_h1.append((u, n))
        if not re.search(r'rel=["\']canonical', h):
            no_canon.append(u)
        d = re.search(r'<meta name=["\']description["\'][^>]*content=["\'](.*?)["\']', h, re.S)
        if not d or len(d.group(1).strip()) < 40:
            thin_desc.append(u)
        if "ca-pub-6059912414985114" not in h:
            no_adsense.append(u)

    dups = [(t, c) for t, c in titles.items() if c > 1]
    print(f"标题重复: {len(dups)} {dups[:5]}")
    print(f"无 h1: {len(no_h1)} {no_h1[:5]}")
    print(f"多个 h1: {len(multi_h1)} {multi_h1[:5]}")
    print(f"无 canonical: {len(no_canon)} {no_canon[:5]}")
    print(f"描述缺失或过短: {len(thin_desc)} {thin_desc[:5]}")
    print(f"缺 AdSense 脚本: {len(no_adsense)} {no_adsense[:5]}")

    problems = len(bad) + len(dups) + len(no_h1) + len(multi_h1) + len(no_canon) + len(thin_desc)
    print("---")
    print("全部通过" if problems == 0 else f"发现 {problems} 处问题")
    return 0 if problems == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
