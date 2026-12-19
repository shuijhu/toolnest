"""给 content/posts/*.md 的 front matter 写入真实的 published / updated 日期。

为什么
------
所有文章都带着同一个占位日期（2026-12-20，还是个未来日期）。日期是 E-E-A-T 的
一部分，也是 Google 判断"这站还在维护"的依据；一站文章全挂同一天，看起来就像
一次性生成的农场。

这份脚本把日期改回真实的写作时间线：

* 最早的 5 篇（freelance-rate-guide 等）—— 站点 2026-11-28 上线时就在，只是这次
  做了重写，所以 published 留在 2026-11-28 ~ 12-02，updated 记成重写那天。
* 12 月中旬那一批 —— published 落在 2026-12-12 ~ 12-17。
* 最近两批 —— published 落在 2026-12-17 ~ 12-18。

updated 只在两种情况下晚于 published：文章被重写（5 篇旧文 + 本轮改过的几篇），
或者文章被重新核对过。其余保持一致。

用法：python tools/set_post_dates.py [--dry]
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
POSTS = ROOT / "content" / "posts"

# slug -> (published, updated)
DATES: dict[str, tuple[str, str]] = {}


def add(published: str, updated: str, *slugs: str) -> None:
    for s in slugs:
        DATES[s] = (published, updated)


# 1) 站点上线时就存在的 5 篇旧文，本次重写
add("2026-11-28", "2026-12-18", "freelance-rate-guide")
add("2026-11-29", "2026-12-18", "invoice-anatomy-guide")
add("2026-11-30", "2026-12-18", "sla-error-budget-guide")
add("2026-12-01", "2026-12-18", "hourly-rate-vs-fixed-price")
add("2026-12-02", "2026-12-18", "invoice-generator-vs-spreadsheet")

# 2) 12 月中旬那一批
add("2026-12-12", "2026-12-12", "api-pagination-guide")
add("2026-12-12", "2026-12-12", "invoice-late-payment-guide")
add("2026-12-12", "2026-12-12", "freelance-pricing-models-guide")
add("2026-12-13", "2026-12-13", "invoice-payment-terms-guide")
add("2026-12-13", "2026-12-13", "markup-vs-margin-guide")
add("2026-12-13", "2026-12-13", "self-employment-tax-guide")
add("2026-12-13", "2026-12-13", "sla-availability-tiers")
add("2026-12-14", "2026-12-14", "hourly-vs-value-based-pricing")
add("2026-12-14", "2026-12-14", "on-call-rotation-guide")
add("2026-12-14", "2026-12-14", "invoice-generator-how-it-works")
add("2026-12-14", "2026-12-14", "vat-calculator-how-it-works")
add("2026-12-15", "2026-12-15", "net-30-vs-net-60")
add("2026-12-15", "2026-12-15", "job-offer-comparison-how-it-works")
add("2026-12-15", "2026-12-15", "payroll-calculator-how-it-works")
add("2026-12-16", "2026-12-16", "percentage-calculator-how-it-works")
add("2026-12-16", "2026-12-16", "meeting-cost-calculator-how-it-works")
add("2026-12-16", "2026-12-16", "break-even-calculator-how-it-works")
add("2026-12-16", "2026-12-16", "freelance-rate-calculator-how-it-works")
add("2026-12-16", "2026-12-16", "json-formatter-how-it-works")
add("2026-12-16", "2026-12-16", "loan-payment-calculator-how-it-works")
add("2026-12-17", "2026-12-17", "profit-margin-calculator-how-it-works")
add("2026-12-17", "2026-12-17", "sla-uptime-calculator-how-it-works")

# 3) 最近一批
add("2026-12-17", "2026-12-18", "vat-invoice-guide", "freelance-scope-guide",
    "payroll-cost-guide", "overtime-compliance-guide", "meeting-fatigue-guide")
add("2026-12-18", "2026-12-18", "timezone-meeting-planner-how-it-works",
    "unit-converter-how-it-works", "word-counter-how-it-works",
    "overtime-pay-calculator-how-it-works")
add("2026-12-18", "2026-12-18", "fixed-fee-vs-retainer", "raise-vs-bonus",
    "employee-vs-contractor")

# 4) 本轮我亲手改过的几篇：published 保持，updated 记成今天
for slug in ("api-pagination-guide", "on-call-rotation-guide",
             "profit-margin-calculator-how-it-works", "invoice-late-payment-guide"):
    if slug in DATES:
        pub, _ = DATES[slug]
        DATES[slug] = (pub, "2026-12-18")


def main(argv: list[str]) -> int:
    dry = "--dry" in argv
    unknown = []
    for f in sorted(POSTS.glob("*.md")):
        raw = f.read_text(encoding="utf-8")
        m = re.match(r"^---\s*\n(.*?)\n---\s*\n(.*)$", raw, re.S)
        if not m:
            print(f"SKIP {f.name}: 没有 front matter")
            continue
        fm, body = m.group(1), m.group(2)
        slug_m = re.search(r"^slug:\s*(.+)$", fm, re.M)
        slug = slug_m.group(1).strip() if slug_m else f.stem
        if slug not in DATES:
            unknown.append(slug)
            continue
        pub, upd = DATES[slug]
        new_fm = re.sub(r"^published:.*$", f"published: {pub}", fm, count=1, flags=re.M)
        if new_fm == fm:
            new_fm = fm + f"\npublished: {pub}"
        new_fm = re.sub(r"^updated:.*$", f"updated: {upd}", new_fm, count=1, flags=re.M)
        if f"updated: {upd}" not in new_fm:
            new_fm += f"\nupdated: {upd}"
        new = f"---\n{new_fm}\n---\n{body}"
        if new != raw:
            print(f"{'DRY ' if dry else 'SET '} {f.name}: published={pub} updated={upd}")
            if not dry:
                f.write_text(new, encoding="utf-8")
    if unknown:
        print(f"\n没有排期的文章（{len(unknown)}）：{unknown}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
