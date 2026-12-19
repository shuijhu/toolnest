# Contributing

Issues and pull requests are welcome. Corrections to a number, a formula or a citation
are the most valuable contributions - they are what keeps the site auditable.

## Getting set up

```bash
pip install pillow
python build.py --check
```

## Ground rules

1. **Never publish a number you have not run.** Every worked example must come from
   actually running the tool. `tools/probe.py` drives the live page and prints the
   rendered result; use it.
2. **Cite primary sources.** Link to the IRS, a statute, a published standard, an RFC.
   Not to a blog that links to the IRS.
3. **State your assumptions.** If a calculator rests on an assumption that holds for some
   people and not others, the page must say so.
4. **Say when the tool is the wrong tool.** Every calculator page has a
   "when not to use this" section. Keep it honest.
5. **One `h1` per page, and a canonical.** `python build.py --check` enforces both.

## Adding an article

Drop a Markdown file in `content/posts/` with YAML front matter:

```yaml
---
slug: my-guide
title: A specific, honest title under 65 characters
summary: One sentence that says what the reader will be able to do.
category: freelance
reading_time: 9 min
published: 2026-01-01
updated: 2026-01-01
tools: [freelance-rate-calculator]
---
```

Then write the body in Markdown. The generator handles headings, lists, tables, code
blocks and callouts, and adds the byline, the `Sources` block and the Article JSON-LD.

## Adding a calculator

Add the definition to `content/tools.py` (or `content/tools_extra.py`): fields, default
values, the calculation, the explanatory copy, and the FAQ. The generator derives the
form, the results table, the Open Graph image and the structured data.

## Before you push

```bash
python build.py --check
```

If you changed anything about deployment or live markup, also run
`scripts/verify_site.ps1 -Url https://toolsnest.site` after deploying.
