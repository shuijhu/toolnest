"""生成社交分享图（OG image 1200×630）、apple-touch-icon 与 site.webmanifest。

被 build.py 调用。依赖 Pillow；缺失时静默跳过（站点仍然可用，只是没有分享图）。

    python tools/ogimage.py --dist dist
"""

from __future__ import annotations

import argparse
import html
import json
import re
import sys
from pathlib import Path

try:
    from PIL import Image, ImageDraw, ImageFont
except ImportError:  # pragma: no cover
    Image = None

FONT_DIR = Path(r"C:\Windows\Fonts")
FONT_BOLD = FONT_DIR / "segoeuib.ttf"
FONT_REG = FONT_DIR / "segoeui.ttf"
FONT_SEMI = FONT_DIR / "seguisb.ttf"

W, H = 1200, 630

BG_TOP = (29, 78, 216)       # --brand
BG_BOTTOM = (59, 130, 246)   # 品牌浅色
ACCENT = (94, 234, 212)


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


def render_og(title: str, subtitle: str, out: Path, site_name: str, url: str) -> bool:
    if Image is None:
        return False
    img = Image.new("RGB", (W, H), BG_TOP)
    draw = ImageDraw.Draw(img)

    # 竖向渐变
    for y in range(H):
        t = y / H
        draw.line(
            [(0, y), (W, y)],
            fill=(
                int(BG_TOP[0] + (BG_BOTTOM[0] - BG_TOP[0]) * t),
                int(BG_TOP[1] + (BG_BOTTOM[1] - BG_TOP[1]) * t),
                int(BG_TOP[2] + (BG_BOTTOM[2] - BG_TOP[2]) * t),
            ),
        )

    # 右上角装饰圆
    draw.ellipse([W - 240, -140, W + 180, 280], fill=(37, 99, 235))
    draw.ellipse([W - 120, 380, W + 140, 640], fill=(30, 64, 175))

    # 品牌条
    f_brand = _font(FONT_BOLD, 34)
    draw.rounded_rectangle([72, 64, 168, 160], radius=20, fill=(255, 255, 255))
    tw = draw.textlength("TN", font=f_brand)
    draw.text((72 + (96 - tw) / 2, 64 + 32), "TN", font=f_brand, fill=BG_TOP)
    draw.text((190, 88), site_name, font=f_brand, fill=(255, 255, 255))

    # 标题
    f_title = _font(FONT_BOLD, 62)
    lines = _wrap(draw, title, f_title, W - 144)[:3]
    y = 226
    for ln in lines:
        draw.text((72, y), ln, font=f_title, fill=(255, 255, 255))
        y += 74

    # 副标题
    if subtitle:
        f_sub = _font(FONT_REG, 30)
        sub_lines = _wrap(draw, subtitle, f_sub, W - 144)[:2]
        y += 14
        for ln in sub_lines:
            draw.text((72, y), ln, font=f_sub, fill=(219, 234, 254))
            y += 40

    # 底部
    draw.rectangle([72, H - 116, W - 72, H - 113], fill=(255, 255, 255, 90))
    f_foot = _font(FONT_SEMI, 26)
    draw.text((72, H - 92), url.replace("https://", ""), font=f_foot, fill=(191, 219, 254))
    draw.text((72, H - 56), "Free · private · runs in your browser", font=f_foot, fill=(147, 197, 253))

    out.parent.mkdir(parents=True, exist_ok=True)
    img.save(out, "PNG", optimize=True)
    return True


def render_icons(out_dir: Path) -> list[Path]:
    """apple-touch-icon 180×180 + 192/512 的 PWA 图标。"""
    if Image is None:
        return []
    made = []
    for size, name in ((180, "apple-touch-icon.png"), (192, "icon-192.png"), (512, "icon-512.png")):
        img = Image.new("RGB", (size, size), BG_TOP)
        draw = ImageDraw.Draw(img)
        f = _font(FONT_BOLD, int(size * 0.46))
        tw = draw.textlength("TN", font=f)
        draw.text(((size - tw) / 2, (size - size * 0.30)), "TN", font=f, fill=(255, 255, 255))
        p = out_dir / name
        img.save(p, "PNG", optimize=True)
        made.append(p)
    return made


def build_from_dist(dist: Path, site_name: str, url: str) -> int:
    count = 0
    for html_file in sorted(dist.rglob("*.html")):
        text = html_file.read_text(encoding="utf-8")
        m = re.search(r"<title>(.*?)</title>", text, re.S)
        title = html.unescape(m.group(1)).strip() if m else site_name
        m = re.search(r'<meta name="description" content="(.*?)">', text, re.S)
        desc = html.unescape(m.group(1)).strip() if m else ""
        rel = html_file.relative_to(dist).as_posix()
        slug = rel[:-len("index.html")].replace("/", "-") if rel.endswith("index.html") else rel[:-5]
        slug = slug.strip("-") or "home"
        out = dist / "og" / f"{slug}.png"
        if render_og(title, desc, out, site_name, url):
            count += 1
    return count


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--dist", default="dist")
    ap.add_argument("--site", default="ToolNest")
    ap.add_argument("--url", default="https://toolsnest.site")
    args = ap.parse_args()
    dist = Path(args.dist).resolve()
    n = build_from_dist(dist, args.site, args.url)
    print(f"生成 {n} 张 OG 图 → {dist / 'og'}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
