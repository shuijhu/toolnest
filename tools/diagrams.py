"""生成站点级页面的示意图（流程图 / 卡片图 / 条形图 / 时间线）。

这些图不是装饰。每一张里的数字与文字都来自站点自己的内容：
工具数、文章数、引用来源的统计、站点维护记录，全部现场从 content/ 里算出来。
图下方的 figcaption 会把要点用文字重复一遍，所以信息既能被搜索引擎读到，
也能被人快速扫读 —— 图本身不是唯一的信息来源。

用法:
    python tools/diagrams.py --out static/img/diagrams

依赖 Pillow；缺失时静默跳过（站点照常发布，只是没有这几张图）。
"""

from __future__ import annotations

import argparse
import importlib.util
import sys
from collections import Counter
from pathlib import Path
from urllib.parse import urlparse

try:
    from PIL import Image, ImageDraw, ImageFont
except ImportError:  # pragma: no cover
    Image = None

ROOT = Path(__file__).resolve().parent.parent
FONT_DIR = Path(r"C:\Windows\Fonts")
FONT_BOLD = FONT_DIR / "segoeuib.ttf"
FONT_REG = FONT_DIR / "segoeui.ttf"
FONT_SEMI = FONT_DIR / "seguisb.ttf"

W = 1200
BG = (248, 250, 252)
INK = (15, 23, 42)
MUTED = (100, 116, 139)
BRAND = (29, 78, 216)
BRAND_SOFT = (219, 234, 254)
ACCENT = (13, 148, 136)
ACCENT_SOFT = (204, 251, 241)
LINE = (203, 213, 225)
WHITE = (255, 255, 255)


# --------------------------------------------------------------------------
# 基础绘制工具
# --------------------------------------------------------------------------
def _font(path: Path, size: int):
    if path.exists():
        return ImageFont.truetype(str(path), size)
    return ImageFont.load_default()


def _wrap(draw, text: str, font, max_width: int) -> list[str]:
    words = text.split()
    lines: list[str] = []
    line = ""
    for w in words:
        trial = (line + " " + w).strip()
        if draw.textlength(trial, font=font) <= max_width or not line:
            line = trial
        else:
            lines.append(line)
            line = w
    if line:
        lines.append(line)
    return lines


def _canvas(height: int):
    img = Image.new("RGB", (W, height), BG)
    return img, ImageDraw.Draw(img)


def _title(draw, title: str, subtitle: str = "") -> int:
    """画页眉，返回正文起始 y。"""
    f_t = _font(FONT_BOLD, 40)
    f_s = _font(FONT_REG, 24)
    draw.rounded_rectangle([56, 52, 116, 112], radius=14, fill=BRAND)
    tw = draw.textlength("TN", font=_font(FONT_BOLD, 30))
    draw.text((56 + (60 - tw) / 2, 64), "TN", font=_font(FONT_BOLD, 30), fill=WHITE)
    draw.text((136, 58), title, font=f_t, fill=INK)
    y = 118
    if subtitle:
        for ln in _wrap(draw, subtitle, f_s, W - 112)[:2]:
            draw.text((56, y), ln, font=f_s, fill=MUTED)
            y += 32
    return y + 22


def _caption(draw, caption: str, bottom: int) -> None:
    f_c = _font(FONT_REG, 21)
    lines = _wrap(draw, caption, f_c, W - 112)[:3]
    y = bottom + 26
    for ln in lines:
        draw.text((56, y), ln, font=f_c, fill=MUTED)
        y += 30


