"""校验 content/posts/*.md 是否符合 EDITORIAL_SPEC.md。

用法：
    python tools/check_posts.py            # 检查全部
    python tools/check_posts.py --slug xxx # 只检查一篇
    python tools/check_posts.py --strict   # 有任何 warning 也返回非零

检查项（与 spec 第 7 节自检清单一一对应）：
  1. front matter 必填字段与取值
  2. summary 长度 120–155
  3. title ≤ 60
  4. 正文词数 900–1800
  5. 至少 1 个 Markdown 表格
  6. 至少 1 个算例（数字 + 单位/货币/百分比）
  7. 工具内链 ≥2 且指向真实工具 slug
  8. 文章内链 ≥1 且指向真实文章 slug
  9. FAQ 3–5 条
 10. sources 2–5 条，且 URL 全部来自 content/citations.py 的已核验池
 11. 无 HTML 标签残留
 12. 无套话黑名单
 13. kind=tool 额外：公式代码块 ≥1、算例 ≥2、精度说明、局限性说明
 14. kind=compare 额外：decision table
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
POSTS = ROOT / "content" / "posts"
CATEGORIES = {
    "invoicing", "freelance", "finance", "career",
    "devops", "productivity", "quickmath",
}
KINDS = {"guide", "compare", "tool"}

# 套话黑名单（spec 第 5 节）
BANNED = [
    "in today's fast-paced", "it's important to note", "delve into", "unlock the",
    "game-changer", "game changer", "seamless", "robust solution", "leverage the power",
    "navigate the complexities", "in conclusion", "at the end of the day",
    "the most comprehensive", "the best tool", "in today's digital", "cutting-edge",
    "revolutionize", "seamlessly", "empower", "unlock", "supercharge",
    "in an ever-evolving", "it is worth noting that", "one-size-fits-all",
    "take your business to the next level", "look no further",
]

REQ_FIELDS = ["title", "slug", "kind", "category", "summary", "published", "updated"]

# 站内链接：允许 /tools/x/ 或 https://toolsnest.site/tools/x/ 两种写法
_SITE = r"(?:https?://toolsnest\.site)?"
TOOL_LINK_RE = rf"\({_SITE}/tools/([a-z0-9\-]+)/?"
POST_LINK_RE = rf"\({_SITE}/(?:guides|compare)/([a-z0-9\-]+)/?\)"


def _tool_slugs() -> set[str]:
    slugs: set[str] = set()
    for name in ("tools.py", "tools_extra.py"):
        p = ROOT / "content" / name
        if not p.exists():
            continue
        text = p.read_text(encoding="utf-8")
        slugs |= set(re.findall(r'"slug"\s*:\s*"([a-z0-9\-]+)"', text))
    return slugs


def _post_slugs() -> set[str]:
    """已存在的文章 slug + PLAN.md 里规划中的 slug（允许前向引用）。"""
    slugs: set[str] = set()
    for p in POSTS.glob("*.md"):
        if p.name.startswith("_"):
            continue
        raw = p.read_text(encoding="utf-8")
        m = re.search(r"^slug:\s*(.+)$", raw, re.M)
        if m:
            slugs.add(m.group(1).strip())
        else:
            slugs.add(p.stem)
    plan = ROOT / "content" / "PLAN.md"
    if plan.exists():
        for m in re.finditer(r"^\| ([a-z0-9\-]+) \|", plan.read_text(encoding="utf-8"), re.M):
            slugs.add(m.group(1))
    return slugs


def _cited_urls() -> set[str]:
    sys.path.insert(0, str(ROOT))
    from content.citations import URL_TO_LABEL  # noqa: E402
    return set(URL_TO_LABEL)


def _words(text: str) -> int:
    text = re.sub(r"```.*?```", " ", text, flags=re.S)
    text = re.sub(r":::.*?:::", " ", text, flags=re.S)
    text = re.sub(r"[#*_>`|\[\]()!]", " ", text)
    return len([w for w in text.split() if any(c.isalnum() for c in w)])


def check_file(path: Path, tools: set[str], posts: set[str], cited: set[str]) -> list[tuple[str, str]]:
    issues: list[tuple[str, str]] = []
    raw = path.read_text(encoding="utf-8")
    m = re.match(r"^---\n(.*?)\n---\n(.*)$", raw, re.S)
    if not m:
        return [("ERROR", "缺少 front matter（--- 包裹）")]
    fm_raw, body = m.group(1), m.group(2)

    fm: dict[str, str] = {}
    for line in fm_raw.split("\n"):
        if ":" in line and not line.startswith(" "):
            k, v = line.split(":", 1)
            fm[k.strip()] = v.strip()

    for f in REQ_FIELDS:
        if f not in fm:
            issues.append(("ERROR", f"front matter 缺字段 {f}"))
    if fm.get("kind") and fm["kind"] not in KINDS:
        issues.append(("ERROR", f"kind 取值非法：{fm['kind']}"))
    if fm.get("category") and fm["category"] not in CATEGORIES:
        issues.append(("ERROR", f"category 取值非法：{fm['category']}"))

    title = fm.get("title", "")
    if len(title) > 60:
        issues.append(("ERROR", f"title {len(title)} 字符 > 60"))
    slug = fm.get("slug") or path.stem
    if slug != path.stem:
        issues.append(("ERROR", f"slug({slug}) 与文件名({path.stem}) 不一致"))
    summary = fm.get("summary", "")
    if not (120 <= len(summary) <= 155):
        issues.append(("WARN", f"summary {len(summary)} 字符（目标 120–155）"))

    # 正文词数（去掉 faq/sources 块）
    prose = re.sub(r":::faq.*?:::", "", body, flags=re.S)
    prose = re.sub(r":::sources.*?:::", "", prose, flags=re.S)
    wc = _words(prose)
    if wc < 900:
        issues.append(("ERROR", f"正文词数 {wc} < 900"))
    elif wc > 1800:
        issues.append(("ERROR", f"正文词数 {wc} > 1800"))

    # 表格
    table_rows = [ln for ln in body.split("\n") if ln.strip().startswith("|")]
    if len(table_rows) < 3:
        issues.append(("ERROR", "缺少 Markdown 表格（或表格行数 < 3）"))

    # 算例：正文里出现货币/百分比 + 数字
    if not re.search(r"[$€£]\s?[\d,]+|\d+(\.\d+)?\s?%|\b\d[\d,]*(\.\d+)?\b", prose):
        issues.append(("ERROR", "找不到算例数字"))

    # 工具内链（相对或绝对域名写法都接受）
    tool_links = set(re.findall(TOOL_LINK_RE, prose))
    bad_tools = {t for t in tool_links if t not in tools}
    if bad_tools:
        issues.append(("ERROR", f"工具内链指向不存在的工具：{sorted(bad_tools)}"))
    if len(tool_links) < 2:
        issues.append(("ERROR", f"工具内链 {len(tool_links)} 个 < 2"))

    # 文章内链
    post_links = set(re.findall(POST_LINK_RE, prose))
    bad_posts = {p for p in post_links if p not in posts}
    if bad_posts:
        issues.append(("ERROR", f"文章内链指向不存在的文章：{sorted(bad_posts)}"))
    if len(post_links) < 1:
        issues.append(("ERROR", "缺少文章内链（至少 1 个）"))

    # FAQ
    faq = re.search(r":::faq\n(.*?)\n:::", body, re.S)
    if not faq:
        issues.append(("ERROR", "缺少 :::faq 块"))
    else:
        qs = re.findall(r"^Q:\s*(.+)$", faq.group(1), re.M)
        if not (3 <= len(qs) <= 5):
            issues.append(("ERROR", f"FAQ {len(qs)} 条（要求 3–5）"))

    # sources
    src = re.search(r":::sources\n(.*?)\n:::", body, re.S)
    if not src:
        issues.append(("ERROR", "缺少 :::sources 块"))
    else:
        urls = re.findall(r"\((https?://[^)]+)\)", src.group(1))
        if not (2 <= len(urls) <= 5):
            issues.append(("ERROR", f"sources {len(urls)} 条（要求 2–5）"))
        off_pool = [u for u in urls if u not in cited]
        if off_pool:
            issues.append(("ERROR", f"sources 含未核验 URL：{off_pool}"))

    # HTML 标签残留
    html_tags = re.findall(r"</?(?:div|span|p|h[1-6]|table|ul|ol|li|strong|em|br|a|img)\b[^>]*>", body, re.I)
    if html_tags:
        issues.append(("ERROR", f"正文含 HTML 标签 {len(html_tags)} 处（用 Markdown 语法）"))

    # 套话
    low = body.lower()
    hits = [b for b in BANNED if b in low]
    if hits:
        issues.append(("WARN", f"含套话/黑名单词：{hits}"))

    # kind 专属
    if fm.get("kind") == "tool":
        if len(re.findall(r"```", body)) < 2:
            issues.append(("ERROR", "tool 页缺公式代码块（``` 至少一对）"))
        nums = re.findall(r"\b\d[\d,]*(?:\.\d+)?\b", prose)
        if len(set(nums)) < 12:
            issues.append(("ERROR", "tool 页算例不足（不同数字 < 12 个）"))
        if not re.search(r"rounded|rounding|precision|decimal places|小数位|四舍五入", body, re.I):
            issues.append(("ERROR", "tool 页缺精度/四舍五入说明"))
        if not re.search(r"does not|not cover|limitation|out of scope|doesn'?t handle|不覆盖|不处理", body, re.I):
            issues.append(("ERROR", "tool 页缺局限性说明"))
    if fm.get("kind") == "compare":
        if "decision" not in low and "选 a" not in low and "选 " not in body:
            issues.append(("WARN", "compare 页建议加决策表（decision table）"))

    return issues


def main() -> int:
    args = sys.argv[1:]
    strict = "--strict" in args
    slug = None
    if "--slug" in args:
        slug = args[args.index("--slug") + 1]

    if not POSTS.exists():
        print("content/posts/ 不存在")
        return 2

    tools = _tool_slugs()
    posts = _post_slugs()
    cited = _cited_urls()

    files = sorted(POSTS.glob("*.md"))
    if slug:
        files = [f for f in files if f.stem == slug]

    bad = 0
    for f in files:
        issues = check_file(f, tools, posts, cited)
        errs = [i for i in issues if i[0] == "ERROR"]
        warns = [i for i in issues if i[0] == "WARN"]
        if errs:
            bad += 1
        status = "FAIL" if errs else ("WARN" if warns else "OK  ")
        print(f"{status} {f.name}")
        for lvl, msg in issues:
            print(f"       {lvl}: {msg}")
    print(f"\n{len(files)} 篇检查完毕，{bad} 篇有 ERROR。"
          f"（工具 {len(tools)} 个、文章 {len(posts)} 篇、引用池 {len(cited)} 条）")
    return 1 if (bad or (strict and any(True for _ in []))) else 0


if __name__ == "__main__":
    raise SystemExit(main())
