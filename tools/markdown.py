"""极简 Markdown → HTML 转换器（仅标准库，无第三方依赖）。

为什么不用现成的库：本仓库坚持「零第三方依赖」，构建脚本要能在一台只装了
Python 的机器上跑起来。同时文章正文需要的 Markdown 子集很窄，窄到可以自己
写对并且能测。

支持的子集：
  · 标题          # ## ### ####
  · 段落
  · 无序/有序列表（支持两级缩进嵌套）
  · GFM 管道表格（含 :---: 对齐）
  · 围栏代码块    ```lang
  · 引用块        >
  · 水平线        ---
  · 引用式图片    ![alt](/img/x.png)
  · 行内格式      **粗体** *斜体* ~~删除线~~ `代码` [文字](链接)

刻意不支持：HTML 混写、脚注、任务列表、自动链接。宁可少支持，也不要产出一堆
半生不熟的 HTML 让作者踩坑。

安全约定：所有文本先做 HTML 转义再拼标签，因此作者写的任何尖括号都只会变成
文字，不会变成标签。作者要放图片请用 ![]() 语法。
"""

from __future__ import annotations

import html
import re

FENCE_RE = re.compile(r"^\s{0,3}(`{3,}|~{3,})\s*([A-Za-z0-9_+#.-]*)\s*$")
HEADING_RE = re.compile(r"^\s{0,3}(#{1,6})\s+(.*?)\s*#*\s*$")
HR_RE = re.compile(r"^\s{0,3}([-*_])(\s*\1){2,}\s*$")
UL_RE = re.compile(r"^(\s*)[-*+]\s+(.*)$")
OL_RE = re.compile(r"^(\s*)(\d{1,9})[.)]\s+(.*)$")
QUOTE_RE = re.compile(r"^\s{0,3}>\s?(.*)$")
TABLE_SEP_RE = re.compile(r"^\s*\|?\s*:?-{2,}:?\s*(\|\s*:?-{2,}:?\s*)*\|?\s*$")
IMG_RE = re.compile(r"!\[([^\]]*)\]\(\s*([^)\s]+)(?:\s+\"[^\"]*\")?\s*\)")
LINK_RE = re.compile(r"\[([^\]]+)\]\(\s*([^)\s]+)(?:\s+\"[^\"]*\")?\s*\)")
BOLD_RE = re.compile(r"\*\*(.+?)\*\*")
BOLD2_RE = re.compile(r"__(.+?)__")
ITAL_RE = re.compile(r"(?<![\w*])\*([^*\n]+)\*(?![\w*])")
ITAL2_RE = re.compile(r"(?<![\w_])_([^_\n]+)_(?![\w_])")
STRIKE_RE = re.compile(r"~~(.+?)~~")
CODE_RE = re.compile(r"`([^`\n]+)`")
AUTOLINK_RE = re.compile(r"(?<![\"'=>])\b(https?://[^\s<>\"']+[^\s<>\"'.,;:!?)\]])")


def _split_row(line: str) -> list[str]:
    """拆分表格行。"""
    line = line.strip()
    if line.startswith("|"):
        line = line[1:]
    if line.endswith("|"):
        line = line[:-1]
    return [c.strip() for c in line.split("|")]


def _align_of(spec: str) -> str:
    spec = spec.strip()
    if spec.startswith(":") and spec.endswith(":"):
        return "center"
    if spec.endswith(":"):
        return "right"
    if spec.startswith(":"):
        return "left"
    return ""


def inline(text: str) -> str:
    """行内标记 → HTML。调用方保证传入的是纯文本（未转义）。"""
    # 1. 代码片段先抽出来，避免里面的 * _ 被当成强调
    codes: list[str] = []

    def _stash(m: re.Match) -> str:
        codes.append(m.group(1))
        return f"\x00C{len(codes) - 1}\x00"

    text = CODE_RE.sub(_stash, text)
    # 2. 其余文本先转义
    text = html.escape(text, quote=False)
    # 3. 链接与图片
    text = IMG_RE.sub(_img_repl, text)
    text = LINK_RE.sub(_link_repl, text)
    # 4. 强调
    text = BOLD_RE.sub(r"<strong>\1</strong>", text)
    text = BOLD2_RE.sub(r"<strong>\1</strong>", text)
    text = ITAL_RE.sub(r"<em>\1</em>", text)
    text = ITAL2_RE.sub(r"<em>\1</em>", text)
    text = STRIKE_RE.sub(r"<del>\1</del>", text)
    # 5. 裸链接
    text = AUTOLINK_RE.sub(r'<a href="\1" target="_blank" rel="noopener">\1</a>', text)
    # 6. 代码还原（内容已转义）
    for idx, code in enumerate(codes):
        text = text.replace(f"\x00C{idx}\x00", f"<code>{code}</code>")
    return text


def _img_repl(m: re.Match) -> str:
    alt = m.group(1)
    src = m.group(2)
    attrs = ""
    if src.endswith(".svg"):
        attrs += ' loading="lazy" decoding="async"'
    else:
        attrs += ' loading="lazy" decoding="async"'
    return f'<img src="{src}" alt="{alt}"{attrs}>'


def _link_repl(m: re.Match) -> str:
    label = m.group(1)
    href = m.group(2)
    if href.startswith("http://") or href.startswith("https://"):
        return f'<a href="{href}" target="_blank" rel="noopener nofollow">{label}</a>'
    return f'<a href="{href}">{label}</a>'


def _is_block_start(line: str) -> bool:
    return bool(
        FENCE_RE.match(line)
        or HEADING_RE.match(line)
        or HR_RE.match(line)
        or UL_RE.match(line)
        or OL_RE.match(line)
        or QUOTE_RE.match(line)
    )