# --------------------------------------------------------------------------
# 四种版式
# --------------------------------------------------------------------------
def render_flow(title: str, steps: list[tuple[str, str]], caption: str,
                out: Path, subtitle: str = "") -> bool:
    """流程图：每个工具/文章的产出流程。"""
    if Image is None:
        return False
    n = len(steps)
    gap = 26
    margin = 56
    bw = int((W - 2 * margin - gap * (n - 1)) / n)
    f_n = _font(FONT_BOLD, 19)
    f_t = _font(FONT_BOLD, 26)
    f_b = _font(FONT_REG, 17)
    # 高度按最长的一格算，避免文字溢出卡片
    probe = ImageDraw.Draw(Image.new("RGB", (10, 10)))
    bh = 0
    for head, body in steps:
        need = 62 + 32 * len(_wrap(probe, head, f_t, bw - 40)[:3]) + 4
        need += 25 * len(_wrap(probe, body, f_b, bw - 40)[:6])
        bh = max(bh, need + 26)
    height = 210 + bh + 130
    img, draw = _canvas(height)
    y = _title(draw, title, subtitle)
    for i, (head, body) in enumerate(steps):
        x = margin + i * (bw + gap)
        fill = BRAND_SOFT if i % 2 == 0 else ACCENT_SOFT
        edge = BRAND if i % 2 == 0 else ACCENT
        draw.rounded_rectangle([x, y, x + bw, y + bh], radius=16,
                               fill=fill, outline=edge, width=2)
        draw.text((x + 20, y + 20), f"{i + 1}", font=_font(FONT_BOLD, 30), fill=edge)
        ty = y + 62
        for ln in _wrap(draw, head, f_t, bw - 40)[:3]:
            draw.text((x + 20, ty), ln, font=f_t, fill=INK)
            ty += 32
        ty += 4
        for ln in _wrap(draw, body, f_b, bw - 40)[:6]:
            draw.text((x + 20, ty), ln, font=f_b, fill=MUTED)
            ty += 25
        if i < n - 1:
            ax = x + bw + 6
            ay = y + bh / 2
            draw.line([ax, ay, ax + gap - 12, ay], fill=LINE, width=3)
            draw.polygon([(ax + gap - 12, ay - 7), (ax + gap - 1, ay), (ax + gap - 12, ay + 7)],
                         fill=LINE)
    _caption(draw, caption, y + bh)
    out.parent.mkdir(parents=True, exist_ok=True)
    img.save(out, "PNG", optimize=True)
    return True


def render_cards(title: str, cards: list[tuple[str, str]], caption: str,
                 out: Path, subtitle: str = "") -> bool:
    """卡片图：把一件事拆成几个要点。"""
    if Image is None:
        return False
    n = len(cards)
    cols = 3 if n >= 3 else n
    rows = (n + cols - 1) // cols
    vgap = 26
    margin = 56
    gap = 26
    cw = int((W - 2 * margin - gap * (cols - 1)) / cols)
    f_h = _font(FONT_BOLD, 25)
    f_b = _font(FONT_REG, 18)
    probe = ImageDraw.Draw(Image.new("RGB", (10, 10)))
    ch = 0
    for head, body in cards:
        need = 22 + 30 * len(_wrap(probe, head, f_h, cw - 44)[:2]) + 6
        need += 25 * len(_wrap(probe, body, f_b, cw - 44)[:5])
        ch = max(ch, need + 24)
    height = 230 + rows * (ch + vgap) + 90
    img, draw = _canvas(height)
    y = _title(draw, title, subtitle)
    for i, (head, body) in enumerate(cards):
        r, c = divmod(i, cols)
        x = margin + c * (cw + gap)
        yy = y + r * (ch + vgap)
        draw.rounded_rectangle([x, yy, x + cw, yy + ch], radius=14,
                               fill=WHITE, outline=LINE, width=2)
        draw.rectangle([x, yy, x + 6, yy + ch], fill=BRAND)
        hy = yy + 22
        for ln in _wrap(draw, head, f_h, cw - 44)[:2]:
            draw.text((x + 24, hy), ln, font=f_h, fill=INK)
            hy += 30
        hy += 6
        for ln in _wrap(draw, body, f_b, cw - 44)[:5]:
            draw.text((x + 24, hy), ln, font=f_b, fill=MUTED)
            hy += 25
    _caption(draw, caption, y + rows * (ch + vgap) - vgap)
    out.parent.mkdir(parents=True, exist_ok=True)
    img.save(out, "PNG", optimize=True)
    return True


