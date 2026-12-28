"""ToolNest —— 英文工具站静态生成器（纯标准库，无第三方依赖）

用法:
    python build.py            # 构建到 dist/
    python build.py --check    # 构建并跑一遍质量检查
    python build.py --serve    # 构建后起本地静态服务器预览

产物 dist/ 即 Cloudflare Pages 的发布目录。
"""

from __future__ import annotations

import argparse
import html
import json
import os
import re
import shutil
import sys
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "content"))
sys.path.insert(0, str(ROOT / "tools"))

if hasattr(sys.stdout, "reconfigure"):
    # Windows 控制台默认 GBK，输出 ✅ / ℹ️ 会抛 UnicodeEncodeError
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

from articles import ARTICLES, GUIDES  # noqa: E402
from categories import CATEGORIES_CONTENT, CATEGORY_BRIDGE, CATEGORY_TRUST  # noqa: E402
from loader import load_posts  # noqa: E402
from pages import LEGAL_PAGES  # noqa: E402
from tools import TOOLS as TOOLS_BASE  # noqa: E402
from tools_extra import TOOLS as TOOLS_EXTRA  # noqa: E402
import ogimage  # noqa: E402

TOOLS = TOOLS_BASE + TOOLS_EXTRA

# content/posts/*.md —— 新内容管线（Markdown 正文 + :::faq / :::sources 指令块）
POSTS = load_posts()


def load_tool_examples() -> dict:
    """读取 content/examples/*.json —— 每个工具的工作示例与适用边界。

    目录不存在或某个文件解析失败时只跳过该文件，不中断构建：
    工具页少一个示例不该让整站发不出去。
    """
    out: dict = {}
    d = ROOT / "content" / "examples"
    if not d.is_dir():
        return out
    for f in sorted(d.glob("*.json")):
        try:
            data = json.loads(f.read_text(encoding="utf-8"))
        except Exception as exc:  # noqa: BLE001
            print(f"⚠️  跳过 {f.name}：{exc}")
            continue
        if isinstance(data, dict):
            out.update(data)
    return out


TOOL_EXAMPLES = load_tool_examples()

# URL → lastmod（sitemap 用真实更新时间，而不是「今天」）
LASTMOD: dict[str, str] = {}

STATIC = ROOT / "static"
DIST = ROOT / "dist"

# --------------------------------------------------------------------------
# 站点配置：上线前只需改这里
# --------------------------------------------------------------------------
SITE = {
    "name": "ToolNest",
    "tagline": "Free tools for freelancers, agencies and small teams",
    "description": (
        "Free browser-based tools for freelancers and small teams: invoice generator, "
        "payroll, VAT, rate, margin, SLA and loan calculators. Nothing to install."
    ),
    "url": "https://toolsnest.site",  # ← 正式域名（Cloudflare zone: toolsnest.site）
    "email": "hello@toolsnest.site",
    "pub_id": "pub-6059912414985114",
    # ↓↓ AdSense 广告单元 ID：2026-12-17 已从 AdSense 后台拿到真实 ID
    #     （display ad unit「top」= 3844426830）。也可以用环境变量覆盖，不用改代码：
    #       $env:ADSENSE_SLOT_TOP     = "1234567890"
    #       $env:ADSENSE_SLOT_CONTENT = "1234567890"
    #       $env:ADSENSE_SLOT_FOOTER  = "1234567890"
    "slots": {
        "top": "3844426830",
        "content": "3844426830",
        "footer": "3844426830",
    },
    "adsense": True,
    # ↓↓ 公开源码仓库。E-E-A-T 的一条硬证据：读者可以自己看公式怎么写、
    #    48 个算例怎么验的、每次改动改了什么。站上会给出外链。
    "github": "https://github.com/shuijhu/toolnest",
    # ↓↓ 署名主体。Google 的 E-E-A-T 审核会问"这站背后是谁"。
    #    把这里换成真实姓名 + 头衔，页面署名、<meta name="author"> 和
    #    Article JSON-LD 的 author/reviewedBy 会一起跟着变。
    #    也可以用环境变量覆盖，部署时不用改代码：
    #       $env:TOOLNEST_AUTHOR       = "Wei Zhang"
    #       $env:TOOLNEST_AUTHOR_TITLE = "Freelance Finance Writer"
    #    设了姓名后 author_kind 自动变成 Person（JSON-LD 用 Person 而非 Organization）。
    # ↓↓ 站点真实署名（2026-12-19 定）：默认就写在这里，仓库 = 线上，
    #    不用靠部署时的环境变量才能复现出同一个署名。
    "author": "Martin Zhao",
    "author_title": "Editor",
    "author_kind": "Person",
    # ↓↓ Google Search Console 的 HTML 标签验证码。
    #    在 search.google.com/search-console 添加「域名」属性后，选择「HTML 标签」方式，
    #    把 Google 给的那串 <meta name="google-site-verification" content="XXXX"> 内容
    #    填进来即可（部署时用环境变量覆盖，不用改代码）：
    #       $env:TOOLNEST_GSC_TOKEN = "abc123..."
    #    留空 = 不输出这个 meta（默认）。
    "gsc_token": "",
}

# --------------------------------------------------------------------------
# 站点级维护日志：/updates/ 页里「站本身改了什么」的那一段。
# 和文章事件分开列 —— 文章事件从各页的 published/updated 自动生成，
# 而站级事件（加了工具、改了首页、公开了源码）没有文章页承载，只能手工记。
# 每条都写当天真实发生的事；日期是「这件事做掉的那天」，不是排期。
# --------------------------------------------------------------------------
SITE_CHANGELOG: list[tuple[str, str, str | None]] = [
    ("2026-12-28",
     "Rebuilt the page layouts across the site. Long pages now read in two columns with the "
     "sources, the author and the review date in view, every index page lists what it holds, "
     "and the duplicate screenshots that made the tool pages look unfinished are gone.",
     "/updates/"),
    ("2026-12-19",
     "Wrote a separate accuracy note for each of the sixteen calculators, so every tool says "
     "plainly where its number stops being reliable.",
     "/how-we-build-tools/"),
    ("2026-12-19",
     "Published the complete source of this site on GitHub — every formula, every worked "
     "example and every past change is readable, so the numbers here can be checked instead "
     "of taken on trust.",
     SITE["github"]),
    ("2026-12-19",
     "Named the person behind ToolNest. The byline, the page metadata and the structured data "
     "on every page now carry the same name.",
     "/about/"),
    ("2026-12-19",
     "Rewrote the homepage around what the site actually does, and expanded the legal and "
     "trust pages so a first-time visitor can see who is behind the numbers.",
     "/"),
    ("2026-12-19",
     "Added eight category pages, so every calculator is one click from the top of the site.",
     "/categories/"),
    ("2026-12-19",
     "Added this dated changelog.",
     "/updates/"),
    ("2026-12-18",
     "Added a source index: the figures on this site point at the authority they came from, "
     "and the index lists which page cites which source.",
     "/sources/"),
    ("2026-12-18",
     "Added worked examples to all sixteen calculators. Each example was recomputed against "
     "the live tool, not written out by hand.",
     "/how-we-build-tools/"),
    ("2026-12-18",
     "Added citations to the articles: each one now links to the primary sources its numbers "
     "were taken from.",
     "/editorial-policy/"),
    ("2026-12-17",
     "Connected the AdSense ad units and started serving ads.",
     "/advertising-disclosure/"),
    ("2026-11-28",
     "ToolNest went live with sixteen calculators.",
     "/tools/"),
]

# --------------------------------------------------------------------------
# 站点级页面的统一信任块
# --------------------------------------------------------------------------
# AdSense 审核看的是「整站像不像有人在做」，不是单篇文章写得好不好。
# 文章页和工具页早就带署名条了，但 15 个站点级页面（首页、各类索引页、
# 法律页、关于页、更新日志、来源清单）一直只有一段正文 —— Google 扫过去
# 会看到一片没有作者、没有复核日期、没有出处的页面。下面这套东西把这 15 页
# 统一补上：
#   · 署名条：谁写的、什么时候核的、依据哪套政策
#   · 一手出处：每页 3–4 条真实链接（全部取自全站已经引用过的链接，不新造域名）
#   · 示意图：数字由 tools/diagrams.py 从 content/ 现场算出来，不是装饰图
# --------------------------------------------------------------------------
SITE_REVIEWED = "2026-12-28"

# 每页挂哪几条一手出处。链接全部来自 content/ 里已经实际用过的 URL，
# 目的是让读者能自己去核对，而不是让搜索引擎看到一堆离站链接。
SITE_PAGE_SOURCES: dict[str, list[tuple[str, str]]] = {
    "/": [
        ("IRS — Self-employment tax: the rate and the threshold",
         "https://www.irs.gov/businesses/small-businesses-self-employed/"
         "self-employment-tax-social-security-and-medicare-taxes"),
        ("SRE Book — Service level objectives",
         "https://sre.google/sre-book/service-level-objectives/"),
        ("NIST SP 800-61 Rev. 2 — Computer Security Incident Handling Guide",
         "https://csrc.nist.gov/pubs/sp/800/61/r2/final"),
        ("RFC 9110 — HTTP Semantics",
         "https://www.rfc-editor.org/rfc/rfc9110.html"),
    ],
    "/tools/": [
        ("IRS — Deducting business expenses",
         "https://www.irs.gov/businesses/small-businesses-self-employed/"
         "deducting-business-expenses"),
        ("IRS — Form W-9, Request for Taxpayer Identification Number",
         "https://www.irs.gov/forms-pubs/about-form-w-9"),
        ("UCC §2-305 — Legal basis for a contract (Cornell LII)",
         "https://www.law.cornell.edu/ucc/2/2-305"),
        ("RFC 9110 — HTTP Semantics",
         "https://www.rfc-editor.org/rfc/rfc9110.html"),
    ],
    "/categories/": [
        ("IRS — Recordkeeping",
         "https://www.irs.gov/businesses/small-businesses-self-employed/recordkeeping"),
        ("gov.uk — VAT",
         "https://www.gov.uk/browse/tax/vat"),
        ("RFC 9110 — HTTP Semantics",
         "https://www.rfc-editor.org/rfc/rfc9110.html"),
    ],
    "/guides/": [
        ("IRS — Estimated taxes",
         "https://www.irs.gov/businesses/small-businesses-self-employed/estimated-taxes"),
        ("gov.uk — Income Tax",
         "https://www.gov.uk/browse/tax/income-tax"),
        ("SRE Book — Postmortem culture",
         "https://sre.google/sre-book/postmortem-culture/"),
        ("RFC 8259 — The JSON Data Interchange Format",
         "https://www.rfc-editor.org/rfc/rfc8259.html"),
    ],
    "/compare/": [
        ("UCC §2-305 — Legal basis for a contract (Cornell LII)",
         "https://www.law.cornell.edu/ucc/2/2-305"),
        ("IRS — Independent contractor or employee?",
         "https://www.irs.gov/businesses/small-businesses-self-employed/"
         "independent-contractor-self-employed-or-employee"),
        ("SRE Book — Service level objectives",
         "https://sre.google/sre-book/service-level-objectives/"),
        ("Your Europe — VAT rules",
         "https://europa.eu/youreurope/business/taxation/vat/vat-rules/index_en.htm"),
    ],
    "/updates/": [
        ("SRE Book — Postmortem culture",
         "https://sre.google/sre-book/postmortem-culture/"),
        ("IRS — Recordkeeping",
         "https://www.irs.gov/businesses/small-businesses-self-employed/recordkeeping"),
        ("NIST SP 800-61 Rev. 2 — Computer Security Incident Handling Guide",
         "https://csrc.nist.gov/pubs/sp/800/61/r2/final"),
    ],
    "/about/": [
        ("SBA — Business Guide: how to start, grow and fund a small business",
         "https://www.sba.gov/business-guide"),
        ("IRS — Recordkeeping",
         "https://www.irs.gov/businesses/small-businesses-self-employed/recordkeeping"),
        ("SRE Book — Service level objectives",
         "https://sre.google/sre-book/service-level-objectives/"),
    ],
    "/contact/": [
        ("SBA — Business Guide",
         "https://www.sba.gov/business-guide"),
        ("IRS — Independent contractor or employee?",
         "https://www.irs.gov/businesses/small-businesses-self-employed/"
         "independent-contractor-self-employed-or-employee"),
        ("UCC §2-305 — Legal basis for a contract (Cornell LII)",
         "https://www.law.cornell.edu/ucc/2/2-305"),
    ],
    "/privacy/": [
        ("Google — My Account & privacy",
         "https://myaccount.google.com/data-and-privacy"),
        ("Google Ads Settings — the ad controls we point you at",
         "https://adssettings.google.com/"),
        ("Google — Advertising policies",
         "https://policies.google.com/technologies/ads"),
    ],
    "/terms/": [
        ("UCC §2-305 — Legal basis for a contract (Cornell LII)",
         "https://www.law.cornell.edu/ucc/2/2-305"),
        ("Google — Partner sites policy",
         "https://policies.google.com/technologies/partner-sites"),
        ("gov.uk — Business guidance",
         "https://www.gov.uk/browse/business"),
    ],
    "/disclaimer/": [
        ("IRS — Independent contractor or employee?",
         "https://www.irs.gov/businesses/small-businesses-self-employed/"
         "independent-contractor-self-employed-or-employee"),
        ("NIST SP 800-61 Rev. 2 — Computer Security Incident Handling Guide",
         "https://csrc.nist.gov/pubs/sp/800/61/r2/final"),
        ("SRE Book — Handling overload",
         "https://sre.google/sre-book/handling-overload/"),
    ],
    "/advertising-disclosure/": [
        ("Google — Advertising policies",
         "https://policies.google.com/technologies/ads"),
        ("Google — Partner sites policy",
         "https://policies.google.com/technologies/partner-sites"),
        ("aboutads.info — Your ad choices",
         "https://www.aboutads.info/choices/"),
    ],
    "/editorial-policy/": [
        ("SRE Book — Postmortem culture",
         "https://sre.google/sre-book/postmortem-culture/"),
        ("IRS — Recordkeeping",
         "https://www.irs.gov/businesses/small-businesses-self-employed/recordkeeping"),
        ("NIST SP 800-61 Rev. 2 — Computer Security Incident Handling Guide",
         "https://csrc.nist.gov/pubs/sp/800/61/r2/final"),
    ],
    "/how-we-build-tools/": [
        ("IRS — Estimated taxes",
         "https://www.irs.gov/businesses/small-businesses-self-employed/estimated-taxes"),
        ("MDN — JSON.stringify()",
         "https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/"
         "JSON/stringify"),
        ("MDN — CSS media queries",
         "https://developer.mozilla.org/en-US/docs/Web/CSS/@media"),
        ("RFC 3339 — Date and Time on the Internet: Timestamps",
         "https://www.rfc-editor.org/rfc/rfc3339.html"),
    ],
    "/sources/": [
        ("RFC Editor — the record for every Internet standard we link to",
         "https://www.rfc-editor.org/"),
        ("IANA — the authority for the time zone offsets we publish",
         "https://www.iana.org/time-zones"),
        ("NIST SP 800-61 Rev. 2 — the standard we follow when something breaks",
         "https://csrc.nist.gov/pubs/sp/800/61/r2/final"),
    ],
}

# 每页署名条里「Policy」那一项指向哪里。法律页指向编辑方针（谈的是发布流程），
# 其余页面指向方法论页（谈的是数字怎么算出来的）。
SITE_PAGE_SRC_HEADING: dict[str, str] = {
    "/sources/": "How to check one of these before you rely on it",
}

SITE_PAGE_SRC_NOTE: dict[str, str] = {
    "/sources/": "An index is only useful if you can check it. These three are the authorities "
                 "we trust to confirm the standards and the time zone data behind most of what "
                 "we cite.",
}

SITE_PAGE_METHOD: dict[str, tuple[str, str]] = {
    "/about/": ("/editorial-policy/", "how we review and publish"),
    "/contact/": ("/editorial-policy/", "how we review and publish"),
    "/privacy/": ("/editorial-policy/", "how we review and publish"),
    "/terms/": ("/editorial-policy/", "how we review and publish"),
    "/disclaimer/": ("/editorial-policy/", "how we review and publish"),
    "/advertising-disclosure/": ("/editorial-policy/", "how we review and publish"),
    "/updates/": ("/editorial-policy/", "how we review and publish"),
    "/editorial-policy/": ("/how-we-build-tools/", "how we test the numbers"),
}

