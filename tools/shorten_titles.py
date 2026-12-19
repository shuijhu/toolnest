"""把过长的文章标题缩短到 <=65 字符（含 " | ToolNest" 后缀）。

Google 的 SERP 在约 60–65 个字符处截断标题，后面的 " | ToolNest" 会被切掉，
长标题真正被看到的是前半句。这里把几个明显超长的标题改短，保持信息量不丢。

用法：python tools/shorten_titles.py [--dry]
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
POSTS = ROOT / "content" / "posts"
SUFFIX = " | ToolNest"

TITLES: dict[str, str] = {
    "hourly-rate-vs-fixed-price": "Hourly vs Fixed Price: Scope, Estimate, Risk Transfer",
    "hourly-vs-value-based-pricing": "Hourly vs Value-Based Pricing: When the Meter Stops",
    "invoice-generator-vs-spreadsheet": "Invoice Generator vs Spreadsheet: Which Fits You",
    "net-30-vs-net-60": "Net 30 vs Net 60: Cash Flow Against Client Confidence",
    "freelance-pricing-models-guide": "Hourly, Fixed or Value-Based: Models That Scale",
    "invoice-anatomy-guide": "Invoice Anatomy: The Fields Buyers Check First",
    "markup-vs-margin-guide": "Markup vs Margin: The Confusion That Costs Money",
    "meeting-fatigue-guide": "Meeting Fatigue: What a Meeting Costs",
    "self-employment-tax-guide": "Self-Employment Tax and Quarterly Estimates",
    "break-even-calculator-how-it-works": "How the Break-Even Calculator Splits Fixed Costs",
    "freelance-rate-calculator-how-it-works": "How the Freelance Rate Calculator Builds a Rate",
    "job-offer-comparison-how-it-works": "How the Job Offer Tool Values Equity and Bonus",
    "loan-payment-calculator-how-it-works": "How the Loan Payment Calculator Builds Amortization",
    "payroll-calculator-how-it-works": "How the Payroll Calculator Splits Gross From Net",
    "profit-margin-calculator-how-it-works": "How the Profit Margin Calculator Reads Your Margin",
    "sla-uptime-calculator-how-it-works": "How the SLA Calculator Turns a Target Into a Budget",
}


def main(argv: list[str]) -> int:
    dry = "--dry" in argv
    by_slug = {}
    for f in sorted(POSTS.glob("*.md")):
        raw = f.read_text(encoding="utf-8")
        m = re.match(r"^---\s*\n(.*?)\n---\s*\n(.*)$", raw, re.S)
        if not m:
            continue
        fm, body = m.group(1), m.group(2)
        sm = re.search(r"^slug:\s*(.+)$", fm, re.M)
        slug = sm.group(1).strip() if sm else f.stem
        by_slug[slug] = (f, fm, body)
    for slug, new_title in TITLES.items():
        if slug not in by_slug:
            print(f"MISS {slug}")
            continue
        f, fm, body = by_slug[slug]
        old = re.search(r"^title:\s*(.+)$", fm, re.M).group(1).strip()
        if old == new_title:
            continue
        if len(new_title + SUFFIX) > 65:
            print(f"TOO LONG {slug}: {len(new_title + SUFFIX)}")
            continue
        print(f"{'DRY ' if dry else 'SET '} {slug}: {len(old + SUFFIX)} → {len(new_title + SUFFIX)}")
        new_fm = re.sub(r"^title:\s*(.+)$", f"title: {new_title}", fm, count=1, flags=re.M)
        if not dry:
            f.write_text(f"---\n{new_fm}\n---\n{body}", encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
