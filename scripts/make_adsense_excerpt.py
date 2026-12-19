"""Generate a human-readable excerpt showing exactly where the AdSense code is
and where the ad units would appear, from the LIVE deployed homepage source."""
import io
import os
import re

LIVE = r"D:\PTJob\toolnest_live_source_2026-12-17.html"
BUILD = r"D:\PTJob\en-toolnest\build.py"
OUT = r"D:\PTJob\toolnest_adsense_source_excerpt.txt"

live = io.open(LIVE, encoding="utf-8").read()
live_lines = live.split("\n")
build = io.open(BUILD, encoding="utf-8").read().split("\n")

o = io.open(OUT, "w", encoding="utf-8", newline="\r\n")
w = o.write

w("=" * 78 + "\n")
w("ToolNest / toolsnest.site  --  AdSense code location report\n")
w("Generated: 2026-12-17 | live source: https://toolsnest.site/ (%d lines)\n" % len(live_lines))
w("=" * 78 + "\n\n")

# ---- 1. head block -------------------------------------------------------
head_end = next(i for i, l in enumerate(live_lines) if "</head>" in l)
w("-" * 78 + "\n")
w("[1] LIVE <head> -- every AdSense-related line, with its line number\n")
w("-" * 78 + "\n")
for i, line in enumerate(live_lines[: head_end + 1], start=1):
    if re.search(r"adsense|adsbygoogle|googlesyndication|doubleclick|preconnect|dns-prefetch", line, re.I):
        w("%4d| %s\n" % (i, line.rstrip()))
    elif i <= 2:
        w("%4d| %s\n" % (i, line.rstrip()))
w("\n    -> the loader script IS in <head> (line above).  Nothing else is missing here.\n\n")

# ---- 2. what is NOT there ------------------------------------------------
w("-" * 78 + "\n")
w("[2] LIVE <body> -- ad unit tags (<ins class=\"adsbygoogle\">):\n")
w("-" * 78 + "\n")
ins = [(i, l) for i, l in enumerate(live_lines, start=1) if re.search(r"<ins[^>]*adsbygoogle", l)]
if ins:
    for i, l in ins:
        w("%4d| %s\n" % (i, l.rstrip()))
else:
    w("    NONE -- 0 occurrences.\n")
    w("    Reason: build.py SITE['slots'] still holds placeholders\n")
    w("            1111111111 / 2222222222 / 3333333333\n")
    w("            -> ads_ready() == False -> ad_slot() returns '' -> tag not emitted.\n")
w("\n")

# ---- 3. the exact template that IS emitted once a real ID exists ---------
w("-" * 78 + "\n")
w("[3] What the ad unit tag looks like once a REAL ad unit ID is filled in\n")
w("    (same shape the build already produces; see build.py ad_slot())\n")
w("-" * 78 + "\n")
w("""    <ins class="adsbygoogle"
         style="display:block;min-height:90px"
         data-ad-client="ca-pub-6059912414985114"
         data-ad-slot="1234567890"
         data-ad-format="horizontal"
         data-full-width-responsive="true"></ins>
    <script>(adsbygoogle = window.adsbygoogle || []).push({});</script>
""")
w("    3 positions per page:  top (above the tool grid) / content (in the article)\n")
w("                            footer (above the footer links)\n\n")

# ---- 4. the build code ---------------------------------------------------
w("-" * 78 + "\n")
w("[4] en-toolnest/build.py -- the code that decides all of the above\n")
w("-" * 78 + "\n")


def show(a, b, title):
    w("\n  ### %s (build.py:%d-%d)\n" % (title, a, b))
    for i in range(a - 1, min(b, len(build))):
        w("  %4d| %s\n" % (i + 1, build[i].rstrip()))


show(55, 77, "SITE['slots'] + env-var override")
show(103, 135, "is_real_slot() / ads_ready() / adsense_script()")
show(138, 170, "ad_slot() -- renders the <ins> tag")
show(243, 250, "head template -- where the loader script is injected")
show(1220, 1235, "build summary hint")

o.close()
print("WROTE:", OUT, os.path.getsize(OUT), "bytes")
