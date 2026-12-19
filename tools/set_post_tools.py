"""给 content/posts/*.md 补上显式的 tools: front matter。

为什么需要
----------
loader 会自动从正文里抓 `/tools/<slug>/` 链接当关联工具，但那是**按出现顺序**抓的，
跟文章主题不一定相关 —— 比如讲 Net 30 / Net 60 的文章第一个工具链接可能是
percentage-calculator，于是文章配图就成了一张百分比计算器的截图，跟正文对不上。
显式声明 tools: 之后，chips 的顺序和配图都跟着主题走。

kind=tool 的文章直接指向它自己的工具；其余的用下面这张手工对照表，
表里没有的就退回「正文里第一个工具链接」。

用法：python tools/set_post_tools.py [--dry]
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
POSTS = ROOT / "content" / "posts"

TOOL_SLUGS = {
    "invoice-generator", "freelance-rate-calculator", "profit-margin-calculator",
    "break-even-calculator", "job-offer-comparison", "sla-uptime-calculator",
    "meeting-cost-calculator", "percentage-calculator", "timezone-meeting-planner",
    "unit-converter", "payroll-calculator", "vat-calculator", "overtime-pay-calculator",
    "loan-payment-calculator", "json-formatter", "word-counter",
}

# 文章主题 → 最贴切的工具（决定 chips 顺序和配图）
CURATED = {
    "api-pagination-guide": "json-formatter",
    "freelance-pricing-models-guide": "freelance-rate-calculator",
    "freelance-rate-guide": "freelance-rate-calculator",
    "freelance-scope-guide": "freelance-rate-calculator",
    "hourly-rate-vs-fixed-price": "freelance-rate-calculator",
    "hourly-vs-value-based-pricing": "freelance-rate-calculator",
    "fixed-fee-vs-retainer": "freelance-rate-calculator",
    "invoice-anatomy-guide": "invoice-generator",
    "invoice-late-payment-guide": "invoice-generator",
    "invoice-payment-terms-guide": "invoice-generator",
    "invoice-generator-vs-spreadsheet": "invoice-generator",
    "net-30-vs-net-60": "invoice-generator",
    "markup-vs-margin-guide": "profit-margin-calculator",
    "self-employment-tax-guide": "payroll-calculator",
    "payroll-cost-guide": "payroll-calculator",
    "raise-vs-bonus": "payroll-calculator",
    "employee-vs-contractor": "payroll-calculator",
    "on-call-rotation-guide": "sla-uptime-calculator",
    "sla-availability-tiers": "sla-uptime-calculator",
    "sla-error-budget-guide": "sla-uptime-calculator",
    "meeting-fatigue-guide": "meeting-cost-calculator",
    "overtime-compliance-guide": "overtime-pay-calculator",
    "vat-invoice-guide": "vat-calculator",
}


def pick(slug: str, body: str) -> str | None:
    if slug in CURATED:
        return CURATED[slug]
    if slug.endswith("-how-it-works"):
        own = slug[: -len("-how-it-works")]
        if own in TOOL_SLUGS:
            return own
    m = re.search(r"/tools/([a-z0-9-]+)/", body)
    return m.group(1) if m else None


def main(argv: list[str]) -> int:
    dry = "--dry" in argv
    for f in sorted(POSTS.glob("*.md")):
        raw = f.read_text(encoding="utf-8")
        m = re.match(r"^---\s*\n(.*?)\n---\s*\n(.*)$", raw, re.S)
        if not m:
            print(f"SKIP {f.name}: 没有 front matter")
            continue
        fm, body = m.group(1), m.group(2)
        slug = re.search(r"^slug:\s*(.+)$", fm, re.M)
        slug = slug.group(1).strip() if slug else f.stem
        if re.search(r"^tools:", fm, re.M):
            print(f"KEEP {f.name}: 已有 tools")
            continue
        tool = pick(slug, body)
        if not tool:
            print(f"SKIP {f.name}: 找不到关联工具")
            continue
        if tool not in TOOL_SLUGS:
            print(f"SKIP {f.name}: {tool} 不是已知工具")
            continue
        new_fm = re.sub(r"^(category:.*)$", rf"\1\ntools: {tool}", fm, count=1, flags=re.M)
        if new_fm == fm:
            new_fm = fm + f"\ntools: {tool}"
        new = f"---\n{new_fm}\n---\n{body}"
        print(f"{'DRY ' if dry else 'SET '} {f.name}: tools: {tool}")
        if not dry:
            f.write_text(new, encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
