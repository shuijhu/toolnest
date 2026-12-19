"""内容加载器：把 content/posts/*.md 读成 build.py 能用的文章字典。

设计目标
--------
1. **一篇一个文件** —— 让多个人（或多条并行流水线）同时写内容而不打架。
2. **零第三方依赖** —— front matter 用一个只支持「标量 + 列表」的极简解析器，
   不引入 PyYAML。
3. **正文是 Markdown** —— 写起来快，审校容易，改起来不会把 HTML 改坏。

文件格式
--------
    ---
    title: How to Set Your Freelance Rate in 2026
    slug: set-your-freelance-rate-2026
    kind: guide
    category: freelance
    summary: 50–160 字的摘要，同时用作 meta description。
    published: 2026-12-18
    updated: 2026-12-20
    ---
    正文（Markdown）……

正文里可以用两个自定义块：

    :::faq
    Q: 问题？
    A: 答案。
    :::

    :::sources
    - [机构 — 页面标题](https://example.org/page)
    :::

kind 取值：guide / compare / tool —— 决定 URL 前缀：
guide → /guides/<slug>/，compare → /compare/<slug>/，tool → /tools/<slug>/how-it-works/
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))

from markdown import md_to_html  # noqa: E402

POSTS_DIR = ROOT / "content" / "posts"

# 目录 → URL 前缀
KIND_PREFIX = {
    "guide": "/guides",
    "compare": "/compare",
    "tool": "/tools",
}

FRONT_MATTER_RE = re.compile(r"^---\s*\n(.*?)\n---\s*\n?(.*)$", re.S)
DIRECTIVE_RE = re.compile(r"^:::\s*(\w+)\s*$", re.M)

ALLOWED_KINDS = set(KIND_PREFIX)


def _parse_front_matter(raw: str) -> dict:
    """解析 front matter。只支持 `key: value`，value 可以为空（表示后续是列表）。"""
    data: dict = {}
    key = None
    for line in raw.split("\n"):
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        if line.startswith((" ", "\t")) and line.lstrip().startswith("- "):
            # 列表项
            if key is None:
                continue
            data.setdefault(key, [])
            if not isinstance(data[key], list):
                data[key] = []
            data[key].append(line.lstrip()[2:].strip())
            continue
        if ":" not in line:
            continue
        key, _, value = line.partition(":")
        key = key.strip()
        value = value.strip()
        data[key] = value if value else []
    return data


def _extract_directives(body: str) -> tuple[str, list[tuple[str, str]], list[tuple[str, str]]]:
    """从正文里摘出 :::faq 和 :::sources 块。

    返回 (去掉块之后的正文, faq 列表, sources 列表)
    """
    faq: list[tuple[str, str]] = []
    sources: list[tuple[str, str]] = []
    lines = body.split("\n")
    out: list[str] = []
    i = 0
    n = len(lines)
    while i < n:
        m = DIRECTIVE_RE.match(lines[i].strip())
        if not m:
            out.append(lines[i])
            i += 1
            continue
        kind = m.group(1)
        # 找到收尾的 :::
        j = i + 1
        block: list[str] = []
        while j < n and lines[j].strip() != ":::":
            block.append(lines[j])
            j += 1
        if kind == "faq":
            cur_q = None
            cur_a: list[str] = []
            for raw in block:
                s = raw.strip()
                if s.startswith("Q:"):
                    if cur_q is not None:
                        faq.append((cur_q, " ".join(x for x in cur_a if x).strip()))
                    cur_q = s[2:].strip()
                    cur_a = []
                elif s.startswith("A:"):
                    cur_a.append(s[2:].strip())
                elif cur_q is not None:
                    cur_a.append(s)
            if cur_q is not None:
                faq.append((cur_q, " ".join(x for x in cur_a if x).strip()))
        elif kind == "sources":
            for raw in block:
                s = raw.strip()
                mm = re.match(r"^-\s*\[([^\]]+)\]\(([^)]+)\)\s*$", s)
                if mm:
                    sources.append((mm.group(1), mm.group(2)))
        # kind == "sources"/"faq" 之外的块原样保留
        elif kind not in ("faq", "sources"):
            out.append(lines[i])
            out.extend(block)
            out.append(":::")
        i = j + 1 if j < n else n
    return "\n".join(out), faq, sources


def _tool_refs(body: str) -> list[str]:
    """从正文里提取站内工具链接（/tools/<slug>/），去重并保持出现顺序。"""
    refs: list[str] = []
    for m in re.finditer(r"/tools/([a-z0-9-]+)/", body):
        slug = m.group(1)
        if slug not in refs:
            refs.append(slug)
    return refs


def _reading_time(html_text: str) -> str:
    words = len(re.sub(r"<[^>]+>", " ", html_text).split())
    return f"{max(1, round(words / 200))} min read"


def load_posts() -> list[dict]:
    """读取 content/posts/ 下所有 .md，返回文章字典列表。"""
    posts: list[dict] = []
    if not POSTS_DIR.exists():
        return posts
    for path in sorted(POSTS_DIR.glob("*.md")):
        if path.name.startswith("_"):
            continue
        raw = path.read_text(encoding="utf-8")
        m = FRONT_MATTER_RE.match(raw)
        if not m:
            raise SystemExit(f"[posts] {path.name}: 缺少 front matter（--- 包裹）")
        meta = _parse_front_matter(m.group(1))
        body_md = m.group(2)

        title = meta.get("title", "").strip()
        slug = meta.get("slug", path.stem).strip()
        kind = meta.get("kind", "guide").strip().lower()
        if kind not in ALLOWED_KINDS:
            raise SystemExit(f"[posts] {path.name}: kind='{kind}' 非法（{'/'.join(sorted(ALLOWED_KINDS))}）")
        if not title:
            raise SystemExit(f"[posts] {path.name}: 缺少 title")
        if not slug:
            raise SystemExit(f"[posts] {path.name}: 缺少 slug")

        body_md, faq, sources = _extract_directives(body_md)
        body_html = md_to_html(body_md)

        # 显式声明的关联工具（front matter tools: a, b）优先，正文里出现的自动补上
        declared = meta.get("tools", [])
        if isinstance(declared, str):
            declared = [t.strip() for t in declared.split(",") if t.strip()]
        tools: list[str] = []
        for t in list(declared) + _tool_refs(body_md):
            if t and t not in tools:
                tools.append(t)

        summary = meta.get("summary", "").strip()
        published = meta.get("published", "").strip()
        updated = meta.get("updated", "").strip() or published

        posts.append(
            {
                "slug": slug,
                "title": title,
                "summary": summary,
                "kind": kind,
                "category": meta.get("category", "quickmath").strip(),
                "published": published,
                "updated": updated,
                "body": body_html,
                "faq": faq,
                "sources": sources,
                "tools": tools,
                "reading_time": meta.get("reading_time", "").strip() or _reading_time(body_html),
                "path": path,
            }
        )
    return posts


if __name__ == "__main__":
    posts = load_posts()
    print(f"共 {len(posts)} 篇：")
    for p in posts:
        words = len(re.sub(r"<[^>]+>", " ", p["body"]).split())
        print(f"  [{p['kind']:7}] {p['slug']:42} {words:5} 词  faq={len(p['faq'])} src={len(p['sources'])}")