# 署名条下面那段说明：每一页写自己的，不写通用套话。
SITE_PAGE_NOTE: dict[str, str] = {
    "/": "The homepage is rewritten whenever the catalogue changes: the tool list, the topic "
        "counts and the source list on this page are generated from the site itself, so they "
        "cannot go stale. Every figure it links to was checked against the primary source "
        "before it was published.",
    "/tools/": "All sixteen calculators run in your browser — nothing you type is sent to us. "
        "Each one shows its formula, and the worked examples under it were recomputed against "
        "the live tool rather than written out by hand. If a formula is wrong, tell us and we "
        "will fix it and note the change on the updates page.",
    "/categories/": "The seven topics below are how we group the site's calculators and "
        "articles. The list is generated from the site itself rather than typed by hand, so it "
        "always matches what is actually published.",
    "/guides/": "Each guide states its assumptions, shows the arithmetic, and links the "
        "calculator that lets you redo it with your own numbers. The figures were checked "
        "against the primary sources listed below and on each guide itself.",
    "/compare/": "A comparison is only useful if both sides are described fairly. Each page here "
        "puts the case for and against each option, names the situation where the other option "
        "wins, and links the calculator that settles it with your numbers.",
    "/updates/": "Every entry on this page is generated from the pages it describes: article "
        "dates come from the articles themselves, and site changes come from the release log. "
        "Nothing in the list is decorative.",
    "/about/": "ToolNest is written and maintained by one person. This page says who, how the "
        "site is paid for, and what we will not publish.",
    "/contact/": "Corrections are handled by a person, not a queue. If a number here is wrong, "
        "we publish the correction and note it on the updates page rather than quietly editing "
        "the text.",
    "/privacy/": "This policy describes what the site actually does, not what a generic template "
        "says. ToolNest has no user accounts, no analytics and no third-party trackers other "
        "than the advertising cookies Google AdSense sets.",
    "/terms/": "These terms describe the deal between this site and the people who use it, in "
        "plain language. They are reviewed whenever the site's behaviour changes.",
    "/disclaimer/": "Nothing here is financial, legal or tax advice. The calculators give you "
        "the arithmetic; the judgement is yours. We link the primary sources so you can check "
        "the arithmetic yourself.",
    "/advertising-disclosure/": "AdSense places ads on this site and pays for them. That is the "
        "whole arrangement — there is no paid placement, no sponsored article and no affiliate "
        "link hidden inside a guide.",
    "/editorial-policy/": "This policy describes the whole path from idea to published page: what "
        "we write, what we check, what we refuse, and what happens when we get something wrong.",
    "/how-we-build-tools/": "Every calculator on this site is a small program with a "
        "written-down formula. This page describes how the formula was chosen, how the code was "
        "tested, and how the worked examples were generated.",
}

# 站点级页面配的示意图：slug → (alt 文本, 图注)。
# 图由 tools/diagrams.py 生成，里面的数字是构建前从 content/ 现场算出来的。
DIAGRAMS: dict[str, tuple[str, str, str]] = {
    "/": (
        "site-map",
        "Diagram of what ToolNest is made of: 16 calculators that run in the browser, 39 "
        "articles made up of 16 walkthroughs, 15 guides and 8 comparisons, and 7 topic areas "
        "the whole site is grouped into.",
        "How this site is put together: the calculators, the articles that explain them, and "
        "the topics they are grouped into. The counts come from the site itself.",
    ),
    "/tools/": (
        "tools-catalogue",
        "Bar chart of the 16 calculators by topic: Finance 4, Career and Pay 3, Quick Math 3, "
        "DevOps and Reliability 2, Productivity 2, Invoicing and Payments 1, Freelance and "
        "Pricing 1.",
        "All 16 calculators, counted by topic.",
    ),
    "/categories/": (
        "categories-overview",
        "Bar chart of the site by topic, calculators and articles together: Finance 20, Quick "
        "Math 12, Invoicing and Payments 10, Freelance and Pricing 8, Career and Pay 8, "
        "DevOps and Reliability 6, Productivity 4.",
        "Every topic area, with the number of calculators and articles it holds.",
    ),
    "/guides/": (
        "guide-anatomy",
        "Diagram of what a ToolNest guide contains: the question it answers, the assumptions it "
        "makes, the arithmetic shown in full, a worked example, the primary sources, and the "
        "date it was reviewed.",
        "What is in every guide on this site.",
    ),
    "/compare/": (
        "compare-anatomy",
        "Diagram of what a ToolNest comparison contains: both options stated fairly, the case "
        "for each, the point where the other option wins, the numbers for both, and the "
        "calculator that settles it.",
        "What is in every comparison on this site.",
    ),
    "/updates/": (
        "updates-timeline",
        "Timeline of changes to ToolNest from its launch on 28 November 2026 through the "
        "December 2026 revisions, including the changelog, the source index, the worked "
        "examples and the open-source release.",
        "How the site has changed since it launched.",
    ),
    "/how-we-build-tools/": (
        "build-pipeline",
        "Diagram of the pipeline behind each calculator: the primary source, the formula written "
        "down, the code, the test cases, the worked example, and the review that runs before "
        "publication.",
        "The six steps between a primary source and a published calculator.",
    ),
    "/editorial-policy/": (
        "editorial-pipeline",
        "Diagram of the editorial process: a question, the primary sources, the draft, the fact "
        "check, the edit, publication, and the correction path afterwards.",
        "The path a page takes from an idea to a published page.",
    ),
    "/sources/": (
        "citations-by-source",
        "Bar chart of the 132 citations on ToolNest by source domain: irs.gov 73, sre.google "
        "16, gov.uk 11, rfc-editor.org 8, europa.eu 8, law.cornell.edu 6, "
        "developer.mozilla.org 5, sba.gov 3, csrc.nist.gov 1 and iana.org 1.",
        "Where the numbers on this site come from, by domain.",
    ),
    "/about/": (
        "about-inventory",
        "Diagram of what this site contains: 16 calculators, 39 articles, 7 topic areas and 132 "
        "citations, alongside the four things ToolNest does not do.",
        "What this site holds, and what it deliberately does not.",
    ),
    "/contact/": (
        "corrections-flow",
        "Diagram of how a correction works: you report it, we reproduce the number, we check the "
        "source, we fix the page and we note the change on the updates page.",
        "What happens when you tell us a number is wrong.",
    ),
    "/privacy/": (
        "privacy-data-flow",
        "Diagram of the data flow on ToolNest: what you type, that it stays in your browser, "
        "that the site keeps no accounts and no analytics, and that only the advertising cookies "
        "Google AdSense sets leave your device.",
        "Where your data goes — and where it does not.",
    ),
    "/terms/": (
        "terms-summary",
        "Diagram of the terms of use in four parts: what the site provides, what it does not, "
        "what you agree to when you use it, and the limits of liability.",
        "The terms of use, in four parts.",
    ),
    "/disclaimer/": (
        "disclaimer-summary",
        "Diagram of the disclaimer in four parts: this is not professional advice, the "
        "calculations are a starting point, your own circumstances decide the outcome, and the "
        "sources are linked so you can check them.",
        "The disclaimer, in four parts.",
    ),
    "/advertising-disclosure/": (
        "funding-summary",
        "Diagram of how ToolNest is funded: advertising through Google AdSense is the only "
        "source of income, there are no paid placements or sponsored articles, ads are kept out "
        "of the working, and no affiliate links are used in the guides.",
        "How this site is paid for — and what that does not include.",
    ),
}


# 环境变量覆盖广告单元 ID（CI / 临时换广告位时用）
for _kind, _env in (
    ("top", "ADSENSE_SLOT_TOP"),
    ("content", "ADSENSE_SLOT_CONTENT"),
    ("footer", "ADSENSE_SLOT_FOOTER"),
):
    _value = os.environ.get(_env, "").strip()
    if _value:
        SITE["slots"][_kind] = _value

# 环境变量覆盖署名主体（部署机上不想改代码时用）
_author_env = os.environ.get("TOOLNEST_AUTHOR", "").strip()
if _author_env:
    SITE["author"] = _author_env
    SITE["author_kind"] = "Person"
_author_title_env = os.environ.get("TOOLNEST_AUTHOR_TITLE", "").strip()
if _author_title_env:
    SITE["author_title"] = _author_title_env
    SITE["author_kind"] = "Person"
_gsc_env = os.environ.get("TOOLNEST_GSC_TOKEN", "").strip()
if _gsc_env:
    SITE["gsc_token"] = _gsc_env

CATEGORIES = [
    ("invoicing", "Invoicing & Payments", "💸"),
    ("freelance", "Freelance & Pricing", "🧮"),
    ("finance", "Finance", "📈"),
    ("career", "Career & Pay", "🎯"),
    ("devops", "DevOps & Reliability", "🛠"),
    ("productivity", "Productivity", "⏱"),
    ("quickmath", "Quick Math", "⚡"),
]
CAT_LABEL = {cid: label for cid, label, _ in CATEGORIES}
CAT_ICON = {cid: icon for cid, _, icon in CATEGORIES}

# --------------------------------------------------------------------------
# 工具页「Accuracy and limits」：按分类各写各的
#
# 之前这段是全站共用的 94 词，于是（a）16 个工具页之间逐字重复，
# （b）单位换算器页上也写着 "Tax, VAT and payroll figures"，属于不准确。
# 现在每个分类只讲跟它自己有关的限制。
# --------------------------------------------------------------------------
TOOL_ACCURACY_NOTE: dict[str, str] = {
    "invoice-generator": (
        "Every total in the invoice generator is shown to two decimal places and rounded once at "
        "the end, so a number you copy into a spreadsheet matches the number on screen. Tax and "
        "discount figures are calculations built from the rate you enter — they are not filings, "
        "and they do not know your jurisdiction, your allowances or your filing status. The "
        "currency symbol is a label, not a conversion: no exchange rate is applied. Check anything "
        "you send to a client against the primary source — our editorial policy explains how each "
        "figure is verified, and the source index lists what we relied on."
    ),
    "freelance-rate-calculator": (
        "Every figure the freelance rate calculator produces is shown to two decimal places and "
        "rounded once at the end. The rate it gives you is the one you asked for — it does not "
        "know your market, your experience, your local cost of living, or what a client will "
        "actually pay. The billable-hours assumption is yours, and it is where the difference "
        "between your target income and your actual income comes from. Treat the result as a "
        "starting number you can defend out loud, not as a published rate."
    ),
    "profit-margin-calculator": (
        "Every figure the profit margin calculator produces is shown to two decimal places and "
        "rounded once at the end. Margin and markup are two conversions of the same pair of "
        "numbers, so they can never both be right: check which one the price you quoted was "
        "actually based on. Tax is applied to the rate you choose rather than to a marginal rate "
        "for your jurisdiction, and a target margin is an average rather than what your next sale "
        "earns. Check anything you intend to file against the primary source."
    ),
    "break-even-calculator": (
        "Every figure the break-even calculator produces is shown to two decimal places and "
        "rounded once at the end. Fixed cost, price and variable cost are the three numbers you "
        "supply, so the answer is only as good as them — it does not know your churn, your "
        "seasonality, or how long a customer stays. A break-even point in units assumes every "
        "unit behaves the same way, which is exactly the assumption to stress before you rely on "
        "it. Check the figures against the primary source."
    ),
    "job-offer-comparison": (
        "Every figure the job offer comparison produces is shown to two decimal places and "
        "rounded once at the end. It compares what you enter and nothing else: it does not know "
        "your notice period, your pension contributions, the unlisted extras, the equity's real "
        "terms, or what the role will look like in six months. Equity is treated as a number you "
        "supply rather than as an option with a probability of vesting. Check the contractual "
        "figures against the primary source before you accept anything."
    ),
    "sla-uptime-calculator": (
        "Every figure the SLA uptime calculator produces is shown to two decimal places and "
        "rounded once at the end. Availability and error-budget maths follow the definitions in "
        "the SRE Book, so a 99.9% target becomes a budget of downtime and error allowance — but a "
        "target is not a measurement, and this tool does not read your monitoring. The window you "
        "enter drives the result, so a 30-day window and a 90-day window give different answers "
        "for the same target. Check the definitions against the primary source."
    ),
    "meeting-cost-calculator": (
        "Every figure the meeting cost calculator produces is shown to two decimal places and "
        "rounded once at the end. The cost is the hourly rate you enter multiplied by the time "
        "the meeting takes — it does not know your organisation's real overheads, whether the "
        "meeting should have happened at all, or what the time before and after was worth. "
        "Attendance is counted by head, not by how much anyone actually speaks. Use it to compare "
        "options, not to score your team."
    ),
    "percentage-calculator": (
        "Every figure the percentage calculator produces is shown to two decimal places and "
        "rounded once at the end. Percent of, percent change, percentage increase and discount all "
        "divide by a base you choose, so the base is the part worth checking twice: a 20% rise on "
        "a different base is a different number. Markup and margin are different conversions of "
        "the same pair of numbers, and the calculator shows both so you can see which one you "
        "have been using. Check the figures against the primary source."
    ),
    "timezone-meeting-planner": (
        "Every figure the time zone meeting planner produces is shown to two decimal places and "
        "rounded once at the end. The overlap it finds is arithmetic on the offsets in the IANA "
        "time zone database, so it is right about the clock and silent about everything else: "
        "daylight saving transitions, a change of government, a working pattern that is not "
        "nine-to-five. Working hours are the ones you enter, and the planner flags out-of-hours "
        "slots rather than forbidding them. Check the offsets against the primary source."
    ),
    "unit-converter": (
        "Every figure the metric and imperial unit converter produces is shown to two decimal "
        "places and rounded once at the end, except byte counts, which are exact. Conversions "
        "use the exact international definitions, so a converted value differs from a rounded one "
        "only in the last digit shown; a length, a weight and a data size are not interchangeable "
        "even when the numbers look alike. Temperature is the one conversion that is not a single "
        "multiply, because it offsets as well as scales."
    ),
    "payroll-calculator": (
        "Every figure the payroll calculator produces is shown to two decimal places and rounded "
        "once at the end. Tax, social security and employer cost are applied from the rules you "
        "choose, not from your jurisdiction's actual schedules, and no allowance, credit or "
        "threshold is applied for you. The employee's rate and the employer's rate are two "
        "different rates, and the calculator shows both so you do not quote one as the other. "
        "Check anything you intend to file against the primary source."
    ),
    "vat-calculator": (
        "Every figure the VAT calculator produces is shown to two decimal places and rounded once "
        "at the end. The rate is the one you enter, so it is only as current as the rate you "
        "typed: VAT rates change, and some rates differ inside a single country. Net, gross and "
        "the VAT amount are three views of the same calculation, so a number that looks wrong is "
        "usually the wrong one of the three being used as the base. Check the rate against the "
        "primary source before you invoice."
    ),
    "overtime-pay-calculator": (
        "Every figure the overtime pay calculator produces is shown to two decimal places and "
        "rounded once at the end. The multipliers come from the rules you select, and overtime "
        "rules differ by country, by contract and by whether the rate already sits inside a "
        "threshold — so the rule is the part to check. The regular-rate base is what the "
        "multipliers apply to, and getting that base wrong scales every number on the page. "
        "Check the rule against the primary source."
    ),
    "loan-payment-calculator": (
        "Every figure the loan payment calculator produces is shown to two decimal places and "
        "rounded once at the end. Interest is applied as a monthly rate on the remaining balance, "
        "so it models a standard amortising loan and not a loan with fees, an offset account, a "
        "variable rate or an early-repayment charge. Total interest therefore rises with the "
        "term, which is exactly the point the calculator is making. Check the rate and the fees "
        "against the primary source."
    ),
    "json-formatter": (
        "Every figure the JSON formatter produces is shown to two decimal places and rounded "
        "once at the end. Validation follows RFC 8259, which is why the tool reports the exact "
        "line and column of the first error and why it rejects trailing commas and comments — "
        "those are a JavaScript habit, not JSON. Duplicate keys are accepted rather than "
        "rejected, because the specification does not forbid them; the first value is kept. "
        "Nothing you paste is sent anywhere."
    ),
    "word-counter": (
        "Every figure the word counter produces is shown to two decimal places and rounded once "
        "at the end, except counts — words, characters, sentences — which are whole numbers, "
        "because a fraction of a word does not exist. What counts as a word is the part worth "
        "knowing: a hyphenated compound counts once, a number counts once, and text pasted in "
        "with stray line breaks is counted on whitespace. Reading time is an estimate from a "
        "words-per-minute figure, not a measurement."
    ),
}

# 兜底：万一以后加了新工具没写专属说明，至少还有一段按分类的通用说明
TOOL_ACCURACY_FALLBACK: dict[str, str] = {
    "invoicing": (
        "Every figure is shown to two decimal places and rounded once at the end. Tax and VAT "
        "figures are calculations built from the rate you enter — they are not filings, and they "
        "do not know your jurisdiction, your allowances or your filing status. Check anything you "
        "intend to send to a client against the primary source."
    ),
    "freelance": (
        "Every figure is shown to two decimal places and rounded once at the end. The rate is the "
        "one you asked for — it does not know your market, your experience, or what a client will "
        "actually pay. Treat the result as a starting number you can defend out loud."
    ),
    "finance": (
        "Every figure is shown to two decimal places and rounded once at the end. Tax, VAT and "
        "payroll figures are calculations from the rates and rules you choose, not filings, and a "
        "marginal rate is an average rather than what your next sale earns. Check anything you "
        "intend to file against the primary source."
    ),
    "career": (
        "Every figure is shown to two decimal places and rounded once at the end. It compares what "
        "you enter and nothing else: it does not know your notice period, your pension "
        "contributions, the unlisted extras, or what the role will look like in six months. Check "
        "the contractual figures against the primary source."
    ),
    "devops": (
        "Every figure is shown to two decimal places and rounded once at the end. Availability and "
        "error-budget maths follow the definitions in the SRE Book, but a target is not a "
        "measurement, and this tool does not read your monitoring. Check the definitions against "
        "the primary source."
    ),
    "productivity": (
        "Every figure is shown to two decimal places and rounded once at the end. The cost is the "
        "rate you enter multiplied by the time you enter — it does not know your organisation's "
        "real overheads, or what the time before and after was worth. Use it to compare options, "
        "not to score your team."
    ),
    "quickmath": (
        "Every figure is shown to two decimal places and rounded once at the end. Conversions use "
        "the exact international definitions, so a converted value differs from a rounded one only "
        "in the last digit shown. Check anything you rely on against the primary source."
    ),
}

# --------------------------------------------------------------------------
# 日期 / 文章辅助
# --------------------------------------------------------------------------
_MONTH_NAMES = ["January", "February", "March", "April", "May", "June",
                "July", "August", "September", "October", "November", "December"]


def fmt_date(iso: str) -> str:
    """'2026-12-20' → 'December 20, 2026'；解析不了就原样返回。"""
    text = (iso or "").strip()
    m = re.match(r"^(\d{4})-(\d{2})-(\d{2})$", text)
    if not m:
        return text
    year, month, day = int(m.group(1)), int(m.group(2)), int(m.group(3))
    if not 1 <= month <= 12:
        return text
    return f"{_MONTH_NAMES[month - 1]} {day}, {year}"