def render_bars(title: str, rows: list[tuple[str, str, float]],
                caption: str, out: Path, subtitle: str = "", unit: str = "") -> bool:
    """条形图：数量分布（按真实统计，不拍脑袋）。"""
    if Image is None:
        return False
    rh = 52
    height = 250 + len(rows) * rh + 110
    img, draw = _canvas(height)
    y = _title(draw, title, subtitle)
    f_l = _font(FONT_REG, 21)
    f_v = _font(FONT_BOLD, 22)
    label_w = 470
    maxv = max((r[2] for r in rows), default=1.0) or 1.0
    bar_x = margin = 56
    bar_max = W - margin - 150 - (bar_x + label_w)
    for i, (label, value, num) in enumerate(rows):
        yy = y + i * rh
        draw.text((bar_x, yy + 6), label, font=f_l, fill=INK)
        w = max(6, int(bar_max * (num / maxv)))
        draw.rounded_rectangle([bar_x + label_w, yy + 4, bar_x + label_w + w, yy + 32],
                               radius=9, fill=BRAND)
        draw.text((bar_x + label_w + w + 14, yy + 4), f"{value}{unit}", font=f_v, fill=BRAND)
    _caption(draw, caption, y + len(rows) * rh)
    out.parent.mkdir(parents=True, exist_ok=True)
    img.save(out, "PNG", optimize=True)
    return True


def render_timeline(title: str, events: list[tuple[str, str]], caption: str,
                    out: Path, subtitle: str = "") -> bool:
    """时间线：站点维护记录。"""
    if Image is None:
        return False
    rh = 54
    height = 240 + len(events) * rh + 100
    img, draw = _canvas(height)
    y = _title(draw, title, subtitle)
    lx = 230
    f_d = _font(FONT_BOLD, 21)
    f_t = _font(FONT_REG, 20)
    line_x = 190
    draw.line([line_x, y + 8, line_x, y + len(events) * rh - 10], fill=LINE, width=3)
    for i, (date, text) in enumerate(events):
        yy = y + i * rh
        draw.ellipse([line_x - 8, yy + 8, line_x + 8, yy + 24], fill=BRAND)
        draw.text((56, yy + 2), date, font=f_d, fill=BRAND)
        for j, ln in enumerate(_wrap(draw, text, f_t, W - lx - 70)[:1]):
            draw.text((lx, yy + 2), ln, font=f_t, fill=INK)
    _caption(draw, caption, y + len(events) * rh)
    out.parent.mkdir(parents=True, exist_ok=True)
    img.save(out, "PNG", optimize=True)
    return True


# --------------------------------------------------------------------------
# 真实数据
# --------------------------------------------------------------------------
def _load_build():
    """把 build.py 当模块加载，复用它的 SITE / TOOLS / POSTS / SITE_CHANGELOG。"""
    spec = importlib.util.spec_from_file_location("toolnest_build", ROOT / "build.py")
    mod = importlib.util.module_from_spec(spec)
    sys.modules["toolnest_build"] = mod
    spec.loader.exec_module(mod)
    return mod


def _citations_by_domain(mod) -> list[tuple[str, str, float]]:
    """统计全站引用的一手来源域名（按去重后的引用条目数排序）。

    标签用域名本身而不是来源标题：标题往往很长，会把条形图压扁；
    域名才是这张图要回答的问题 —— 「我们引用的是谁」。
    """
    counter: Counter[str] = Counter()
    for post in mod.POSTS:
        for item in post.get("sources", []) or []:
            url = item[1]
            dom = urlparse(url).netloc.lower().replace("www.", "")
            counter[dom] += 1
    return [(d, d, float(c)) for d, c in counter.most_common(10)]


def _tools_by_category(mod) -> list[tuple[str, str, float]]:
    counts = Counter(t["category"] for t in mod.TOOLS)
    rows = []
    for cid, label, _icon in mod.CATEGORIES:
        n = counts.get(cid, 0)
        rows.append((label, str(n), float(n)))
    return rows


def _categories_overview(mod) -> list[tuple[str, str, float]]:
    rows = []
    for cid, label, _icon in mod.CATEGORIES:
        c = mod.CATEGORIES_CONTENT.get(cid)
        if not c:
            continue
        tools = len(mod._category_tools(cid))
        posts = len(mod._category_posts(cid))
        rows.append((label, f"{tools} tool{'' if tools == 1 else 's'} · "
                    f"{posts} article{'' if posts == 1 else 's'}", float(tools + posts)))
    return rows


