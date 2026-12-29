import re
import urllib.request
import concurrent.futures

UA = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) Chrome/131"}


def get(u):
    try:
        r = urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=25)
        return u, r.status, r.read().decode("utf-8", "ignore")
    except Exception as exc:
        return u, getattr(exc, "code", 0), ""


xml = urllib.request.urlopen(
    urllib.request.Request("https://toolsnest.site/sitemap.xml", headers=UA), timeout=25
).read().decode()
urls = re.findall(r"<loc>(.*?)</loc>", xml)

noindex = []
robots_vals = set()
with concurrent.futures.ThreadPoolExecutor(max_workers=10) as ex:
    for u, s, h in ex.map(get, urls):
        for m in re.findall(r"<meta[^>]+name=[\"']robots[\"'][^>]*content=[\"']([^\"']*)", h, re.I):
            robots_vals.add(m.strip())
        if re.search(r"noindex", h, re.I):
            noindex.append(u)

print("meta robots 取值集合:", robots_vals)
print("含 noindex 的页面:", len(noindex), noindex[:5])
lastmod = re.findall(r"<lastmod>(.*?)</lastmod>", xml)
print("sitemap lastmod 最新:", max(lastmod) if lastmod else "N/A")
print("sitemap lastmod 最旧:", min(lastmod) if lastmod else "N/A")