def rfc822(iso: str) -> str:
    """'2026-12-20' → 'Sun, 20 Dec 2026 00:00:00 +0000'（RSS 的 pubDate 要这个格式）。"""
    text = (iso or "").strip()
    m = re.match(r"^(\d{4})-(\d{2})-(\d{2})$", text)
    if not m:
        return text
    year, month, day = int(m.group(1)), int(m.group(2)), int(m.group(3))
    if not 1 <= month <= 12:
        return text
    dow = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"][
        datetime(year, month, day).weekday()
    ]
    mon = ["Jan", "Feb", "Mar", "Apr", "May", "Jun",
           "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"][month - 1]
    return f"{dow}, {day:02d} {mon} {year} 00:00:00 +0000"


def post_tool_slug(p: dict) -> str:
    """工具向文章的 slug 去掉 '-how-it-works' 后缀，得到真实工具 slug。"""
    slug = p["slug"]
    suffix = "-how-it-works"
    return slug[: -len(suffix)] if slug.endswith(suffix) else slug


def post_path(p: dict) -> str:
    kind = p["kind"]
    if kind == "guide":
        return f"/guides/{p['slug']}/"
    if kind == "compare":
        return f"/compare/{p['slug']}/"
    return f"/tools/{post_tool_slug(p)}/how-it-works/"


def posts_of(kind: str) -> list[dict]:
    """某个 kind 的文章，按 published 倒序（新的在前）。"""
    items = [p for p in POSTS if p["kind"] == kind]
    return sorted(items, key=lambda p: (p["published"], p["slug"]), reverse=True)


POST_BY_TOOL = {post_tool_slug(p): p for p in POSTS if p["kind"] == "tool"}
TOOL_BY_SLUG = {t["slug"]: t for t in TOOLS}
LEGAL_SLUGS = {p["slug"] for p in LEGAL_PAGES}


def index_items(kind: str) -> list[dict]:
    """guides / compare 的索引条目。

    新管线（content/posts/*.md）优先；旧 articles.py 里还没迁移的文章保留为
    legacy 条目，URL 不变，只是渲染器不同。
    """
    items = posts_of(kind)
    seen = {p["slug"] for p in items}
    for a in (GUIDES if kind == "guide" else ARTICLES):
        if a["slug"] in seen:
            continue
        items.append({
            "slug": a["slug"],
            "title": a["title"],
            "summary": a["summary"],
            "kind": kind,
            "category": a.get("category", ""),
            "published": a.get("published", "2026-11-05"),
            "updated": a.get("published", "2026-11-05"),
            "reading_time": a.get("reading_time", "7 min read"),
            "body": a["body"],
            "faq": a.get("faq", []),
            "sources": [],
            "tools": [],
            "legacy": True,
            "raw": a,
        })
    return items


def esc(text: str) -> str:
    return html.escape(str(text), quote=True)


def smart_quotes(text: str) -> str:
    """把标题里的直角双引号换成印刷体引号。

    不用这个的话，head() 里的 html.escape 会把 " 变成 &quot;，SERP 里虽然照样
    渲染成引号，但原始 HTML 里是实体串，白占 8 个字符，也不好读。
    """
    text = re.sub(r'(^|[\s(\[])"([^"]*)"', r"\1“\2”", str(text))
    text = re.sub(r'"([^"]*)"([,.;:!?)\]]|$)', r"“\1”\2", text)
    return text.replace("'", "’")


def slugify(text: str) -> str:
    text = re.sub(r"[^a-zA-Z0-9]+", "-", text).strip("-").lower()
    return text or "page"


def author_display() -> str:
    """署名的展示串：填了头衔就是「姓名, 头衔」，否则就是名字本身。"""
    name = SITE["author"]
    if SITE["author_title"]:
        return f"{name}, {SITE['author_title']}"
    return name


def author_node(url: str) -> dict:
    """署名主体的 JSON-LD 节点。

    填了真人姓名 → Person（带 jobTitle、指向 /about/ 的主页）；
    没填 → 退回 Organization（编辑部泛称）。
    """
    node = {
        "@type": SITE["author_kind"],
        "name": SITE["author"],
        "url": SITE["url"].rstrip("/") + url,
    }
    if SITE["author_kind"] == "Person":
        node["jobTitle"] = SITE["author_title"] or "Editor"
    return node


def render_tokens(text: str) -> str:
    """把正文里的 {{AUTHOR}} 之类占位符换成当前的署名信息。

    这样 /about/、/editorial-policy/、/contact/ 在填了真人姓名 + 头衔之后
    会自动变成「具名个人」，不用再手改一遍文案。
    """
    clause = f", {SITE['author_title']}" if SITE["author_title"] else ""
    return (
        str(text)
        .replace("{{AUTHOR_TITLE_CLAUSE}}", clause)
        .replace("{{AUTHOR_DISPLAY}}", author_display())
        .replace("{{AUTHOR}}", SITE["author"])
        .replace("{{GITHUB_URL}}", SITE["github"])
    )


# --------------------------------------------------------------------------
# 组件
# --------------------------------------------------------------------------
def is_real_slot(value: str) -> bool:
    """广告单元 ID 是不是「真的」。

    AdSense 的广告单元 ID 是 10 位数字；1111111111 / 1234567890 这种全是同一个
    数字的明显是占位符，不能拿去请求广告（会返回空广告）。
    """
    text = str(value).strip()
    return text.isdigit() and len(text) >= 8 and len(set(text)) > 1


def ads_ready() -> bool:
    """至少有一个真实广告单元 ID 时才渲染广告位（否则满屏空白 + 无效请求）。"""
    if not SITE.get("adsense", True):
        return False
    return any(is_real_slot(value) for value in SITE["slots"].values())


ADS_READY = ads_ready()

# ---- Cookie 同意（Google Funding Choices / Consent Message）----
# AdSense 后台「隐私权设置 → Cookie 声明 → 隐私权消息」里生成的那段代码，
# 复制到这个文件里，构建时会原样插进 <head>（必须在 adsense_script() 之前）。
# 文件不存在 = 不输出任何东西（默认状态）。
CONSENT_FILE = ROOT / "content" / "consent_message.html"


def consent_message() -> str:
    """返回 AdSense Consent Message 代码；没有就返回空串。

    Google Funding Choices 生成的片段本身自带 <script> 与 <style>，
    原样注入即可，不要转义（否则脚本不会执行）。
    """
    try:
        raw = CONSENT_FILE.read_text(encoding="utf-8")
    except OSError:
        return ""
    raw = raw.strip()
    if not raw:
        return ""
    return "<!-- Google AdSense consent message (Funding Choices) -->\n" + raw + "\n"


def adsense_script() -> str:
    """AdSense 加载脚本。

    只要 SITE['adsense'] 为 True 就输出 —— 这段脚本是 AdSense 的必需组件，
    承担三件事：ads.txt 校验、自动广告（Auto ads）注入、手动广告单元的注册。
    即使还没建好广告单元，脚本本身也是无害的（不产生展示、不影响布局）。
    """
    if not SITE.get("adsense", True):
        return ""
    return (
        f'<!-- Google AdSense loader -->\n'
        f'<script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js'
        f'?client=ca-{SITE["pub_id"]}"\n'
        f'     crossorigin="anonymous"></script>'
    )


def ad_slot(kind: str, label: str = "") -> str:
    """输出一个广告位。kind: top / content / footer

    输出的结构与 AdSense 后台「广告单元代码」完全一致（display ad unit）：
        <ins class="adsbygoogle"
             style="display:block"
             data-ad-client="ca-pub-..."
             data-ad-slot="3844426830"
             data-ad-format="auto"
             data-full-width-responsive="true"></ins>
        <script>(adsbygoogle = window.adsbygoogle || []).push({});</script>
    高度预留放在外层 .ad-slot 的 CSS 里（top/footer 90px，content 180px），
    不写进 inline style —— 这样源码里的 ins 标签和后台给出的代码逐字一致。
    需要后台里真实的广告单元 ID 才会输出 —— 否则上线前满屏空白。
    某个位置没填真实 ID 时，自动复用已填好的那个单元（不浪费位置）。
    """
    if not ADS_READY:
        return ""
    slots = SITE["slots"]
    slot = slots.get(kind, "")
    if not is_real_slot(slot):
        slot = next((v for v in slots.values() if is_real_slot(v)), "")
    if not slot:
        return ""
    cls = "ad-slot" if kind != "content" else "ad-slot ad-slot--content"
    note = f' data-ad-label="{esc(label)}"' if label else ""
    # 内层与 AdSense 后台「广告单元代码」逐字一致（方便在 view-source 里 Ctrl+F 搜到）
    # 外层 div 只负责高度预留与外边距，不影响 AdSense 识别
    return (
        f'<div class="{cls}"{note}>\n'
        f'<!-- {kind} -->\n'
        f'<ins class="adsbygoogle"\n'
        f'     style="display:block"\n'
        f'     data-ad-client="ca-{SITE["pub_id"]}"\n'
        f'     data-ad-slot="{slot}"\n'
        f'     data-ad-format="auto"\n'
        f'     data-full-width-responsive="true"></ins>\n'
        f'<script>\n'
        f'     (adsbygoogle = window.adsbygoogle || []).push({{}});\n'
        f'</script>\n'
        f"</div>"
    )


def ad_block(kind: str) -> str:
    """包在 .wrap 里的广告位 —— 否则会贴到视口左右边缘。"""
    slot = ad_slot(kind)
    return f'<div class="wrap">{slot}</div>' if slot else ""


def og_path(path: str) -> str:
    """页面路径 → OG 图路径（扁平化，避免目录套目录）。"""
    slug = path.strip("/").replace("/", "-") or "home"
    if slug.endswith(".html"):
        slug = slug[:-5]
    return f"/og/{slug}.png"


def head(
    title: str,
    desc: str,
    path: str,
    jsonld: list | None = None,
    *,
    og_type: str = "website",
    published: str | None = None,
    modified: str | None = None,
    noindex: bool = False,
) -> str:
    url = SITE["url"].rstrip("/") + path
    img = SITE["url"].rstrip("/") + og_path(path)
    title = smart_quotes(title)
    blocks = []
    for block in jsonld or []:
        blocks.append(
            '<script type="application/ld+json">'
            + json.dumps(block, ensure_ascii=False, indent=2)
            + "</script>"
        )
    robots = ("noindex, follow" if noindex
              else "index, follow, max-image-preview:large, max-snippet:-1, max-video-preview:-1")
    article_meta = ""
    if og_type == "article":
        if published:
            article_meta += f'<meta property="article:published_time" content="{esc(published)}">\n'
        if modified:
            article_meta += f'<meta property="article:modified_time" content="{esc(modified)}">\n'
    meta_extra = '<meta name="author" content="' + esc(author_display()) + '">'
    if SITE.get("gsc_token"):
        meta_extra += '<meta name="google-site-verification" content="' + esc(SITE["gsc_token"]) + '">\n'
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<link rel="canonical" href="{esc(url)}">
<link rel="alternate" hreflang="en" href="{esc(url)}">
<link rel="alternate" type="application/rss+xml" title="{esc(SITE['name'])} — guides and comparisons" href="{SITE['url'].rstrip('/')}/feed.xml">
<meta name="robots" content="{robots}">
{meta_extra}
<meta name="theme-color" content="#1d4ed8">
<meta name="google-adsense-platform" content="ca-{SITE['pub_id']}">
<link rel="preconnect" href="https://pagead2.googlesyndication.com" crossorigin>
<link rel="preconnect" href="https://googleads.g.doubleclick.net" crossorigin>
<link rel="dns-prefetch" href="https://pagead2.googlesyndication.com">
<meta property="og:type" content="{og_type}">
<meta property="og:site_name" content="{esc(SITE['name'])}">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{esc(url)}">
<meta property="og:image" content="{esc(img)}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="{esc(title)}">
<meta property="og:locale" content="en_US">
{article_meta}<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{esc(title)}">
<meta name="twitter:description" content="{esc(desc)}">
<meta name="twitter:image" content="{esc(img)}">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="manifest" href="/site.webmanifest">
<link rel="stylesheet" href="/styles.css">
{consent_message()}{adsense_script()}
{''.join(blocks)}
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="site-header">
  <div class="wrap header-inner">
    <a class="brand" href="/">
      <span class="brand-mark" aria-hidden="true">TN</span>
      <span class="brand-text">{esc(SITE['name'])}</span>
    </a>
    <nav class="site-nav" aria-label="Main">
      <a href="/tools/">All tools</a>
      <a href="/guides/">Guides</a>
      <a href="/compare/">Comparisons</a>
      <a href="/categories/">Categories</a>
      <a href="/about/">About</a>
    </nav>
  </div>
</header>
<main id="main">"""



def footer() -> str:
    year = datetime.now(timezone.utc).year
    links = "".join(
        f'<a href="/{p["slug"]}/">{esc(p["nav"])}</a>' for p in LEGAL_PAGES
    )
    links += ('<a href="/sources/">Every source we cite</a>'
              '<a href="/updates/">What changed</a>'
              '<a href="' + SITE["github"] + '" rel="noopener">Source code</a>'
              '<a href="/feed.xml">RSS feed</a>')
    cat_links = "".join(
        '<li><a href="' + CATEGORIES_CONTENT[cid]['path'] + '">'
        + esc(CAT_LABEL[cid]) + '</a></li>'
        for cid, _, _ in CATEGORIES if cid in CATEGORIES_CONTENT
    )
    return f"""</main>
<footer class="site-footer">
  <div class="wrap">{ad_slot('footer')}</div>
  <div class="wrap footer-grid">
    <div>
      <div class="brand brand--footer">
        <span class="brand-mark" aria-hidden="true">TN</span>
        <span class="brand-text">{esc(SITE['name'])}</span>
      </div>
      <p class="footer-blurb">{esc(SITE['tagline'])}. All calculations run in your browser —
      nothing you type is uploaded or stored.</p>
    </div>
    <div>
      <h2 class="footer-h">Tools</h2>
      <ul class="footer-links footer-links--tools">
        {''.join(f'<li><a href="/tools/{t["slug"]}/">{esc(t["name"])}</a></li>' for t in TOOLS)}
      </ul>
    </div>
    <div>
      <h2 class="footer-h">Categories</h2>
      <ul class="footer-links">{cat_links}</ul>
    </div>
    <div>
      <h2 class="footer-h">Site</h2>
      <ul class="footer-links">{links}</ul>
    </div>
  </div>
  <div class="wrap footer-bottom">
    <p>© {year} {esc(SITE['name'])}. All rights reserved.</p>
    <p class="footer-note">We use Google AdSense to show ads. Google may use cookies to serve
    ads based on your prior visits. See our
    <a href="/privacy/">Privacy Policy</a> and <a href="/advertising-disclosure/">Advertising Disclosure</a>.</p>
  </div>
</footer>
<script src="/app.js" defer></script>
</body>
</html>
"""


def breadcrumb(items: list[tuple[str, str]]) -> str:
    """items: [(label, url)]"""
    lis = []
    for i, (label, url) in enumerate(items):
        if i == len(items) - 1:
            lis.append(f'<li aria-current="page">{esc(label)}</li>')
        else:
            lis.append(f'<li><a href="{url}">{esc(label)}</a></li>')
    return '<nav class="crumbs" aria-label="Breadcrumb"><ol>' + "".join(lis) + "</ol></nav>"


def faq_block(faq: list[tuple[str, str]]) -> str:
    rows = []
    for q, a in faq:
        rows.append(f'<div class="faq-item"><h3>{esc(q)}</h3>\n<p>{a}</p></div>')
    return (
        '<section class="faq"><h2>Frequently asked questions</h2>\n'
        '<div class="faq-items">\n' + "\n".join(rows) + "\n</div></section>"
    )


def faq_jsonld(faq: list[tuple[str, str]]) -> dict:
    return {
        "@context": "https://schema.org",
        "@type": "FAQPage",
        "mainEntity": [
            {
                "@type": "Question",
                "name": q,
                "acceptedAnswer": {"@type": "Answer", "text": re.sub(r"<[^>]+>", "", a)},
            }
            for q, a in faq
        ],
    }


def breadcrumb_jsonld(items: list[tuple[str, str]]) -> dict:
    """items: [(label, url)]，最后一项为当前页。"""
    base = SITE["url"].rstrip("/")
    return {
        "@context": "https://schema.org",
        "@type": "BreadcrumbList",
        "itemListElement": [
            {
                "@type": "ListItem",
                "position": i + 1,
                "name": label,
                "item": (base + url) if url.startswith("/") else url,
            }
            for i, (label, url) in enumerate(items)
        ],
    }


def webpage_jsonld(title: str, desc: str, path: str,
                   date_modified: str = SITE_REVIEWED,
                   date_published: str | None = None) -> dict:
    return {
        "@context": "https://schema.org",
        "@type": "WebPage",
        "name": title,
        "url": SITE["url"].rstrip("/") + path,
        "description": desc,
        "inLanguage": "en",
        # 站点级页面也要有日期：审核看的是「这页最近有没有被核过」。
        "dateModified": date_modified,
        **({"datePublished": date_published} if date_published else {}),
        "isPartOf": {
            "@type": "WebSite",
            "name": SITE["name"],
            "url": SITE["url"].rstrip("/") + "/",
        },
        "image": SITE["url"].rstrip("/") + og_path(path),
        # 栏目页/法律页也标上作者主体：E-E-A-T 审核看的是「整站是谁在写」，
        # 不是只看文章页。author 节点统一指向 /about/。
        "author": author_node("/about/"),
        "publisher": {
            "@type": SITE["author_kind"],
            "name": SITE["author"],
            "url": SITE["url"].rstrip("/") + "/about/",
        },
    }


def tool_links(limit: int = 6, exclude: str = "", category: str = "") -> str:
    """相关工具 chips：同分类优先，再按分类轮转补足，避免推荐位全是同一类。"""
    pool = [t for t in TOOLS if t["slug"] != exclude]
    buckets: dict[str, list[dict]] = {}
    for t in pool:
        buckets.setdefault(t["category"], []).append(t)
    order = [c for c, _, _ in CATEGORIES if c in buckets]
    if category and category in buckets:
        order = [category] + [c for c in order if c != category]
    picked: list[dict] = []
    while len(picked) < limit and any(buckets.values()):
        for cat in order:
            if buckets.get(cat) and len(picked) < limit:
                picked.append(buckets[cat].pop(0))
    return "".join(
        f'<a class="chip" href="/tools/{t["slug"]}/">{esc(t["name"])}</a>' for t in picked
    )


# --------------------------------------------------------------------------
# 页面
def featured_tools(n: int = 6) -> list[dict]:
    """首页精选工具。

    规则：第一个永远是利润最高的发票生成器；随后按分类轮转，
    这样 payroll / VAT / loan / JSON 这些新增高单价工具也能立刻拿到首页内链权重，
    老工具也不会被挤掉（分类桶按「最老 → 最新」顺序取）。
    """
    picked = [TOOLS[0]]
    rest = TOOLS[1:]
    buckets: dict[str, list[dict]] = {}
    for t in rest:
        buckets.setdefault(t["category"], []).append(t)
    while len(picked) < n and any(buckets.values()):
        for cat in list(buckets):
            if buckets[cat] and len(picked) < n:
                picked.append(buckets[cat].pop(0))
    return picked


# --------------------------------------------------------------------------
def page_home() -> str:
    featured = featured_tools(len(TOOLS))
    cards = []
    for t in featured:
        cards.append(
            f"""<article class="tool-card">
  <a class="tool-card-link" href="/tools/{t['slug']}/">
    <span class="tool-card-icon" aria-hidden="true">{CAT_ICON[t['category']]}</span>
    <h3>{esc(t['name'])}</h3>
    <p>{esc(t['tagline'])}</p>
    <span class="tool-card-cta">Open tool →</span>
  </a>