# --------------------------------------------------------------------------
# 14 张图
# --------------------------------------------------------------------------
def build_all(out_dir: Path) -> list[Path]:
    mod = _load_build()
    out_dir.mkdir(parents=True, exist_ok=True)
    made: list[Path] = []

    def emit(name: str, fn) -> None:
        p = out_dir / name
        try:
            if fn(p):
                made.append(p)
        except Exception as exc:  # noqa: BLE001
            print(f"⚠️  {name}: {exc}")

    # 0. 站点全景（首页用）：这个站到底由什么构成
    n_guides = len(mod.posts_of("guide"))
    n_compares = len(mod.posts_of("compare"))
    n_walk = len(mod.posts_of("tool"))
    n_cites = sum(len(p.get("sources", []) or []) for p in mod.POSTS)
    emit("site-map.png", lambda p: render_cards(
        "What is on this site",
        [
            (f"{len(mod.TOOLS)} calculators",
             "Every one runs in your browser, shows the formula it used, and has a walkthrough "
             "article that explains where that formula comes from."),
            (f"{len(mod.POSTS)} articles",
             f"{n_walk} walkthroughs, {n_guides} guides and {n_compares} comparisons. Each one "
             "names its sources and the date it was last reviewed."),
            (f"{len(mod.CATEGORIES)} topic areas",
             "From invoicing and payments to site reliability, grouped the way people actually "
             "arrive here rather than the way a filing cabinet would."),
            (f"{n_cites} citations",
             "Every figure on the site points at the authority it came from, and the source "
             "index lists which page cites which source."),
        ],
        "Everything on this site is counted from the site itself, so the numbers here cannot "
        "drift away from what is actually published.",
        p,
        subtitle="The whole site, in four numbers",
    ))

    # 1. 工具总览
    cats = _tools_by_category(mod)
    emit("tools-catalogue.png", lambda p: render_bars(
        "The whole catalogue on one page",
        cats,
        f"{len(mod.TOOLS)} calculators, grouped into {len(mod.CATEGORIES)} topics. Every one runs "
        "in the browser and shows the formula it used.",
        p,
        subtitle="How many calculators sit in each topic",
    ))

    # 2. 指南的结构
    emit("guide-anatomy.png", lambda p: render_cards(
        "What every guide contains",
        [
            ("The question",
             "The one problem the guide answers, stated up front, so you know what you are getting "
             "before you read a word."),
            ("The numbers",
             "Real values with the assumptions written beside them, and the arithmetic shown rather "
             "than asserted."),
            ("A worked example",
             "One case taken from start to finish, including the part where the usual method goes "
             "wrong."),
            ("The edge cases",
             "Where the formula breaks and what to do instead — the part most guides skip and the "
             "part you need most."),
            ("The sources",
             "The primary authority behind every figure, linked so you can check the claim rather "
             "than trust it."),
            ("The tool",
             "The calculator that runs the same numbers with your own inputs, in your own browser."),
        ],
        f"{len(mod.posts_of('guide'))} guides. None of them is a listicle: each one works a problem "
        "through to a number you can use.",
        p,
        subtitle="Six parts, in the same order, on every guide",
    ))

    # 3. 对比的结构
    emit("compare-anatomy.png", lambda p: render_cards(
        "What every comparison settles",
        [
            ("Option A, fairly stated",
             "The strongest version of the first case, with its real advantages and its real "
             "limits."),
            ("Option B, fairly stated",
             "The same courtesy for the other side, using the same yardstick."),
            ("The trade-off",
             "What each choice costs you, in money, in time or in flexibility — not in adjectives."),
            ("The deciding question",
             "The single question whose answer tells you which side to take."),
            ("The tool to test your case",
             "The calculator that runs both sides on your numbers instead of their assumptions."),
            ("When to pick either",
             "The situations where the other option is simply the right one."),
        ],
        f"{len(mod.posts_of('compare'))} comparisons. Each one ends with a question you can answer "
        "about your own situation.",
        p,
        subtitle="Six parts, in the same order, on every comparison",
    ))

    # 4. 分类总览
    emit("categories-overview.png", lambda p: render_bars(
        "Every topic, and what is in it",
        _categories_overview(mod),
        "Each topic page explains the arithmetic behind its tools, then lists the guides and "
        "comparisons that use them.",
        p,
        subtitle="Calculators and articles per topic",
    ))

    # 5. 站点维护时间线
    events = [(d, t) for d, t, _link in mod.SITE_CHANGELOG][:8]
    emit("updates-timeline.png", lambda p: render_timeline(
        "How this site has changed",
        events,
        "Every later change is logged in the same place, with the date it went live.",
        p,
        subtitle="The last eight changes, newest first",
    ))

    # 6. 工具是怎么做出来的
    emit("build-pipeline.png", lambda p: render_flow(
        "How a calculator gets built and tested",
        [
            ("Find the authority",
             "A statute, a tax rule, a published standard or an official documentation page — "
             "never a blog post."),
            ("Write the formula",
             "In plain arithmetic, with every assumption and every rounding decision written next "
             "to it."),
            ("Implement it",
             "Plain JavaScript with no framework, so the code stays short enough to read and "
             "audit."),
            ("Cross-check it",
             "The same inputs worked out by hand and by machine. Any difference is a bug until "
             "proven otherwise."),
            ("Publish and review",
             "Sources linked, worked examples added, review date recorded, and the code published "
             "so you can check it."),
        ],
        "Every calculator on this site has been through all five steps.",
        p,
        subtitle="Five steps, in order, every time",
    ))

    # 7. 文章是怎么发出去的
    emit("editorial-pipeline.png", lambda p: render_flow(
        "How an article gets published",
        [
            ("Pick a real question",
             "What people actually ask, not what happens to rank. If we cannot answer it with "
             "numbers, we do not write it."),
            ("Read the primary sources",
             "The authority itself first. Secondary summaries are used as a pointer, never as the "
             "citation."),
            ("Draft the working",
             "The arithmetic is written out. A reader should be able to redo it with a "
             "calculator."),
            ("Fact-check every figure",
             "Each number recomputed by hand against the linked source, and the code checked "
             "against the written formula."),
            ("Publish and correct",
             "Review date recorded, changes logged on the updates page, and every correction "
             "published rather than quietly fixed."),
        ],
        "Three checkpoints before anything goes live: sources found, figures recomputed, and a "
        "second read of the whole page.",
        p,
        subtitle="Five steps, three hard checkpoints",
    ))

    # 8. 引用来源统计
    emit("citations-by-source.png", lambda p: render_bars(
        "Where the numbers come from",
        _citations_by_domain(mod),
        "We link to the authority itself — the statute, the tax rule, the published standard — "
        "not to somebody's summary of it.",
        p,
        subtitle="Citations across the site, by source domain",
    ))

    # 9. 我们发布了什么
    n_posts = len(mod.POSTS)
    n_walk = len(mod.posts_of("tool"))
    n_guides = len(mod.posts_of("guide"))
    n_comp = len(mod.posts_of("compare"))
    n_src = len({urlparse(u).netloc for post in mod.POSTS
                 for _l, u in (post.get("sources", []) or [])})
    emit("about-inventory.png", lambda p: render_cards(
        "What ToolNest publishes today",
        [
            (f"{len(mod.TOOLS)} calculators",
             "Free, browser-based and private. Each one shows the formula it used, not just the "
             "answer."),
            (f"{n_walk} walkthroughs",
             "One per tool: every field, the full formula, where the rounding happens and what the "
             "tool does not cover."),
            (f"{n_guides} guides",
             "Longer pieces that work one problem through from the question to the number you "
             "can use."),
            (f"{n_comp} comparisons",
             "Two approaches put side by side with numbers, ending in the question that decides "
             "it for you."),
            (f"{n_posts} pieces in all",
             "Each one names its author, carries a review date and links the sources behind its "
             "figures."),
            (f"{n_src} source domains",
             "Tax authorities, statutes, standards bodies and official documentation — linked, "
             "not paraphrased."),
        ],
        "Every page carries a named author, a review date and a link to the primary source behind "
        "its numbers.",
        p,
        subtitle="The inventory, counted from the site's own content",
    ))

    # 10. 更正是怎么走的
    emit("corrections-flow.png", lambda p: render_flow(
        "How a correction gets fixed",
        [
            ("You report it",
             "Through the contact page, with the inputs if it is a calculation that came out "
             "wrong."),
            ("We reproduce it",
             "The same inputs, the same formula, on our side. If we cannot reproduce it, we say "
             "so."),
            ("We fix the cause",
             "The code, the formula or the wording — whichever is actually wrong, not whichever "
             "is quickest."),
            ("We re-check the page",
             "The article, the worked examples and the tool all get re-read against the same "
             "source."),
            ("We publish the change",
             "Logged on the updates page with the date and what moved, so you can see the fix "
             "rather than guess at it."),
        ],
        "Every correction we have made is listed on the updates page.",
        p,
        subtitle="Five steps, and the last one is public",
    ))

    # 11. 你输入的东西去了哪
    emit("privacy-data-flow.png", lambda p: render_flow(
        "What happens to what you type",
        [
            ("You type a number",
             "Into a field in your own browser. There is no account to create and nothing to "
             "upload."),
            ("Your browser calculates",
             "Plain JavaScript runs on your own machine. The formula is in the page source, in "
             "our public repository."),
            ("Nothing is sent",
             "No request carries your input to us or to anyone else. The calculators have no "
             "backend behind them."),
            ("Nothing is stored",
             "We keep no copy of what you entered, and there is no database behind the tools to "
             "keep it in."),
        ],
        "Advertising and analytics run separately from the calculators, and neither of them "
        "receives what you type.",
        p,
        subtitle="Four steps, and the last two are the important ones",
    ))

    # 12. 条款摘要
    emit("terms-summary.png", lambda p: render_cards(
        "The terms in three parts",
        [
            ("What this site is",
             "A free reference: calculators, walkthroughs, guides and comparisons, published "
             "without a paywall and without an account."),
            ("What this site is not",
             "Not a bank, a payroll provider or an accounting package. We cannot file anything "
             "for you and we do not hold money on your behalf."),
            ("What you can do with it",
             "Use the numbers, check them against the sources we link, and use the code in our "
             "public repository."),
        ],
        "The version on the page is the one that applies; this is only the summary.",
        p,
        subtitle="A summary of the terms, not a replacement for them",
    ))

    # 13. 免责声明摘要
    emit("disclaimer-summary.png", lambda p: render_cards(
        "What this site does not do",
        [
            ("We do not give professional advice",
             "Nothing here is legal, tax or financial advice, and no page should be read as a "
             "recommendation to you or your business."),
            ("We are not your accountant",
             "The figures are worked examples that show the arithmetic. They are not quotes, "
             "filings or anything you can submit to an authority."),
            ("We cannot file anything",
             "We do not register tax ids, submit returns, open accounts or deal with regulators "
             "on your behalf."),
            ("Check before you commit",
             "Before a number goes into a contract, a filing or a payment, have a qualified "
             "professional check it for your situation."),
        ],
        "The full disclaimer is on the page; this is the short version of it.",
        p,
        subtitle="Four things we do not do, stated plainly",
    ))

    # 14. 资金来源摘要
    emit("funding-summary.png", lambda p: render_cards(
        "How ToolNest is funded",
        [
            ("Advertising",
             "Display ads from Google's AdSense network, clearly marked and kept out of the "
             "working so the arithmetic is never obscured."),
            ("No affiliate links",
             "Nothing on this site earns us a commission. There is no referral code behind any "
             "tool, guide or recommendation."),
            ("No sponsorship",
             "Nobody pays to be mentioned, and no page is written for a brand. We will not take "
             "money for a mention."),
            ("No data sold",
             "We do not sell, share or rent anything about you, and the tools have no backend "
             "that could collect it."),
        ],
        "One source of income, disclosed on every page that carries an ad.",
        p,
        subtitle="Four things about the money side",
    ))

    return made


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default="static/img/diagrams")
    args = ap.parse_args()
    out = Path(args.out)
    if not out.is_absolute():
        out = ROOT / out
    made = build_all(out)
    print(f"生成 {len(made)} 张示意图 → {out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
