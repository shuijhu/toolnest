import re
import urllib.request
import concurrent.futures
from collections import Counter

UA = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) Chrome/131"}
BASE = "https://toolsnest.site"


def get(u):
    try:
        r = urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=25)
        return u, r.status, r.read().decode("utf-8", "ignore")
    except urllib.error.HTTPError as exc:
        return u, exc.code, ""
    except Exception:
        return u, 0, ""


xml = urllib.request.urlopen(
    urllib.request.Request(BASE + "/sitemap.xml", headers=UA), timeout=25
).read().decode()
pages = re.findall(r"<loc>(.*?)</loc>", xml)

internal = Counter()
page_links = {}
with concurrent.futures.ThreadPoolExecutor(max_workers=10) as ex:
    for u, s, h in ex.map(get, pages):
        if s != 200:
            continue
        links = set(re.findall(r'<a[^>]+href="(/[^"#]*)"', h))
        page_links[u] = links
        for l in links:
            internal[l] += 1

targets = sorted(internal)
print("站内链接目标数:", len(targets))
bad = []
with concurrent.futures.ThreadPoolExecutor(max_workers=12) as ex:
    for u, s, h in ex.map(get, [BASE + t for t in targets]):
        if s != 200:
            bad.append((u, s, internal[u.replace(BASE, "")]))
print("失效站内链接:", len(bad))
for u, s, c in bad[:25]:
    print(f"  {s}  被引用 {c} 次  {u}")