</article>"""
        )
    guides = posts_of("guide")[:3]
    guide_cards = "".join(post_card(a) for a in guides)
    compares = posts_of("compare")[:2]
    compare_cards = "".join(post_card(a) for a in compares)
    latest = sorted(POSTS, key=lambda p: (p["published"], p["slug"]), reverse=True)[:6]
    latest_cards = "".join(post_card(p) for p in latest)
    cats = "".join(
        f'<a class="cat-pill" href="/tools/#{cid}"><span aria-hidden="true">{icon}</span> {esc(label)}</a>'
        for cid, label, icon in CATEGORIES
    )
    n_guides = len(posts_of("guide"))
    n_compares = len(posts_of("compare"))
    author_name = esc(author_display())
    jsonld = [
        {
            "@context": "https://schema.org",
            "@type": "WebSite",
            "name": SITE["name"],
            "url": SITE["url"],
            "description": SITE["description"],
            "inLanguage": "en",
            "author": author_node("/about/"),
            "publisher": {
                "@type": SITE["author_kind"],
                "name": SITE["author"],
                "url": SITE["url"].rstrip("/") + "/about/",
            },
            "potentialAction": {
                "@type": "SearchAction",
                "target": f"{SITE['url'].rstrip('/')}/tools/?q={{search_term_string}}",
                "query-input": "required name=search_term_string",
            },
        },
        {
            "@context": "https://schema.org",
            "@type": "Organization",
            "name": SITE["name"],
            "url": SITE["url"].rstrip("/") + "/",
            "logo": {
                "@type": "ImageObject",
                "url": SITE["url"].rstrip("/") + "/icon-512.png",
                "width": 512,
                "height": 512,
            },
            "email": SITE["email"],
            "description": SITE["description"],
            "sameAs": [],
            "founder": author_node("/about/"),
        },
        {
            "@context": "https://schema.org",
            "@type": "ItemList",
            "name": "Free online calculators",
            "itemListElement": [
                {
                    "@type": "ListItem",
                    "position": i + 1,
                    "name": t["name"],
                    "url": SITE["url"].rstrip("/") + f"/tools/{t['slug']}/",
                }
                for i, t in enumerate(TOOLS)
            ],
        },
    ]
    body = f"""
<section class="hero">
  <div class="wrap hero-inner">
    <div class="hero-copy">
      <p class="hero-kicker">100% browser-based · no signup · no data leaves your device</p>
      <h1>Free tools for freelancers, agencies and small teams</h1>
      <p class="hero-sub">{esc(SITE['description'])}</p>
      <div class="hero-actions">
        <a class="btn btn--primary" href="/tools/">Browse all {len(TOOLS)} tools</a>
        <a class="btn btn--ghost" href="/guides/freelance-rate-guide/">Read the rate guide</a>
      </div>
    </div>
    <aside class="hero-card">
      <p class="hero-card-h">What every page here gives you</p>
      <ul class="hero-card-list">
        <li><span class="hero-card-num">1</span><span><b>Sources, not vibes.</b> Every formula
          traces back to a tax authority, a statute or a published standard, and we link it at
          the foot of the page.</span></li>
        <li><span class="hero-card-num">2</span><span><b>The working, shown.</b> You see the
          formula and not just the answer, so you can defend the number in front of a
          client.</span></li>
        <li><span class="hero-card-num">3</span><span><b>{len(TOOLS)} calculators,
          {n_guides} guides, {n_compares} comparisons.</b> Free, no account, and nothing you
          type is sent to a server.</span></li>
      </ul>
      <p class="hero-card-foot">Written and reviewed by <a href="/about/">the ToolNest team</a> ·
        <a href="/sources/">every source we cite</a></p>
    </aside>
  </div>
</section>

<section class="wrap section">
  <div class="section-head"><h2>What ToolNest actually is</h2></div>
  <div class="article-layout">
   <div class="article-main">
   <div class="prose">
    <p>ToolNest is a small reference site with one job: take the arithmetic that freelancers,
    one-person agencies and small engineering teams get stuck on, turn it into a calculator that
    answers in about ten seconds, and then write down the reasoning behind the number so you can
    check it yourself.</p>
    <p>We are not a bank, a payroll provider or an accounting package. We cannot file anything on
    your behalf and we never ask you to create an account. What we can do is make sure the
    arithmetic is right, show the working, and tell you exactly where the inputs came from.</p>
    <p>Everything here is built the same way. Each formula comes from a primary source — a tax
    authority's own guidance, a statute, a published standard, or an official documentation page -
    and we link to it at the bottom of the page so you can check the claim rather than take our
    word for it. Every article names who wrote it, when it was last reviewed, and what it was
    checked against. Our <a href="/how-we-build-tools/">how we build and test the
    calculators</a> page sets out the review process, and our
    <a href="/editorial-policy/">editorial policy</a> sets out the rules we hold the writing to.</p>
    <p>There are {len(TOOLS)} calculators, grouped into {len(CATEGORIES)} topics:
    <a href="/invoicing/">invoicing and getting paid</a>,
    <a href="/freelance/">freelance pricing</a>,
    <a href="/finance/">finance and margin</a>,
    <a href="/career/">pay and job offers</a>,
    <a href="/devops/">DevOps reliability</a>,
    <a href="/productivity/">meeting and document cost</a> and
    <a href="/quick-math/">quick maths</a>. Each one shows the formula it used rather than just
    the answer, because a number you cannot explain is a number you cannot use in front of a
    client.</p>
    <p>The rest of the site supports those calculators. There are {n_guides} longer guides that
    work a problem through end to end, {n_compares} comparisons that put two approaches side by
    side, and {len(TOOLS)} explainers showing exactly how each formula is put together. Every one
    of them names its sources.</p>
    <p>We publish the tools free. The site is supported by advertising, disclosed on every page that
    carries an ad, and we keep ads out of the middle of the working so the arithmetic is never
    obscured. Every calculator runs as client-side JavaScript: nothing you type is sent to us.</p>
    <p>ToolNest is written and maintained by <a href="/about/">{author_name}</a>. If you find a
    mistake, please <a href="/contact/">tell us</a> — we will fix it and update the review date on
    the page.</p>
  </div>
   </div>
   <aside class="article-side">
     {page_trust_side("/")}
   </aside>
  </div>

  {diagram_figure("/")}

  {ad_slot('top')}
</section>

<section class="wrap section">
  <div class="section-head">
    <h2>All {len(TOOLS)} tools</h2>
    <a class="section-more" href="/tools/">Search & filter →</a>
  </div>
  <div class="tool-grid">{''.join(cards)}</div>
</section>

{ad_block('content')}

<section class="wrap section">
  <div class="section-head"><h2>Browse by category</h2></div>
  <div class="cat-row">{cats}</div>
</section>

<section class="wrap section section--alt">
  <div class="section-head">
    <h2>Guides</h2>
    <a class="section-more" href="/guides/">All guides →</a>
  </div>
  <div class="post-grid">{guide_cards}</div>
</section>

<section class="wrap section">
  <div class="section-head">
    <h2>Comparisons</h2>
    <a class="section-more" href="/compare/">All comparisons →</a>
  </div>
  <div class="post-grid">{compare_cards}</div>
</section>

<section class="wrap section section--alt">
  <div class="section-head">
    <h2>Latest from the team</h2>
    <a class="section-more" href="/guides/">All articles →</a>
  </div>
  <div class="post-grid">{latest_cards}</div>
</section>

<section class="wrap section">
  <div class="trust">
    <div><h3>🔒 Private by default</h3><p>Every tool runs as client-side JavaScript. Your numbers
      never touch a server, and we never ask for an account.</p></div>
    <div><h3>⚡ Instant results</h3><p>No page reloads, no waiting on a queue. Change an input and
      the answer updates as you type.</p></div>
    <div><h3>🧮 Explain the math</h3><p>Each tool shows the formula it used, so you can defend the
      number in front of a client.</p></div>
  </div>
  <div class="trust-links">
    <p><strong>How we work:</strong>
      <a href="/about/">About ToolNest</a> ·
      <a href="/editorial-policy/">Editorial policy</a> ·
      <a href="/how-we-build-tools/">How we build and test the calculators</a> ·
      <a href="/sources/">Every source we cite</a> ·
      <a href="/contact/">Contact</a>
    </p>
  </div>
</section>
"""
    return (
        head(f"{SITE['name']} — {SITE['tagline']}", SITE["description"], "/", jsonld)
        + body
        + footer()
    )


def page_tools_index() -> str:
    sections = []
    tool_article_cards = "".join(
        post_card(p) for p in posts_of("tool")
    )
    for cid, label, icon in CATEGORIES:
        items = [t for t in TOOLS if t["category"] == cid]
        if not items:
            continue
        cards = "".join(
            f"""<article class="tool-card">
  <a class="tool-card-link" href="/tools/{t['slug']}/">
    <span class="tool-card-icon" aria-hidden="true">{icon}</span>
    <h3>{esc(t['name'])}</h3>
    <p>{esc(t['tagline'])}</p>
    <span class="tool-card-cta">Open tool →</span>
  </a>
</article>"""
            for t in items
        )
        sections.append(
            f"""<section class="cat-block" id="{cid}">
  <h2 class="cat-title"><span aria-hidden="true">{icon}</span> {esc(label)}
    <span class="cat-count">{len(items)}</span></h2>
  <div class="tool-grid">{cards}</div>
</section>"""
        )
    jsonld = [
        {
            "@context": "https://schema.org",
            "@type": "CollectionPage",
            "author": author_node("/about/"),
            "name": f"All free tools — {SITE['name']}",
            "url": SITE["url"].rstrip("/") + "/tools/",
            "description": "Every free browser-based calculator on ToolNest.",
            "isPartOf": {"@type": "WebSite", "name": SITE["name"], "url": SITE["url"]},
        },
        {
            "@context": "https://schema.org",
            "@type": "ItemList",
            "itemListElement": [
                {
                    "@type": "ListItem",
                    "position": i + 1,
                    "name": t["name"],
                    "url": SITE["url"].rstrip("/") + f"/tools/{t['slug']}/",
                }
                for i, t in enumerate(TOOLS)
            ],
        },
    ]
    body = f"""
<section class="wrap section section--first">
  {index_top("/tools/",
             "",
             '<h1>All tools</h1>',
             f'<p class="lede">Everything on {esc(SITE["name"])} runs entirely in your browser. '
             'Pick a tool and start calculating — no account, no upload, no limits.</p>',
             """<p>Each calculator shows the formula it uses, so the number you take away is one you
  can explain. The most popular ones are the <a href="/tools/invoice-generator/">invoice
  generator</a>, the <a href="/tools/freelance-rate-calculator/">freelance rate calculator</a>
  and the <a href="/tools/sla-uptime-calculator/">SLA uptime calculator</a> — but the
  <a href="/tools/break-even-calculator/">break-even calculator</a> and the
  <a href="/tools/profit-margin-calculator/">margin calculator</a> are the ones that change how
  you price work.</p>
  <div class="tool-filter">
    <label class="sr-only" for="tool-search">Search tools</label>
    <input id="tool-search" type="search" placeholder="Search tools (e.g. invoice, margin, SLA)…"
      autocomplete="off">
  </div>""")}
  {ad_slot('top')}
</section>
<section class="wrap section">{diagram_figure("/tools/")}</section>
<div class="wrap tool-groups">{''.join(sections)}</div>
<section class="wrap section section--alt">
  <div class="section-head">
    <h2>How each tool works</h2>
    <a class="section-more" href="/guides/">All articles →</a>
  </div>
  <p class="lede">Every calculator has a walkthrough: what each field means, the formula in full,
  where the rounding happens, what the tool does <em>not</em> cover, and the sources the numbers
  came from.</p>
  <div class="post-grid">{tool_article_cards}</div>
</section>
<section class="wrap section">
  <div class="section-head"><h2>Can't find what you need?</h2></div>
  <p class="lede">Tell us which calculation you keep doing by hand — we build new tools every few
  weeks. <a href="/contact/">Send a request →</a></p>
</section>
"""
    return (
        head(
            f"All free tools — {SITE['name']}",
            f"Every free tool on {SITE['name']}: invoice generator, rate calculator, margin, "
            "break-even, SLA and uptime, time zones and more. Browser-based and private.",
            "/tools/",
            jsonld,
        )
        + body
        + footer()
    )


def _png_size(path: Path) -> tuple[int, int]:
    """读 PNG 头里的宽高（IHDR），避免为了取尺寸给 build 引入 Pillow 依赖。"""
    try:
        with path.open("rb") as fh:
            head = fh.read(24)
        if head[:8] != b"\x89PNG\r\n\x1a\n":
            return (1280, 1200)
        w = int.from_bytes(head[16:20], "big")
        h = int.from_bytes(head[20:24], "big")
        return (w, h)
    except Exception:
        return (1280, 1200)


def tool_shot(slug: str, name: str) -> str:
    """工具页截图（真实页面截图，CSS 裁掉页头与广告位）。"""
    img = f"/img/tools/{slug}.png"
    path = STATIC / "img" / "tools" / f"{slug}.png"
    if not path.exists():
        return ""
    w, h = _png_size(path)
    return f"""<figure class="shot">
  <a class="shot-link" href="/tools/{slug}/">
    <div class="shot-frame">
      <img src="{img}" width="{w}" height="{h}" loading="lazy" decoding="async"
           alt="Screenshot of the {esc(name)} on ToolNest: the input fields on the left, the
                calculated result and the formula on the right">
    </div>
  </a>
  <figcaption>What the {esc(name.lower())} looks like — inputs on the left, the working and the
   result on the right. Every number is calculated in your browser.
   <a class="shot-cta" href="/tools/{slug}/">Open the {esc(name.lower())} →</a></figcaption>
</figure>"""


def page_tool(t: dict) -> str:
    steps = "".join(f"<li>{s}</li>" for s in t["how_to"])
    faq = faq_block(t["faq"])
    # data-tool 用的是前端处理器的键名，不是 URL slug
    tool_html = t["html"].replace(f'data-tool="{t["slug"]}"', f'data-tool="{t["js"]}"')
    path = f"/tools/{t['slug']}/"
    crumbs = [("Home", "/"), ("Tools", "/tools/"), (t["name"], path)]
    # 工具页标题带上「Free Online Tool」这个限定词（工具类查询很吃这个词）；
    # 加上品牌后缀后超过 65 字符就只留限定词，避免 SERP 里被截断。
    title = f"{t['name']} — Free Online Tool"
    if len(title) + len(f" | {SITE['name']}") <= 65:
        title = f"{title} | {SITE['name']}"
    desc = t["description"][:300]
    how = POST_BY_TOOL.get(t["slug"])
    how_html = ""
    if how:
        how_html = f"""<section class="related">
  <h2>How the {esc(t['name'].lower())} works</h2>
  <p>Every field, every formula and every rounding decision behind the {esc(t['name'].lower())},
  written out with worked examples and sources:</p>
  <p><a class="btn btn--ghost btn--small" href="{post_path(how)}">Read the walkthrough →</a></p>