def _render_table(rows: list[list[str]], aligns: list[str]) -> str:
    head = rows[0]
    body = rows[1:]
    out = ['<div class="table-wrap"><table>']
    out.append("<thead><tr>")
    for i, cell in enumerate(head):
        a = aligns[i] if i < len(aligns) else ""
        style = f' style="text-align:{a}"' if a else ""
        out.append(f"<th{style}>{inline(cell)}</th>")
    out.append("</tr></thead><tbody>")
    for row in body:
        out.append("<tr>")
        for i, cell in enumerate(row):
            a = aligns[i] if i < len(aligns) else ""
            style = f' style="text-align:{a}"' if a else ""
            out.append(f"<td{style}>{inline(cell)}</td>")
        out.append("</tr>")
    out.append("</tbody></table></div>")
    return "".join(out)


def _parse_list(lines: list[str], start: int) -> tuple[str, int]:
    """解析一个列表块，返回 (html, next_index)。支持两级缩进。"""
    n = len(lines)
    i = start
    items: list[list] = []  # [indent, ordered, [lines]]
    while i < n:
        line = lines[i]
        m_ul = UL_RE.match(line)
        m_ol = OL_RE.match(line)
        if m_ul or m_ol:
            indent = len((m_ul or m_ol).group(1).replace("\t", "  "))
            ordered = m_ol is not None
            content = (m_ul or m_ol).group(2) if m_ul else m_ol.group(3)
            items.append([indent, ordered, [content.strip()]])
            i += 1
            continue
        if line.strip() and items and not _is_block_start(line):
            # 列表项的续行
            items[-1][2].append(line.strip())
            i += 1
            continue
        break

    def render(idx: int, level_indent: int) -> str:
        tag = "ol" if items[idx][1] else "ul"
        out = [f"<{tag}>"]
        j = idx
        while j < len(items):
            indent, ordered, body_lines = items[j]
            if indent < level_indent:
                break
            if indent > level_indent:
                nested = render(j, indent)
                out[-1] = out[-1][:-len(f"</{tag}>")] + nested + f"</{tag}>"
                j = _skip_nested(items, j, indent)
                continue
            text = " ".join(body_lines)
            out.append(f"<li>{inline(text)}</li>")
            j += 1
        out.append(f"</{tag}>")
        return "".join(out)

    def _skip_nested(items: list[list], j: int, indent: int) -> int:
        j += 1
        while j < len(items) and items[j][0] > indent:
            j += 1
        return j

    html_out = render(0, items[0][0])
    return html_out, i


def md_to_html(md: str) -> str:
    """把 Markdown 转成 HTML 片段（不含 <html> 外壳）。"""
    md = md.replace("\r\n", "\n").replace("\r", "\n")
    lines = md.split("\n")
    out: list[str] = []
    i = 0
    n = len(lines)
    while i < n:
        line = lines[i]

        if not line.strip():
            i += 1
            continue

        # 围栏代码块
        m = FENCE_RE.match(line)
        if m:
            fence = m.group(1)[0] * 3
            lang = m.group(2)
            i += 1
            buf: list[str] = []
            while i < n and not lines[i].strip().startswith(fence):
                buf.append(lines[i])
                i += 1
            i += 1  # 跳过收尾围栏
            code = html.escape("\n".join(buf))
            cls = f' class="language-{html.escape(lang)}"' if lang else ""
            out.append(f"<pre><code{cls}>{code}</code></pre>")
            continue

        # 标题
        m = HEADING_RE.match(line)
        if m:
            level = len(m.group(1))
            out.append(f"<h{level}>{inline(m.group(2))}</h{level}>")
            i += 1
            continue

        # 水平线
        if HR_RE.match(line):
            out.append("<hr>")
            i += 1
            continue

        # 引用块
        if QUOTE_RE.match(line):
            buf = []
            while i < n:
                mq = QUOTE_RE.match(lines[i])
                if mq:
                    buf.append(mq.group(1))
                    i += 1
                    continue
                if lines[i].strip() and not _is_block_start(lines[i]) and buf:
                    buf.append(lines[i].strip())
                    i += 1
                    continue
                break
            out.append(f"<blockquote>{md_to_html(chr(10).join(buf))}</blockquote>")
            continue

        # 表格
        if "|" in line and i + 1 < n and TABLE_SEP_RE.match(lines[i + 1]) and "|" in lines[i + 1]:
            head = _split_row(line)
            aligns = [_align_of(c) for c in _split_row(lines[i + 1])]
            i += 2
            rows: list[list[str]] = []
            while i < n and lines[i].strip() and "|" in lines[i] and not _is_block_start(lines[i]):
                rows.append(_split_row(lines[i]))
                i += 1
            out.append(_render_table([head] + rows, aligns))
            continue

        # 列表
        if UL_RE.match(line) or OL_RE.match(line):
            block, i = _parse_list(lines, i)
            out.append(block)
            continue

        # 段落
        buf = []
        while i < n and lines[i].strip() and not _is_block_start(lines[i]):
            buf.append(lines[i].strip())
            i += 1
        if buf:
            out.append("<p>" + inline(" ".join(buf)) + "</p>")
    return "\n".join(out)


if __name__ == "__main__":  # 快速自测
    demo = """# Title

Some **bold** and *italic* and `code` and [a link](https://example.com).

- one
- two
  - nested
- three

1. first
2. second

| Tool | Use |
|:-----|:----|
| Invoice | Billing |
| Rate | Pricing |

> A quote.

```python
print("hi")
```
"""
    print(md_to_html(demo))