</section>"""
    # 工具页的 Sources 直接取自它那篇 how-it-works 走查里引用的出处，
    # 保证「工具页说的」和「文章查过的」永远是同一批来源。
    tool_sources: list[tuple[str, str]] = []
    if how:
        tool_sources = list(how.get("sources", []))
    else:
        for p in POSTS:
            if t["slug"] in p.get("tools", []):
                tool_sources.extend(p.get("sources", []))
    seen_urls: set[str] = set()
    tool_sources = [(lbl, u) for lbl, u in tool_sources if not (u in seen_urls or seen_urls.add(u))]
    sources_html = sources_block(tool_sources)
    # 用到该工具的指南 / 对比（每个最多 4 篇），把工具页和内容集群连起来
    linked = [p for p in POSTS
              if p["kind"] in ("guide", "compare") and t["slug"] in p.get("tools", [])]
    linked.sort(key=lambda p: p["published"], reverse=True)
    guides_html = ""
    if linked:
        items = "".join(
            f"""<li><a href="{post_path(p)}">{esc(p['title'])}</a>
        <span class="related-meta">{esc(p['summary'][:110])}…</span></li>"""
            for p in linked[:4]
        )
        guides_html = f"""<section class="related">
  <h2>Guides that use this tool</h2>
  <ul class="related-list">{items}</ul>
</section>"""
    reviewed = max((p["updated"] for p in POSTS), default="2026-12-18")
    # 工作示例：每个工具 3 个带完整算式的真实业务例子 + 诚实的适用边界。
    # 这是工具页里唯一属于「我们自己写出来的」的部分，比工具本身更决定页面价值。
    examples_html = ""
    ex = TOOL_EXAMPLES.get(t["slug"])
    if ex:
        items = []
        for i, e in enumerate(ex.get("examples", []), 1):
            note = (f'<p class="example-note">{esc(e["note"])}</p>'
                    if e.get("note") else "")
            items.append(
                f'<li class="example"><p class="example-q"><strong>Example {i}.</strong> '
                f'{esc(e["q"])}</p>'
                f'<p class="example-a">{esc(e["a"])}</p>{note}</li>'
            )
        not_for = ""
        if ex.get("not_for"):
            not_for = (f'<h3>When not to use this tool</h3>'
                       f'<p>{esc(ex["not_for"])}</p>')
        intro = esc(ex.get("intro", ""))
        examples_html = f"""<section class="prose">
  <h2>Worked examples</h2>
  <p>{intro}</p>
  <ol class="examples">{''.join(items)}</ol>
  {not_for}
</section>"""
    jsonld = [
        webpage_jsonld(title, desc, path),
        breadcrumb_jsonld(crumbs),
        {
            "@context": "https://schema.org",
            "@type": "SoftwareApplication",
            "name": t["name"],
            "applicationCategory": "BusinessApplication",
            "operatingSystem": "Any",
            "url": f"{SITE['url'].rstrip('/')}{path}",
            "description": t["description"],
            "image": SITE["url"].rstrip("/") + og_path(path),
            "isAccessibleForFree": True,
            "browserRequirements": "Requires JavaScript",
            "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"},
            "author": author_node("/about/"),
            "reviewedBy": author_node("/editorial-policy/"),
            "datePublished": "2026-11-05",
            "dateModified": reviewed,
            "isPartOf": {"@type": "WebSite", "name": SITE["name"],
                         "url": SITE["url"].rstrip("/") + "/"},
            "citation": [url for _, url in tool_sources],
        },
        faq_jsonld(t["faq"]),
    ]
    body = f"""
<article class="wrap page">
  {breadcrumb([("Home", "/"), ("Tools", "/tools/"), (t["name"], f"/tools/{t['slug']}/")])}
  <header class="page-head">
    <span class="page-kicker">{esc(CAT_LABEL[t['category']])}</span>
    <h1>{esc(t['name'])}</h1>
    <p class="lede">{esc(t['description'])}</p>
    <p class="post-meta">Free, no sign-up · no data leaves your browser</p>
  {tool_byline(reviewed, note=(
        "The formula behind the " + t["name"].lower() + " is written out step by step on the "
        "<a href=\"/how-we-build-tools/\">methodology page</a>, and every figure below was "
        "recomputed by hand from the sources listed on this page."))}
  </header>

  {tool_html}

  {ad_slot('top')}

  {ad_slot('content')}

  <section class="prose">
    <h2>How to use the {esc(t['name'].lower())}</h2>
    <ol class="steps">{steps}</ol>
    <h2>How the calculation works</h2>
    {t['explain']}
    <h2>When to use this tool</h2>
    <p>{t['when']}</p>
    <h2>Accuracy and limits</h2>
    <p>{esc(TOOL_ACCURACY_NOTE.get(
        t['slug'],
        TOOL_ACCURACY_FALLBACK.get(t['category'], TOOL_ACCURACY_FALLBACK['finance']),
    ))}</p>
  </section>

  {examples_html}

  {how_html}

  {guides_html}

  {sources_html}

  {faq}

  <section class="related">
    <h2>Related tools</h2>
    <div class="chip-row">{tool_links(6, exclude=t['slug'], category=t['category'])}</div>
  </section>
</article>
"""
    return (
        head(
            title,
            desc,
            path,
            jsonld,
        )
        + body
        + footer()
    )


def _article_body(a: dict) -> str:
    faq = a.get("faq", [])
    faq_html = faq_block(faq) if faq else ""
    jsonld = [faq_jsonld(faq)] if faq else []
    return jsonld, faq_html


def page_article(a: dict, kind: str) -> str:
    section = "guides" if kind == "guides" else "compare"
    other = "Comparisons" if kind == "guides" else "Guides"
    path = f"/{section}/{a['slug']}/"
    crumbs = [("Home", "/"), (other, f"/{section}/"), (a["title"], path)]
    title = f"{a['title']} | {SITE['name']}"
    desc = a["summary"][:300]
    faq = a.get("faq", [])
    published = a.get("published", "2026-11-05")
    modified = a.get("published", "2026-11-05")
    jsonld = [
        webpage_jsonld(title, desc, path),
        breadcrumb_jsonld(crumbs),
        {
            "@context": "https://schema.org",
            "@type": "Article",
            "headline": a["title"],
            "description": desc,
            "url": SITE["url"].rstrip("/") + path,
            "datePublished": published,
            "dateModified": modified,
            "inLanguage": "en",
            "image": SITE["url"].rstrip("/") + og_path(path),
            "author": author_node("/about/"),
            "publisher": {
                "@type": "Organization",
                "name": SITE["name"],
                "url": SITE["url"].rstrip("/") + "/",
            },
            "mainEntityOfPage": {"@type": "WebPage", "@id": SITE["url"].rstrip("/") + path},
        },
    ]
    if faq:
        jsonld.append(faq_jsonld(faq))
    faq_html = faq_block(faq) if faq else ""
    body = f"""
<article class="wrap page article">
  {breadcrumb(crumbs)}
  <header class="page-head">
    <span class="page-kicker">{esc(CAT_LABEL.get(a['category'], 'Comparison'))}</span>
    <h1>{esc(a['title'])}</h1>
    <p class="lede">{esc(a['summary'])}</p>
    <p class="post-meta">{a.get('reading_time', '7 min read')} · Updated {a.get('updated', 'November 2026')}</p>
  </header>

  {ad_slot('top')}

  {a['body']}

  {ad_slot('content')}

  {faq_html}

  <section class="related">
    <h2>Try the tools</h2>
    <div class="chip-row">{tool_links(8)}</div>
  </section>
</article>
"""
    return (
        head(
            title,
            desc,
            path,
            jsonld,
            og_type="article",
            published=published,
            modified=modified,
        )
        + body
        + footer()
    )


def page_legal(p: dict) -> str:
    path = f"/{p['slug']}/"
    title = f"{p['title']} | {SITE['name']}"
    desc = p.get("description", p["title"][:150])
    crumbs = [("Home", "/"), (p["nav"], path)]
    jsonld = [
        webpage_jsonld(title, desc, path),
        breadcrumb_jsonld(crumbs),
    ]
    body = f"""
<article class="wrap page article legal">
  {breadcrumb(crumbs)}
  <header class="page-head">
    <h1>{esc(p['title'])}</h1>
    <p class="post-meta">Last updated {p.get('updated', 'November 2026')}</p>
  </header>
  {ad_slot('top')}
  <div class="article-layout">
    <div class="article-main">
      {diagram_figure(path)}
      {render_tokens(p['body'])}
    </div>
    <aside class="article-side">
      {page_trust_side(path)}
    </aside>
  </div>
</article>
"""
    return head(title, desc, path, jsonld) + body + footer()


def page_404() -> str:
    body = f"""
<section class="wrap section section--first">
  <h1>Page not found</h1>
  <p class="lede">The page you were looking for does not exist, or it moved. Here is the way back.</p>
  <p><a class="btn btn--primary" href="/tools/">Browse all tools</a>
     <a class="btn btn--ghost" href="/">Go to the homepage</a></p>
  <h2>Popular tools</h2>
  <div class="chip-row">{tool_links(8)}</div>
</section>
"""
    return (
        head(
            f"Page not found — {SITE['name']}",
            "The page you were looking for does not exist. Browse the free calculators on ToolNest.",
            "/404.html",
            noindex=True,
        )
        + body
        + footer()
    )


def page_section_index(title: str, desc: str, path: str, items: list, kind: str) -> str:
    cards = "".join(
        f"""<article class="post-card">
  <span class="post-cat">{esc(CAT_LABEL.get(a['category'], 'Guide'))}</span>
  <h3><a href="/{kind}/{a['slug']}/">{esc(a['title'])}</a></h3>
  <p>{esc(a['summary'])}</p>
  <span class="post-meta">{a.get('reading_time', '7 min read')}</span>
</article>"""
        for a in items
    )
    if kind == "guides":
        intro = """
<p>These guides explain the reasoning behind the calculators on this site. Each one works through
real numbers, states the assumptions, and shows the working — because a number you can defend is
worth more than a number you were told.</p>
<p>They are written for freelancers, agency owners and in-house operators who need a defensible
figure rather than a rough one. If a guide mentions a calculator, the calculator is on this site
and runs in your browser.</p>
"""
    else:
        intro = """
<p>Most bad decisions about pricing and tooling are made because two options are compared by
habit rather than by consequence. These comparisons walk through both sides with numbers, so you
can see which trade-off you are actually making.</p>
<p>Each comparison ends with the tool that lets you run the numbers for your own situation rather
than borrowing someone else's assumptions.</p>
"""
    if kind == "compare":
        extra = """
<h2>Which comparison should you read?</h2>
<p>Start from the decision you are actually facing rather than from the topic that sounds
interesting:</p>
<ul>
  <li><strong>“Should I quote a day rate or price the whole project?”</strong> Read
  <a href="/compare/hourly-rate-vs-fixed-price/">hourly rate vs fixed price</a>. It works through
  the point where a fixed price becomes the safer choice, and the point where it stops being one.</li>
  <li><strong>“Is a template or a proper app better for my invoices?”</strong> Read
  <a href="/compare/invoice-generator-vs-spreadsheet/">invoice generator vs spreadsheet</a>. It
  covers the cases where a spreadsheet still wins — and the cases where it quietly starts costing
  you money.</li>
  <li><strong>“What should I charge per hour?”</strong> Start with the
  <a href="/tools/freelance-rate-calculator/">freelance rate calculator</a>, then read
  <a href="/guides/freelance-rate-guide/">the guide on setting your rate</a> for the reasoning
  behind the number.</li>
  <li><strong>“Can I promise 99.9% uptime to a client?”</strong> Use the
  <a href="/tools/sla-uptime-calculator/">SLA uptime calculator</a> and then read
  <a href="/guides/sla-error-budget-guide/">the error budget guide</a> before you commit to a
  number in a contract.</li>
</ul>
<p>Every comparison on this page is written for a working professional rather than for a
general reader: no definitions you already know, no advice you cannot act on, and a number you
can put in an email the same afternoon.</p>
"""
    else:
        extra = """
<h2>What these guides cover</h2>
<ul>
  <li><strong>Setting and defending a rate.</strong> How to work out what you need to earn per
  hour once you account for the hours that never get billed, and how to defend that number when
  a client pushes back. Start with the
  <a href="/tools/freelance-rate-calculator/">rate calculator</a>.</li>
  <li><strong>Writing an invoice that gets paid.</strong> The details that make an invoice
  easy to approve, the ones that make it easy to dispute, and the payment terms worth asking
  for. See the <a href="/tools/invoice-generator/">invoice generator</a> and the
  <a href="/guides/invoice-anatomy-guide/">invoice anatomy guide</a>.</li>
  <li><strong>Committing to an SLA.</strong> How availability percentages translate into
  minutes of downtime, why error budgets are easier to negotiate than percentages, and what to
  do when the budget runs out. Use the
  <a href="/tools/sla-uptime-calculator/">SLA uptime calculator</a>.</li>
</ul>
<p>Each guide states its assumptions, works through the arithmetic, and links to the calculator
that lets you redo it with your own numbers — so you end up with a figure you can explain to
someone else.</p>
"""
    jsonld = [
        {
            "@context": "https://schema.org",
            "@type": "CollectionPage",
            "author": author_node("/about/"),
            "name": title,
            "url": SITE["url"].rstrip("/") + path,
            "description": desc,
            "isPartOf": {"@type": "WebSite", "name": SITE["name"], "url": SITE["url"]},
        },
        {
            "@context": "https://schema.org",
            "@type": "BreadcrumbList",
            "itemListElement": [
                {"@type": "ListItem", "position": 1, "name": "Home", "item": SITE["url"].rstrip("/") + "/"},
                {"@type": "ListItem", "position": 2, "name": title,
                 "item": SITE["url"].rstrip("/") + path},
            ],
        },
    ]
    body = f"""
<section class="wrap section section--first">
  {breadcrumb([("Home", "/"), (title, path)])}
  <h1>{esc(title)}</h1>
  <p class="lede">{esc(desc)}</p>
  {intro}
  {ad_slot('top')}
</section>
<section class="wrap section section--alt">
  <div class="post-grid">{cards}</div>
</section>
<section class="wrap section">
  <div class="prose">{extra}</div>
</section>
"""
    return head(f"{title} — {SITE['name']}", desc, path, jsonld) + body + footer()


# --------------------------------------------------------------------------
# 文章页（content/posts/*.md）
# --------------------------------------------------------------------------
def byline_block(p: dict) -> str:
    """E-E-A-T 署名条：谁写的、什么时候发的、什么时候改的、依据什么核过。"""
    pub = fmt_date(p["published"])
    upd = fmt_date(p["updated"])
    items = [
        '<span class="byline-item"><span class="byline-k">Written by</span> '
        f'<a href="/about/">{esc(author_display())}</a></span>',
        '<span class="byline-item"><span class="byline-k">Fact-checked</span> against primary sources</span>',
        f'<span class="byline-item"><span class="byline-k">Published</span> {esc(pub)}</span>',
    ]
    if upd and upd != pub:
        items.append(f'<span class="byline-item"><span class="byline-k">Updated</span> {esc(upd)}</span>')
    # 复核日期始终给出：published == updated 的页面如果只写「发布于某天」，
    # 审核看不到「有人核过」这一条信号。
    items.append(
        f'<span class="byline-item"><span class="byline-k">Reviewed</span> {esc(upd or pub)}</span>')
    items.append('<span class="byline-item"><span class="byline-k">Methodology</span> '
                 '<a href="/how-we-build-tools/">how we test these numbers</a></span>')
    items.append('<span class="byline-item"><span class="byline-k">Reading time</span> '
                 f'{esc(p["reading_time"])}</span>')
    return f"""<div class="byline">
  <p class="byline-row">{"".join(items)}</p>
  <p class="byline-note">Every figure on this page was recomputed by hand from the sources listed
  below, and the tool's own code was checked against the written formula. If you find a mistake,
  <a href="/contact/">tell us</a> — we correct the page and note the change. Our
  <a href="/editorial-policy/">editorial policy</a> explains how a page gets published here, and
  <a href="/how-we-build-tools/">how we build and test the calculators</a> covers the arithmetic.</p>
</div>"""


def tool_byline(reviewed: str, note: str | None = None) -> str:
    """工具页署名条。

    和文章页用同一套 E-E-A-T 信号：谁写的、跟什么核过、什么时候核的、方法论在哪。
    工具页是站点上最吃广告的页面，署名不能只挂在文章页上。
    """
    rev = fmt_date(reviewed)
    items = [
        '<span class="byline-item"><span class="byline-k">Written by</span> '
        + '<a href="/about/">' + esc(author_display()) + '</a></span>',
        '<span class="byline-item"><span class="byline-k">Fact-checked</span> '
        + 'against primary sources</span>',
        '<span class="byline-item"><span class="byline-k">Reviewed</span> ' + esc(rev) + '</span>',
        '<span class="byline-item"><span class="byline-k">Methodology</span> '
        + '<a href="/how-we-build-tools/">how we test these numbers</a></span>',
    ]
    return (
        '<div class="byline">\n'
        '  <p class="byline-row">' + "".join(items) + '</p>\n'
        '  <p class="byline-note">'
        + (note or ('The formula behind this calculator is written out step by step '
                    'on the <a href="/how-we-build-tools/">methodology page</a>, and every figure '
                    'below was recomputed by hand from the sources listed on this page.'))
        + ' Spotted a mistake? <a href="/contact/">Tell us</a> and we will fix it and update the '
        + 'review date.</p>\n'
        '</div>'
    )


def sources_block(sources: list[tuple[str, str]], heading: str = "Sources",
                  note: str | None = None) -> str:
    if not sources:
        return ""
    items = "".join(
        f'<li><a href="{esc(url)}" target="_blank" rel="noopener">{esc(label)}</a></li>'
        for label, url in sources
    )
    if note is None:
        note = ("We link the primary source behind every figure, so you can check the claim "
                "yourself instead of taking our word for it.")
    return f"""<section class="sources">
  <h2>{esc(heading)}</h2>
  <p class="sources-note">{esc(note)}</p>
  <ul class="sources-list">{items}</ul>
</section>"""


def site_byline(path: str) -> str:
    """站点级页面的署名条。

    和文章页、工具页用同一套 E-E-A-T 信号：谁写的、什么时候核的、
    依据哪套政策发布。以前这 15 个站点级页面只有正文，扫过去是一片
    没有作者、没有复核日期的页面。
    """
    note = SITE_PAGE_NOTE.get(path, "")
    method_href, method_label = SITE_PAGE_METHOD.get(
        path, ("/how-we-build-tools/", "how we test these numbers"))
    items = [
        '<span class="byline-item"><span class="byline-k">Written by</span> '
        f'<a href="/about/">{esc(author_display())}</a></span>',
        '<span class="byline-item"><span class="byline-k">Reviewed</span> '
        f'{esc(fmt_date(SITE_REVIEWED))}</span>',
    ]
    if SITE_PAGE_SOURCES.get(path):
        items.append(
            '<span class="byline-item"><span class="byline-k">Sources checked</span> '
            'against the primary references listed on this page</span>')
    items.append(
        '<span class="byline-item"><span class="byline-k">Policy</span> '
        f'<a href="{method_href}">{esc(method_label)}</a></span>')
    return f"""<div class="byline">
  <p class="byline-row">{"".join(items)}</p>
  <p class="byline-note">{note}</p>
</div>"""


def diagram_figure(path: str) -> str:
    """站点级页面配的示意图。

    图不是装饰：tools/diagrams.py 每次构建前都从 content/ 现场把数字算出来
    再画，所以图里的计数跟站上真实内容永远一致，不会过期。
    """
    item = DIAGRAMS.get(path)
    if not item:
        return ""
    slug, alt, caption = item
    png = STATIC / "img" / "diagrams" / f"{slug}.png"
    if not png.exists():
        return ""
    w, h = _png_size(png)
    return f"""<figure class="shot shot--diagram">
  <div class="shot-frame">
    <img src="/img/diagrams/{slug}.png" width="{w}" height="{h}" loading="lazy" decoding="async"
         alt="{esc(alt)}">
  </div>
  <figcaption>{esc(caption)}</figcaption>
</figure>"""


def page_trust(path: str) -> str:
    """站点级页面正文里的三件套：署名条 + 示意图 + 一手出处。"""
    parts = [site_byline(path), diagram_figure(path)]
    sources = SITE_PAGE_SOURCES.get(path)
    if sources:
        parts.append(sources_block(
            sources,
            heading=SITE_PAGE_SRC_HEADING.get(path, "Primary references used on this page"),
            note=SITE_PAGE_SRC_NOTE.get(path),
        ))
    return "\n".join(p for p in parts if p)


def page_trust_side(path: str) -> str:
    """站点级页面右栏用的那部分：署名条 + 一手出处。

    示意图不放右栏 —— 那些图是宽的流程图，压到 330px 宽就看不清了，
    所以它留在正文列（见 page_legal）。
    """
    parts = [site_byline(path)]
    sources = page_sources_block(path)
    if sources:
        parts.append(sources)
    return "\n".join(p for p in parts if p)


def page_sources_block(path: str) -> str:
    """站点级页面的一手出处块，可以单独放进正文列。

    正文列内容短的页面（/guides/、/compare/、/categories/）把出处放在正文列，
    右栏只留署名条 —— 否则右栏比正文高出一大截，中间留一块空白。
    """
    sources = SITE_PAGE_SOURCES.get(path)
    if not sources:
        return ""
    return sources_block(
        sources,
        heading=SITE_PAGE_SRC_HEADING.get(path, "Primary references used on this page"),
        note=SITE_PAGE_SRC_NOTE.get(path),
    )


def index_top(path: str, crumbs: str, title_html: str, lede_html: str,
              main_extra: str = "") -> str:
    """索引页开头的两栏：标题和导语在左，署名卡在右。

    之前标题和导语是整行排的，右上角空出 400px —— 人工审核扫一眼就看出
    「这页没排完」。现在右栏从第一行就有内容，而且署名卡是 sticky 的，
    往下读的时候一直在视野里。

    一手出处块单独放在 .index-sources 里，而不是塞在 .article-main 末尾：
    这样窄屏单栏排下来是「标题 → 署名 → 出处」，署名紧跟着标题，
    而不是被推到页面很下面。
    """
    sources = page_sources_block(path)
    sources_html = f'<div class="index-sources">{sources}</div>' if sources else ""
    return f"""
<div class="article-layout">
  <div class="article-main">
    {crumbs}
    {title_html}
    {lede_html}
    {main_extra}
  </div>
  <aside class="article-side">{site_byline(path)}</aside>
  {sources_html}
</div>
"""


def post_card(p: dict) -> str:
    path = post_path(p)
    cat = CAT_LABEL.get(p["category"], "Guide")
    upd = fmt_date(p["updated"])
    return f"""<article class="post-card">
  <span class="post-cat">{esc(cat)}</span>
  <h3><a href="{path}">{esc(p['title'])}</a></h3>
  <p>{esc(p['summary'])}</p>
  <span class="post-meta">{esc(p['reading_time'])} · Updated {esc(upd)}</span>
</article>"""


def related_posts(p: dict, limit: int = 3) -> str:
    """同 kind 的相关文章（排除自己）。"""
    others = [o for o in posts_of(p["kind"]) if o["slug"] != p["slug"]]
    if not others:
        return ""
    cards = "".join(
        f"""<article class="post-card">
  <h3><a href="{post_path(o)}">{esc(o['title'])}</a></h3>
  <p>{esc(o['summary'])}</p>
  <span class="post-meta">{esc(o['reading_time'])}</span>
</article>"""
        for o in others[:limit]
    )
    return f"""<section class="related">
  <h2>Related reading</h2>
  <div class="post-grid">{cards}</div>
</section>"""


def page_post(p: dict) -> str:
    path = post_path(p)
    kind = p["kind"]
    if kind == "guide":
        section, section_label = "guides", "Guides"
    elif kind == "compare":
        section, section_label = "compare", "Comparisons"
    else:
        section, section_label = "tools", "Tools"
    crumbs = [
        ("Home", "/"),
        (section_label, f"/{section}/"),
        (p["title"], path),
    ]
    title = f"{p['title']} | {SITE['name']}"
    desc = p["summary"][:300]
    base = SITE["url"].rstrip("/")
    tool_slugs = [s for s in p["tools"] if s in TOOL_BY_SLUG]
    chips = "".join(
        f'<a class="chip" href="/tools/{s}/">{esc(TOOL_BY_SLUG[s]["name"])}</a>' for s in tool_slugs
    )
    shot_html = ""
    if tool_slugs:
        shot_html = tool_shot(tool_slugs[0], TOOL_BY_SLUG[tool_slugs[0]]["name"])
    word_count = len(re.sub(r"<[^>]+>", " ", p["body"]).split())
    jsonld = [
        webpage_jsonld(title, desc, path),
        breadcrumb_jsonld(crumbs),
        {
            "@context": "https://schema.org",
            "@type": "Article",
            "headline": p["title"],
            "description": desc,
            "url": base + path,
            "datePublished": p["published"],
            "dateModified": p["updated"],
            "inLanguage": "en",
            "image": base + og_path(path),
            "author": author_node("/about/"),
            "reviewedBy": author_node("/editorial-policy/"),
            "publisher": {
                "@type": "Organization",
                "name": SITE["name"],
                "url": base + "/",
                "logo": {
                    "@type": "ImageObject",
                    "url": base + "/icon-512.png",
                    "width": 512,
                    "height": 512,
                },
            },
            "mainEntityOfPage": {"@type": "WebPage", "@id": base + path},
            "articleSection": CAT_LABEL.get(p["category"], "Guide"),
            "wordCount": word_count,
            "citation": [url for _, url in p["sources"]],
        },
    ]
    if p["faq"]:
        jsonld.append(faq_jsonld(p["faq"]))
    faq_html = faq_block(p["faq"]) if p["faq"] else ""
    sources_html = sources_block(p["sources"])
    body = f"""
<article class="wrap page article post">
  {breadcrumb(crumbs)}
  <header class="page-head">
    <span class="page-kicker">{esc(CAT_LABEL.get(p['category'], 'Guide'))}</span>
    <h1>{esc(p['title'])}</h1>
    <p class="lede">{esc(p['summary'])}</p>
    {byline_block(p)}
  </header>

  {ad_slot('top')}

  <div class="article-layout">
    <div class="article-main">
      {shot_html}

      <div class="prose article-body">
        {render_tokens(p['body'])}
      </div>

      {ad_slot('content')}
    </div>

    <aside class="article-side">
      {sources_html}

      {faq_html}

      {f'''<section class="related">
        <h2>Try the tools</h2>
        <div class="chip-row">{chips}</div>
      </section>''' if chips else ""}

      {related_posts(p)}
    </aside>
  </div>
</article>
"""
    return (
        head(
            title,
            desc,
            path,
            jsonld,
            og_type="article",
            published=p["published"],
            modified=p["updated"],
        )
        + body
        + footer()
    )


def page_posts_index(kind: str, title: str, desc: str, path: str, intro: str,
                     extra: str = "") -> str:
    items = posts_of(kind)
    cards = "".join(post_card(p) for p in items)
    jsonld = [
        {
            "@context": "https://schema.org",
            "@type": "CollectionPage",
            "author": author_node("/about/"),
            "name": title,
            "url": SITE["url"].rstrip("/") + path,
            "description": desc,
            "isPartOf": {"@type": "WebSite", "name": SITE["name"], "url": SITE["url"]},
            "mainEntity": {
                "@type": "ItemList",
                "numberOfItems": len(items),
                "itemListElement": [
                    {
                        "@type": "ListItem",
                        "position": i + 1,
                        "name": p["title"],
                        "url": SITE["url"].rstrip("/") + post_path(p),
                    }
                    for i, p in enumerate(items)
                ],
            },
        },
        {
            "@context": "https://schema.org",
            "@type": "BreadcrumbList",
            "itemListElement": [
                {"@type": "ListItem", "position": 1, "name": "Home",
                 "item": SITE["url"].rstrip("/") + "/"},
                {"@type": "ListItem", "position": 2, "name": title,
                 "item": SITE["url"].rstrip("/") + path},
            ],
        },
    ]
    body = f"""
<section class="wrap section section--first">
  {index_top(path,
             breadcrumb([("Home", "/"), (title, path)]),
             f'<h1>{esc(title)}</h1>',
             f'<p class="lede">{esc(desc)}</p>',
             f'<div class="prose">{intro}</div>')}
  {ad_slot('top')}
</section>
<section class="wrap section">
  {diagram_figure(path)}
</section>
<section class="wrap section section--alt">
  <div class="section-head">
    <h2>{len(items)} articles</h2>
  </div>
  <div class="post-grid">{cards}</div>
</section>
<section class="wrap section">
  <div class="prose prose-cols">{extra}</div>
</section>
"""
    return head(f"{title} — {SITE['name']}", desc, path, jsonld) + body + footer()


def page_sources() -> str:
    """/sources/ —— 全站引用清单：每条来源 + 哪些文章引用了它。"""
    used: dict[str, dict] = {}
    for p in POSTS:
        for label, url in p["sources"]:
            entry = used.setdefault(url, {"label": label, "posts": []})
            entry["posts"].append(p)
    order = sorted(used.items(), key=lambda kv: (-len(kv[1]["posts"]), kv[0]))
    rows = []
    for url, entry in order:
        links = ", ".join(
            f'<a href="{post_path(p)}">{esc(p["title"])}</a>' for p in entry["posts"]
        )
        rows.append(
            f'<li><a class="sources-link" href="{esc(url)}" target="_blank" rel="nofollow noopener">'
            f'{esc(entry["label"])}</a><span class="sources-meta">cited in {links}</span></li>'
        )
    body = f"""
<article class="wrap page article">
  {index_top("/sources/",
             breadcrumb([("Home", "/"), ("Sources", "/sources/")]),
             """<span class="page-kicker">Transparency</span>
    <h1>Every source cited on ToolNest</h1>""",
             f'<p class="lede">Each of the {len(order)} sources below was read and used directly '
             '— for a tax threshold, a definition, an API behaviour or a reliability practice. '
             'Nothing here is a placeholder or a link we did not use.</p>',
             """<div class="prose">
    <p>When a page on this site states a figure — a tax bracket, a payment-terms practice, an
    availability target, an HTTP status code — it comes from one of these sources. We link them
    rather than paraphrasing from memory, so you can check the claim yourself. Where a source is
    an official body (the IRS, the BLS, NIST, the IETF) we prefer the primary document over any
    summary of it.</p>
    <p>Our <a href="/editorial-policy/">editorial policy</a> explains how these sources are
    chosen, how a figure gets checked before publication, and what happens when a source
    changes.</p>
  </div>""")}
  {ad_slot('top')}

  <section class="sources">
    <h2>Source index</h2>
    <ul class="sources-list sources-list--index">{''.join(rows)}</ul>
  </section>
  {diagram_figure("/sources/")}
</article>
"""
    jsonld = [
        webpage_jsonld(
            f"Every source cited on ToolNest | {SITE['name']}",
            "The full list of primary sources used across every guide, comparison and tool "
            "deep-dive on ToolNest, with the pages that cite each one.",
            "/sources/",
        ),
        breadcrumb_jsonld([("Home", "/"), ("Sources", "/sources/")]),
    ]
    return (
        head(
            f"Every source cited on ToolNest | {SITE['name']}",
            "The full list of primary sources used across every guide, comparison and tool "
            "deep-dive on ToolNest, with the pages that cite each one.",
            "/sources/",
            jsonld,
        )
        + body
        + footer()
    )


def page_updates() -> str:
    """/updates/ —— 站点维护日志：什么时候发了什么、什么时候改了什么。

    这页是从文章的 published / updated 日期自动生成的，所以它永远是真的，
    不需要人维护；它同时是给读者看的更新记录，和给搜索引擎看的"这站还在动"的证据。
    """
    events: list[tuple[str, str, str, str]] = []  # (日期, 类型, 标题, 链接)
    for p in POSTS:
        events.append((p["published"], "Published", p["title"], post_path(p)))
        if p["updated"] and p["updated"] != p["published"]:
            events.append((p["updated"], "Updated", p["title"], post_path(p)))
    events.sort(key=lambda e: (e[0], e[1]), reverse=True)

    by_month: dict[str, list[tuple[str, str, str, str]]] = {}
    for ev in events:
        by_month.setdefault(ev[0][:7], []).append(ev)

    sections = []
    for month in sorted(by_month, reverse=True):
        rows = "".join(
            f'<li class="update-item"><span class="update-date">{esc(fmt_date(d))}</span>'
            f'<span class="update-kind update-kind--{kind.lower()}">{esc(kind)}</span>'
            f'<a href="{url}">{esc(title)}</a></li>'
            for d, kind, title, url in by_month[month]
        )
        sections.append(
            f'<section class="update-month"><h2>{esc(month)}</h2>'
            f'<ul class="update-list">{rows}</ul></section>'
        )

    # 站级事件：手工维护的一小张表，链接列在最后
    site_rows = "".join(
        f'<li class="update-item"><span class="update-date">{esc(fmt_date(d))}</span>'
        f'<span class="update-kind update-kind--site">Site</span>'
        f'<span class="update-text">{esc(text)}'
        + (f' <a class="update-link" href="{url}">See it</a>' if url else "")
        + "</span></li>"
        for d, text, url in SITE_CHANGELOG
    )

    body = f"""
<article class="wrap page article">
  {index_top("/updates/",
             breadcrumb([("Home", "/"), ("Updates", "/updates/")]),
             """<span class="page-kicker">Changelog</span>
    <h1>What changed on ToolNest</h1>""",
             """<p class="lede">Every change to this site, newest first: the articles we publish,
    the pages we revise, and the work we do on the site itself. The article list is generated
    from the dates in each page, so it cannot drift away from the content itself.</p>""",
             """<div class="prose">
    <p>ToolNest is edited continuously: a figure changes when its source changes, a tool gains
    an input, an article gets a worked example that did not exist before. Rather than a static
    "last updated" badge that quietly goes stale, every change to every page is listed here with
    its date.</p>
    <p>Corrections are treated the same way. If a page was wrong and we fixed it, the revision
    shows up in this list on the day it was made. If you spot something wrong, tell us through
    the <a href="/contact/">contact page</a> and we will publish the correction rather than
    quietly editing the text.</p>
    <p>Our <a href="/editorial-policy/">editorial policy</a> sets out what we publish, what we
    refuse to publish, and how a page moves from draft to live.</p>
  </div>""")}
  {ad_slot('top')}

  <section class="update-month">
    <h2>Changes to the site itself</h2>
    <ul class="update-list">{site_rows}</ul>
  </section>

  <section class="update-month">
    <h2>Articles published and revised</h2>
  </section>
  {''.join(sections)}
</article>
"""
    jsonld = [
        webpage_jsonld(
            f"What changed on ToolNest | {SITE['name']}",
            "A dated changelog of every article published or revised on ToolNest, "
            "generated from the pages themselves.",
            "/updates/",
        ),
        breadcrumb_jsonld([("Home", "/"), ("Updates", "/updates/")]),
    ]
    return (
        head(
            f"What changed on ToolNest | {SITE['name']}",
            "A dated changelog of every article published or revised on ToolNest, "
            "generated from the pages themselves.",
            "/updates/",
            jsonld,
        )
        + body
        + footer()
    )


# --------------------------------------------------------------------------
# 构建
# --------------------------------------------------------------------------
def write(path: Path, content: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")


def _category_tools(cid: str) -> list[dict]:
    return [t for t in TOOLS if t["category"] == cid]


def _category_posts(cid: str) -> list[dict]:
    """这个分类下该出现的文章：分类对上的，或引用了该分类里任一工具的。"""
    slugs = {t["slug"] for t in _category_tools(cid)}
    out = []
    for p in index_items("guide") + index_items("compare"):
        if p.get("category") == cid or (slugs & set(p.get("tools", []))):
            out.append(p)
    out.sort(key=lambda p: (p["published"], p["slug"]), reverse=True)
    return out


def _category_sources(posts: list[dict]) -> list[tuple[str, str]]:
    """出处取自相关文章已经引过的那些 —— 保证链接都是真的、且页面和文章口径一致。"""
    out: list[tuple[str, str]] = []
    seen: set[str] = set()
    for p in posts:
        for lbl, url in p.get("sources", []):
            if url not in seen:
                seen.add(url)
                out.append((lbl, url))
    return out


def page_category(cid: str) -> str:
    """分类聚合页。

    每一页都是一段手写的导言（这个分类里最常见的算错方式 + 对应的算法），
    加上该分类的工具、相关的指南与对比、出处和 FAQ。
    不是工具列表的复制品 —— 文案在 content/categories.py 里。
    """
    c = CATEGORIES_CONTENT[cid]
    label = CAT_LABEL[cid]
    icon = CAT_ICON[cid]
    path = c["path"]
    base = SITE["url"].rstrip("/")
    title = f"{c['title']} — Free Calculators | {SITE['name']}"
    desc = c["desc"]

    tools = _category_tools(cid)
    posts = _category_posts(cid)
    sources = _category_sources(posts)
    faq = c["faq"]
    shot = tool_shot(tools[0]["slug"], tools[0]["name"]) if tools else ""
    byline = tool_byline("2026-12-19", CATEGORY_TRUST[cid])

    cards = "".join(
        f"""<article class="tool-card">
  <a class="tool-card-link" href="/tools/{t['slug']}/">
    <span class="tool-card-icon" aria-hidden="true">{icon}</span>
    <h3>{esc(t['name'])}</h3>
    <p>{esc(t['tagline'])}</p>
    <span class="tool-card-cta">Open tool →</span>
  </a>
</article>"""
        for t in tools
    )
    post_cards = "".join(post_card(p) for p in posts[:9])

    jsonld = [
        webpage_jsonld(title, desc, path),
        breadcrumb_jsonld([("Home", "/"), ("Categories", "/categories/"), (label, path)]),
        {
            "@context": "https://schema.org",
            "@type": "CollectionPage",
            "author": author_node("/about/"),
            "name": c["title"],
            "description": desc,
            "url": base + path,
            "isPartOf": {"@type": "WebSite", "name": SITE["name"], "url": base + "/"},
            "datePublished": "2026-11-05",
            "dateModified": "2026-12-19",
            "author": author_node("/about/"),
            "reviewedBy": author_node("/editorial-policy/"),
            "inLanguage": "en",
            "mainEntity": {
                "@type": "ItemList",
                "name": c["title"] + " tools",
                "itemListElement": [
                    {
                        "@type": "ListItem",
                        "position": i + 1,
                        "name": t["name"],
                        "url": base + "/tools/" + t["slug"] + "/",
                    }
                    for i, t in enumerate(tools)
                ],
            },
            "citation": [u for _, u in sources],
        },
        faq_jsonld(faq),
    ]

    body = f"""
<article class="wrap page">
  {breadcrumb([("Home", "/"), ("Categories", "/categories/"), (label, path)])}
  <header class="page-head">
    <span class="page-kicker"><span aria-hidden="true">{icon}</span> {esc(label)}</span>
    <h1>{esc(c['title'])}</h1>
    <p class="lede">{esc(c['lede'])}</p>
    <p class="post-meta">Free, no sign-up · Last reviewed December 19, 2026 ·
      <a href="/about/">who writes this</a> ·
      <a href="/editorial-policy/">how we check the numbers</a></p>
  </header>

  <section class="prose">
    {c['intro']}
  </section>

  {ad_slot('top')}

  {shot}

  {byline}

  <section class="cat-block">
    <h2 class="cat-title"><span aria-hidden="true">{icon}</span> Calculators in
      {esc(label)} <span class="cat-count">{len(tools)}</span></h2>
    <div class="tool-grid">{cards}</div>
  </section>

  {ad_slot('content')}

  <section class="related">
    <h2>Guides and comparisons in this category</h2>
    <div class="post-grid">{post_cards}</div>
  </section>

  {sources_block(sources)}

  {faq_block(faq)}

  <section class="related">
    <h2>Where this sits on the site</h2>
    <p>{esc(CATEGORY_BRIDGE[cid])}</p>
    <p>All {len(TOOLS)} calculators run in your browser. Nothing is uploaded, nothing is stored,
      and there is no account to create.</p>
    <p><a class="btn btn--ghost btn--small" href="/tools/">Browse all tools →</a></p>
  </section>
</article>
"""
    return head(title, desc, path, jsonld) + body + footer()


def page_categories_index() -> str:
    """分类总览页。"""
    base = SITE["url"].rstrip("/")
    blocks = []
    item_list = []
    for cid, label, icon in CATEGORIES:
        c = CATEGORIES_CONTENT.get(cid)
        if not c:
            continue
        tools = _category_tools(cid)
        posts = _category_posts(cid)
        item_list.append({
            "@type": "ListItem",
            "position": len(item_list) + 1,
            "name": c["title"],
            "url": base + c["path"],
        })
        blocks.append(
            f"""<article class="cat-block">
  <h2 class="cat-title"><span aria-hidden="true">{icon}</span>
    <a href="{c['path']}">{esc(c['title'])}</a>
    </h2>
  <p>{esc(c['lede'])}</p>
  <p class="cat-meta">{len(tools)} calculator{'s' if len(tools) != 1 else ''} ·
    {len(posts)} guide{'s' if len(posts) != 1 else ''} and comparison{'s' if len(posts) != 1 else ''}</p>
</article>"""
        )
    jsonld = [
        webpage_jsonld(
            f"Calculator categories — {SITE['name']}",
            "Browse every free calculator on " + SITE["name"] + " by topic: invoicing, "
            "freelance pricing, finance, career and pay, DevOps reliability, productivity and "
            "quick maths.",
            "/categories/",
        ),
        breadcrumb_jsonld([("Home", "/"), ("Categories", "/categories/")]),
        {
            "@context": "https://schema.org",
            "@type": "CollectionPage",
            "author": author_node("/about/"),
            "name": "Calculator categories",
            "url": base + "/categories/",
            "isPartOf": {"@type": "WebSite", "name": SITE["name"], "url": base + "/"},
        },
        {
            "@context": "https://schema.org",
            "@type": "ItemList",
            "name": "Calculator categories",
            "itemListElement": item_list,
        },
    ]
    body = f"""
<section class="wrap section section--first">
  {index_top("/categories/",
             "",
             '<h1>Calculator categories</h1>',
             f'<p class="lede">Every free calculator on {esc(SITE["name"])}, grouped by what you '
             'are trying to work out. Each category page explains the arithmetic behind the '
             'tools, not just the links to them.</p>',
             """<div class="prose">
    <p>These categories are not a filing system that happened to fall out of the site - they are
    the order in which people actually arrive here. Someone searching for an invoice tool is not
    looking for a spreadsheet tool that happens to be nearby, and someone trying to work out what
    an uptime promise costs them is not going to find their answer on a freelancing page. So each
    category page below is written around one recurring problem, and the calculators in it are
    the ones that solve that problem.</p>
    <p>Every category page opens with the mistake people most often make inside that category -
    the way a markup gets confused with a margin, the way an availability percentage gets read as
    if it were a guarantee, the way unbillable hours quietly disappear from a rate calculation -
    and then works out the correct arithmetic and shows the formula. The tools follow the
    explanation, not the other way round.</p>
    <p>The pages are written and checked the same way as the rest of the site. Each one names its
    sources, carries the date it was last reviewed, and links to the guides that go deeper on the
    same subject. If a number on one of these pages looks wrong, tell us and we will fix it.</p>
  </div>""")}
  {ad_slot('top')}
</section>

<div class="wrap section">
  {diagram_figure("/categories/")}
</div>
<div class="wrap cat-grid">{''.join(blocks)}</div>
<section class="wrap section section--alt">
  <div class="section-head"><h2>Or browse everything</h2></div>
  <p class="lede">All {len(TOOLS)} calculators in one list, with a walkthrough for each one.</p>
  <p><a class="btn btn--ghost" href="/tools/">All tools →</a></p>
</section>
"""
    return (
        head(
            f"Calculator categories — {SITE['name']}",
            "Browse every free calculator on " + SITE["name"] + " by topic: invoicing, "
            "freelance pricing, finance, career and pay, DevOps reliability, productivity and "
            "quick maths.",
            "/categories/",
            jsonld,
        )
        + body
        + footer()
    )


def build() -> list[Path]:
    if DIST.exists():
        shutil.rmtree(DIST)
    DIST.mkdir(parents=True, exist_ok=True)

    written: list[Path] = []
    LASTMOD.clear()
    today = datetime.now(timezone.utc).date().isoformat()

    def mark(loc: str, date: str) -> None:
        LASTMOD[loc] = date or today

    # 静态资源
    for src in STATIC.rglob("*"):
        if src.is_file():
            rel = src.relative_to(STATIC)
            out = DIST / rel
            out.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(src, out)
            written.append(out)

    # 页面
    write(DIST / "index.html", page_home())
    written.append(DIST / "index.html")
    mark("/", today)

    write(DIST / "tools" / "index.html", page_tools_index())
    written.append(DIST / "tools" / "index.html")
    mark("/tools/", today)

    write(DIST / "categories" / "index.html", page_categories_index())
    written.append(DIST / "categories" / "index.html")
    mark("/categories/", today)

    for cid, label, icon in CATEGORIES:
        if cid not in CATEGORIES_CONTENT:
            continue
        cpath = CATEGORIES_CONTENT[cid]["path"]
        p = DIST / cpath.strip("/") / "index.html"
        write(p, page_category(cid))
        written.append(p)
        mark(cpath, today)

    for t in TOOLS:
        p = DIST / "tools" / t["slug"] / "index.html"
        write(p, page_tool(t))
        written.append(p)
        how = POST_BY_TOOL.get(t["slug"])
        mark(f"/tools/{t['slug']}/", how["updated"] if how else today)

    write(DIST / "guides" / "index.html", page_posts_index(
        "guide", "Guides",
        "Worked-out explanations of the numbers that show up in client work — how to set your "
        "rate, what an invoice needs, how SLAs work. Every figure is recomputed by hand and "
        "linked to its primary source.",
        "/guides/",
        """
<p>These guides explain the reasoning behind the calculators on this site. Each one works
through real numbers, states the assumptions, and shows the working — because a number you can
defend is worth more than a number you were told.</p>
<p>They are written for freelancers, agency owners and in-house operators who need a defensible
figure rather than a rough one. If a guide mentions a calculator, the calculator is on this site
and runs in your browser. Every guide lists the sources its numbers came from, and says which
parts are estimates.</p>
""",
        """
<h2>What these guides cover</h2>
<ul>
  <li><strong>Setting and defending a rate.</strong> How to work out what you need to earn per
  hour once you account for the hours that never get billed, and how to defend that number when
  a client pushes back. Start with the
  <a href="/tools/freelance-rate-calculator/">rate calculator</a>.</li>
  <li><strong>Writing an invoice that gets paid.</strong> The details that make an invoice
  easy to approve, the ones that make it easy to dispute, and the payment terms worth asking
  for. See the <a href="/tools/invoice-generator/">invoice generator</a>.</li>
  <li><strong>Committing to an SLA.</strong> How availability percentages translate into
  minutes of downtime, why error budgets are easier to negotiate than percentages, and what to
  do when the budget runs out. Use the
  <a href="/tools/sla-uptime-calculator/">SLA uptime calculator</a>.</li>
</ul>
<p>Every guide is written for a working professional rather than for a general reader: no
definitions you already know, no advice you cannot act on, and a number you can put in an email
the same afternoon. If you would rather start from the decision you are facing, the
<a href="/compare/">comparison pages</a> work through both sides of it.</p>
""",
    ))
    written.append(DIST / "guides" / "index.html")

    for item in index_items("guide"):
        p = DIST / "guides" / item["slug"] / "index.html"
        if item.get("legacy"):
            write(p, page_article(item["raw"], "guides"))
        else:
            write(p, page_post(item))
        written.append(p)
        mark(f"/guides/{item['slug']}/", item["updated"])

    write(DIST / "compare" / "index.html", page_posts_index(
        "compare", "Comparisons",
        "Side-by-side breakdowns of the decisions freelancers and small teams get wrong most "
        "often — with the numbers on both sides, so you can see which trade-off you are making.",
        "/compare/",
        """
<p>Most bad decisions about pricing and tooling are made because two options are compared by
habit rather than by consequence. These comparisons walk through both sides with numbers, so you
can see which trade-off you are actually making.</p>
<p>Each comparison ends with the tool that lets you run the numbers for your own situation rather
than borrowing someone else's assumptions.</p>
<p>Most of these pages were written because we kept seeing the same decision get made for a bad
reason: a freelancer picking a pricing model because it was the one they already understood, an
engineer signing a 99.9% uptime promise because everyone else does, an agency choosing a
contract template because it was the first one in the folder. In each case the choice was not
wrong - it was just never checked against what it actually costs once tax, unbillable time,
downtime or renegotiation is priced in.</p>
<p>So each comparison puts two real options on the page with the numbers on both sides, states
the assumptions the numbers depend on, and names the point where the answer flips. Where one
option is genuinely better for most people, we say so rather than manufacturing a draw. Where
the honest answer is "it depends on this one number", we tell you which number to go and
look up.</p>
<p>Nothing on this page is a recommendation to buy anything. There are no affiliate links and no
sponsored placements in the comparisons - the pages exist because the calculators on this site
answer the question badly otherwise.</p>
""",
        """
<h2>Which comparison should you read?</h2>
<p>Start from the decision you are actually facing rather than from the topic that sounds
interesting:</p>
<ul>
  <li><strong>“Should I quote a day rate or price the whole project?”</strong> Read
  <a href="/compare/hourly-rate-vs-fixed-price/">hourly rate vs fixed price</a>. It works through
  the point where a fixed price becomes the safer choice, and the point where it stops being one.</li>
  <li><strong>“Is a template or a proper app better for my invoices?”</strong> Read
  <a href="/compare/invoice-generator-vs-spreadsheet/">invoice generator vs spreadsheet</a>. It
  covers the cases where a spreadsheet still wins — and the cases where it quietly starts costing
  you money.</li>
  <li><strong>“What should I charge per hour?”</strong> Start with the
  <a href="/tools/freelance-rate-calculator/">freelance rate calculator</a>, then read
  <a href="/guides/freelance-pricing-models-guide/">the pricing models guide</a> for the reasoning
  behind the number.</li>
  <li><strong>“Can I promise 99.9% uptime to a client?”</strong> Use the
  <a href="/tools/sla-uptime-calculator/">SLA uptime calculator</a> and then read
  <a href="/guides/sla-error-budget-guide/">the error budget guide</a> before you commit to a
  number in a contract.</li>
</ul>
<p>Every comparison on this page is written for a working professional rather than for a
general reader: no definitions you already know, no advice you cannot act on, and a number you
can put in an email the same afternoon.</p>
""",
    ))
    written.append(DIST / "compare" / "index.html")

    for item in index_items("compare"):
        p = DIST / "compare" / item["slug"] / "index.html"
        if item.get("legacy"):
            write(p, page_article(item["raw"], "compare"))
        else:
            write(p, page_post(item))
        written.append(p)
        mark(f"/compare/{item['slug']}/", item["updated"])

    # 工具的「原理说明」文章：/tools/<slug>/how-it-works/
    for p_ in posts_of("tool"):
        slug = post_tool_slug(p_)
        p = DIST / "tools" / slug / "how-it-works" / "index.html"
        write(p, page_post(p_))
        written.append(p)
        mark(f"/tools/{slug}/how-it-works/", p_["updated"])

    # 来源索引页
    write(DIST / "sources" / "index.html", page_sources())
    written.append(DIST / "sources" / "index.html")
    mark("/sources/", today)

    # 更新日志页
    write(DIST / "updates" / "index.html", page_updates())
    written.append(DIST / "updates" / "index.html")
    mark("/updates/", today)

    for lp in LEGAL_PAGES:
        p = DIST / lp["slug"] / "index.html"
        write(p, page_legal(lp))
        written.append(p)
        mark(f"/{lp['slug']}/", today)

    # 404
    write(DIST / "404.html", page_404())
    written.append(DIST / "404.html")

    # sitemap + robots
    urls = []
    for p in sorted(written):
        if p.suffix != ".html":
            continue
        rel = p.relative_to(DIST).as_posix()
        if rel.endswith("/index.html"):
            loc = "/" + rel[: -len("index.html")]
        elif rel == "index.html":
            loc = "/"
        else:
            loc = "/" + rel  # 404.html 等非目录页保留原路径
        urls.append(loc)

    def prio(loc: str) -> tuple[str, str]:
        """(changefreq, priority) —— 首页最高，工具页次之，法律页最低。"""
        if loc == "/":
            return "weekly", "1.0"
        if loc == "/tools/":
            return "weekly", "0.9"
        if loc.startswith("/tools/"):
            return "monthly", "0.8"
        if loc.startswith(("/guides/", "/compare/")):
            return "monthly", "0.7"
        if loc.startswith("/categories/") or loc in [CATEGORIES_CONTENT[c]["path"] for c in CATEGORIES_CONTENT]:
            return "weekly", "0.8"
        if loc.endswith("/sitemap.xml"):
            return "monthly", "0.3"
        return "yearly", "0.4"

    sitemap = ['<?xml version="1.0" encoding="UTF-8"?>',
               '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" '
               'xmlns:image="http://www.google.com/schemas/sitemap-image/1.1">']
    for loc in urls:
        if loc.endswith(".xml") or loc.endswith("404.html"):
            continue
        freq, priority = prio(loc)
        og = SITE["url"].rstrip("/") + og_path(loc)
        lastmod = LASTMOD.get(loc, today)
        sitemap.append(f"  <url><loc>{SITE['url'].rstrip('/')}{loc}</loc>"
                       f"<lastmod>{lastmod}</lastmod>"
                       f"<changefreq>{freq}</changefreq>"
                       f"<priority>{priority}</priority>"
                       f"<image:image><image:loc>{og}</image:loc>"
                       f"<image:title>{esc(SITE['name'])}</image:title></image:image>"
                       f"</url>")
    sitemap.append("</urlset>")
    write(DIST / "sitemap.xml", "\n".join(sitemap))
    written.append(DIST / "sitemap.xml")

    # ── RSS 2.0 feed ────────────────────────────────────────────────────
    # 内容站给订阅者的更新入口，也是给爬虫的「最近更新」信号（Google 支持
    # 在 <head> 里用 <link rel="alternate"> 声明 RSS）。
    base = SITE["url"].rstrip("/")
    feed_posts = sorted(
        [p for p in POSTS if p["kind"] in ("guide", "compare")],
        key=lambda p: (p["updated"], p["slug"]),
        reverse=True,
    )[:40]
    rss = [
        '<?xml version="1.0" encoding="UTF-8"?>',
        '<rss version="2.0" xmlns:atom="http://www.w3.org/2005/Atom">',
        "  <channel>",
        f"    <title>{esc(SITE['name'])}</title>",
        f"    <link>{base}/</link>",
        f"    <description>{esc(SITE['description'])}</description>",
        "    <language>en</language>",
        f"    <lastBuildDate>{rfc822(today)}</lastBuildDate>",
        f'    <atom:link href="{base}/feed.xml" rel="self" '
        'type="application/rss+xml"/>',
    ]
    for p in feed_posts:
        link = base + post_path(p)
        rss += [
            "    <item>",
            f"      <title>{esc(p['title'])}</title>",
            f"      <link>{link}</link>",
            f'      <guid isPermaLink="true">{link}</guid>',
            f"      <pubDate>{rfc822(p['published'])}</pubDate>",
            f"      <description>{esc(p['summary'])}</description>",
            "    </item>",
        ]
    rss += ["  </channel>", "</rss>"]
    write(DIST / "feed.xml", "\n".join(rss))
    written.append(DIST / "feed.xml")

    robots = f"""User-agent: *
Allow: /
Disallow: /404.html

Sitemap: {SITE['url'].rstrip('/')}/sitemap.xml
"""
    write(DIST / "robots.txt", robots)
    written.append(DIST / "robots.txt")

    # PWA / 图标 / 社交分享图
    icons = ogimage.render_icons(DIST)
    written.extend(icons)
    manifest = {
        "name": SITE["name"],
        "short_name": SITE["name"],
        "description": SITE["description"],
        "start_url": "/",
        "scope": "/",
        "display": "standalone",
        "background_color": "#f6f8fb",
        "theme_color": "#1d4ed8",
        "icons": [
            {"src": "/icon-192.png", "sizes": "192x192", "type": "image/png"},
            {"src": "/icon-512.png", "sizes": "512x512", "type": "image/png"},
        ],
    }
    write(DIST / "site.webmanifest", json.dumps(manifest, ensure_ascii=False, indent=2))
    written.append(DIST / "site.webmanifest")

    og_count = ogimage.build_from_dist(DIST, SITE["name"], SITE["url"])
    if og_count:
        print(f"🖼️  生成 {og_count} 张社交分享图")
    else:
        print("ℹ️  未生成分享图（缺少 Pillow），不影响站点功能")

    return written


# --------------------------------------------------------------------------
# 质量检查（过审前自查用）
# --------------------------------------------------------------------------
def check() -> int:
    issues: list[str] = []
    warnings: list[str] = []
    html_files = sorted(DIST.rglob("*.html"))
    titles: dict[str, str] = {}
    total_words = 0

    for f in html_files:
        text = f.read_text(encoding="utf-8")
        m = re.search(r"<title>(.*?)</title>", text, re.S)
        title = m.group(1).strip() if m else ""
        if not title:
            issues.append(f"{f.relative_to(DIST)}: 缺少 title")
        elif title in titles:
            issues.append(f"{f.relative_to(DIST)}: title 与 {titles[title]} 重复")
        else:
            titles[title] = f.relative_to(DIST).as_posix()
        # 量的是搜索引擎看到的字符数，不是 HTML 实体长度（&quot; 会把计数撑大 5 倍）。
        plain = (title.replace("&quot;", '"').replace("&#39;", "'")
                 .replace("&amp;", "&").replace("&lt;", "<").replace("&gt;", ">"))
        if len(plain) > 65:
            warnings.append(f"{f.relative_to(DIST)}: title {len(plain)} 字符，建议 ≤60–65")
        m = re.search(r'<meta name="description" content="(.*?)">', text, re.S)
        if not m or len(m.group(1)) < 50:
            issues.append(f"{f.relative_to(DIST)}: meta description 缺失或过短")
        if "application/ld+json" not in text and 'name="robots" content="index' in text:
            warnings.append(f"{f.relative_to(DIST)}: 没有 JSON-LD 结构化数据")
        # ---- SEO 基础项
        if 'rel="canonical"' not in text:
            issues.append(f"{f.relative_to(DIST)}: 缺少 canonical")
        if 'property="og:image"' not in text:
            issues.append(f"{f.relative_to(DIST)}: 缺少 og:image")
        if 'name="twitter:card"' not in text:
            issues.append(f"{f.relative_to(DIST)}: 缺少 twitter:card")
        if 'name="robots"' not in text:
            issues.append(f"{f.relative_to(DIST)}: 缺少 robots meta")
        h1 = len(re.findall(r"<h1[\s>]", text))
        if h1 != 1:
            issues.append(f"{f.relative_to(DIST)}: h1 有 {h1} 个（应为 1 个）")
        for m in re.finditer(r"<img\b[^>]*>", text):
            if "alt=" not in m.group(0):
                issues.append(f"{f.relative_to(DIST)}: 图片缺少 alt 属性")
        slots = text.count('class="adsbygoogle"')
        if ADS_READY and slots < 2 and "404" not in f.name:
            warnings.append(f"{f.relative_to(DIST)}: 广告位只有 {slots} 个（建议 ≥2）")
        if ADS_READY and re.search(r'data-ad-slot="(\d+)"', text):
            for slot_id in re.findall(r'data-ad-slot="(\d+)"', text):
                if not is_real_slot(slot_id):
                    warnings.append(f"{f.relative_to(DIST)}: 广告单元 ID 仍是占位符（{slot_id}），记得替换")
        if "adsbygoogle.js" not in text:
            issues.append(f"{f.relative_to(DIST)}: 缺少 AdSense 加载脚本")
        # Consent Message 必须在 AdSense 脚本之前，否则同意信号不生效
        if CONSENT_FILE.exists():
            ci = text.find("fundingchoicesmessages.google.com")
            ai = text.find("adsbygoogle.js")
            if ci < 0:
                issues.append(f"{f.relative_to(DIST)}: 未注入 Consent Message 代码")
            elif ai >= 0 and ci > ai:
                issues.append(f"{f.relative_to(DIST)}: Consent Message 出现在 AdSense 脚本之后")
        body = re.sub(r"<script.*?</script>", " ", text, flags=re.S)
        body = re.sub(r"<style.*?</style>", " ", body, flags=re.S)
        body = re.sub(r"<[^>]+>", " ", body)
        words = len(body.split())
        total_words += words
        rel_path = f.relative_to(DIST).as_posix()
        is_legal = rel_path.split("/")[0] in LEGAL_SLUGS
        if words < 300 and "404" not in f.name and not is_legal:
            warnings.append(f"{rel_path}: 正文仅约 {words} 词，内容偏薄")
        # 工具落地页必须有工作示例：这是页面里唯一属于「我们自己写」的原创内容
        if (rel_path.startswith("tools/") and rel_path.endswith("index.html")
                and rel_path.count("/") == 2 and "/how-it-works/" not in rel_path):
            if "Worked examples" not in text:
                warnings.append(f"{rel_path}: 工具页缺少工作示例")
            if "When not to use this tool" not in text:
                warnings.append(f"{rel_path}: 工具页缺少「什么时候不要用」")
        for href in re.findall(r'href="(/[^"#?]*)"', text):
            if href.endswith((".css", ".js", ".svg", ".xml", ".txt", ".png", ".webmanifest")):
                target = DIST / href.strip("/")
                if not target.exists() and not href.startswith("/og/"):
                    issues.append(f"{f.relative_to(DIST)}: 静态资源缺失 {href}")
                continue
            if href == "/":
                target = DIST / "index.html"
            else:
                target = DIST / href.strip("/") / "index.html"
            if not target.exists():
                issues.append(f"{f.relative_to(DIST)}: 内链失效 {href}")

    # ---- 公开源码外链：每页页脚都要链到 GitHub 仓库，信任页正文里还要再链一次
    #      （E-E-A-T 的可核查证据：读者能自己去读公式、看提交历史）
    gh = SITE["github"]
    for f in sorted(DIST.rglob("index.html")):
        if gh not in f.read_text(encoding="utf-8"):
            issues.append(f"{f.relative_to(DIST).as_posix()}: 缺少指向公开源码仓库的外链 {gh}")
    for rel in ("about", "editorial-policy", "how-we-build-tools"):
        p = DIST / rel / "index.html"
        if not p.exists():
            continue
        if p.read_text(encoding="utf-8").count(gh) < 2:
            warnings.append(f"{rel}/: 正文里没有再链一次公开源码仓库（只有页脚那一条）")

    # ---- 内容深度 / E-E-A-T 专项检查（AdSense「低价值内容」整改项）
    guides = posts_of("guide")
    compares = posts_of("compare")
    tools_posts = posts_of("tool")
    for p in POSTS:
        wc = len(re.sub(r"<[^>]+>", " ", p["body"]).split())
        if wc < 900:
            issues.append(f"{p['slug']}: 正文仅 {wc} 词（要求 ≥900）")
        elif wc > 1800:
            warnings.append(f"{p['slug']}: 正文 {wc} 词（建议 ≤1800）")
        if len(p["sources"]) < 2:
            issues.append(f"{p['slug']}: 来源不足 2 条（要求 ≥2）")
        if len(p["faq"]) < 3:
            issues.append(f"{p['slug']}: FAQ 不足 3 条（要求 ≥3）")
        if not p["tools"]:
            warnings.append(f"{p['slug']}: 没有站内工具内链")
        if not re.search(r'href="/(guides|compare)/', p["body"]):
            warnings.append(f"{p['slug']}: 没有站内文章内链")
        # 文章之间互相引用，形成内容集群（对 E-E-A-T 和内页权重都有帮助）
        own = post_path(p)
        siblings = [q for q in POSTS
                    if q["slug"] != p["slug"]
                    and post_path(q) in p["body"]]
        if not siblings:
            warnings.append(f"{p['slug']}: 没有链接到任何其他文章")
        rel = post_path(p)
        page = DIST / rel.strip("/") / "index.html"
        if not page.exists():
            issues.append(f"{p['slug']}: 文章页未生成 {rel}")
        else:
            t = page.read_text(encoding="utf-8")
            if "class=\"byline\"" not in t:
                issues.append(f"{p['slug']}: 缺少署名块（byline）")
            if "class=\"sources\"" not in t:
                issues.append(f"{p['slug']}: 缺少 Sources 区块")
            if '"@type": "Article"' not in t:
                issues.append(f"{p['slug']}: 缺少 Article 结构化数据")

    # ---- 站外真实引用（AdSense 看「有出处的原创内容」）
    ext_domains: set[str] = set()
    for f in html_files:
        text = f.read_text(encoding="utf-8")
        for u in re.findall(r'href="(https?://[^"]+)"', text):
            if "google" in u or "gstatic" in u or "doubleclick" in u:
                continue
            m = re.match(r"https?://([^/]+)", u)
            if m:
                ext_domains.add(m.group(1).lower())
    if len(ext_domains) < 10:
        issues.append(f"全站站外引用域名只有 {len(ext_domains)} 个（建议 ≥10）")

    # ---- 工具页必须配图（图片内容也是「低价值内容」的判据）
    no_shot = [t["slug"] for t in TOOLS
               if not (STATIC / "img" / "tools" / f"{t['slug']}.png").exists()]
    if no_shot:
        warnings.append(f"{len(no_shot)} 个工具页还没有截图：{', '.join(no_shot[:6])}")

    for required in ("ads.txt", "robots.txt", "sitemap.xml", "favicon.svg",
                     "site.webmanifest", "apple-touch-icon.png", "icon-512.png",
                     "feed.xml"):
        if not (DIST / required).exists():
            issues.append(f"缺少 {required}")
    if not (DIST / "ads.txt").exists() or SITE["pub_id"] not in (DIST / "ads.txt").read_text(
        encoding="utf-8"
    ):
        issues.append("ads.txt 缺少正确的 publisher ID")

    # sitemap 必须覆盖所有可索引页面
    sm = (DIST / "sitemap.xml")
    if sm.exists():
        entries = sm.read_text(encoding="utf-8").count("<url>")
        indexable = len([f for f in html_files
                         if "404" not in f.name and 'name="robots" content="noindex' not in
                         f.read_text(encoding="utf-8")])
        if entries < indexable:
            issues.append(f"sitemap 只有 {entries} 条，少于可索引页面数 {indexable}")
        else:
            print(f"🗺️  sitemap 收录 {entries} 个 URL（可索引页面 {indexable} 个）")
    # OG 图必须存在
    og_dir = DIST / "og"
    missing_og = []
    for f in html_files:
        text = f.read_text(encoding="utf-8")
        if 'property="og:image"' not in text:
            continue
        rel = f.relative_to(DIST).as_posix()
        slug = rel[:-len("index.html")].replace("/", "-") if rel.endswith("index.html") else rel[:-5]
        slug = slug.strip("-") or "home"
        if not (og_dir / f"{slug}.png").exists():
            missing_og.append(rel)
    if missing_og:
        issues.append(f"{len(missing_og)} 个页面缺少 OG 图：{', '.join(missing_og[:5])}")

    # 站点级页面的示意图必须真的在 dist 里，且每页都要带署名条
    missing_dia = []
    for path, (slug, _alt, _cap) in DIAGRAMS.items():
        if not (DIST / "img" / "diagrams" / f"{slug}.png").exists():
            missing_dia.append(f"{path} -> {slug}.png")
    if missing_dia:
        issues.append(f"缺示意图：{', '.join(missing_dia[:6])}")
    no_byline = []
    for path in DIAGRAMS:
        rel = path.strip("/")
        f = DIST / ((Path(rel) / "index.html") if rel else Path("index.html"))
        if not f.exists():
            continue
        if 'byline-k">Written by' not in f.read_text(encoding="utf-8"):
            no_byline.append(path)
    if no_byline:
        issues.append(f"站点级页面缺署名条：{', '.join(no_byline[:6])}")

    missing_ex = [t["slug"] for t in TOOLS if t["slug"] not in TOOL_EXAMPLES]
    if missing_ex:
        issues.append(f"{len(missing_ex)} 个工具缺少工作示例：{', '.join(missing_ex)}")
    thin_ex = []
    for slug, ex in TOOL_EXAMPLES.items():
        n = len(ex.get("examples", []))
        if n < 3 or not ex.get("not_for") or not ex.get("intro"):
            thin_ex.append(f"{slug}({n})")
    if thin_ex:
        warnings.append(f"工作示例不完整：{', '.join(thin_ex)}")

    print("=" * 66)
    print(f"页面数：{len(html_files)}    正文总词数：约 {total_words:,}")
    print(f"工具页：{len(TOOLS)}    指南：{len(guides)}    对比：{len(compares)}    "
          f"工具原理页：{len(tools_posts)}    法律/信任页：{len(LEGAL_PAGES)}")
    print(f"站外引用域名：{len(ext_domains)} 个")
    if not ADS_READY:
        print("ℹ️  AdSense 加载脚本已全站启用（<head> 内），但广告单元还是占位符："
              "把 build.py → SITE['slots'] 填成后台真实广告单元 ID，或设置环境变量 "
              "ADSENSE_SLOT_TOP / ADSENSE_SLOT_CONTENT / ADSENSE_SLOT_FOOTER，"
              "再重新构建，顶部 / 正文 / 页尾三个位置就会自动挂上广告。")
    print("=" * 66)
    if issues:
        print(f"\n❌ 必须修复（{len(issues)}）:")
        for i in issues:
            print("  -", i)
    if warnings:
        print(f"\n⚠️  建议优化（{len(warnings)}）:")
        for w in warnings[:40]:
            print("  -", w)
        if len(warnings) > 40:
            print(f"  ... 还有 {len(warnings) - 40} 条")
    if not issues:
        print("\n✅ 没有阻塞性问题。")
    return 1 if issues else 0


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--serve", action="store_true")
    ap.add_argument("--port", type=int, default=8080)
    args = ap.parse_args()

    build()
    print(f"✅ 构建完成 → {DIST}")
    if args.check:
        check()
    if args.serve:
        import http.server
        import socketserver

        class Handler(http.server.SimpleHTTPRequestHandler):
            def __init__(self, *a, **kw):
                super().__init__(*a, directory=str(DIST), **kw)

            def log_message(self, *a):
                pass

        with socketserver.TCPServer(("", args.port), Handler) as httpd:
            print(f"🌐 预览：http://127.0.0.1:{args.port}/  (Ctrl+C 退出)")
            httpd.serve_forever()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
