# ToolNest

**16 free calculators for freelancers and small teams. No sign-up, no upload, everything runs in your browser.**

Live site: **https://toolsnest.site**

![ToolNest homepage](docs/screenshot-home.png)

[![license](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)
[![build](https://img.shields.io/badge/build-passing-brightgreen.svg)](https://github.com/shuijhu/toolnest/actions)
[![python](https://img.shields.io/badge/python-3.9%2B-blue.svg)](https://www.python.org/)
[![dependencies](https://img.shields.io/badge/runtime_dependencies-zero-brightgreen.svg)]()

---

## Why this repository is public

A calculator site has an obvious trust problem: anyone can publish a formula that looks
reasonable and is quietly wrong. Nobody can tell by looking at a screenshot.

So this repository exists to make the whole thing auditable:

1. **Every formula in this project is in the source.** There is no hidden spreadsheet, no
   server-side calculation, no black box. The JavaScript that computes your result is
   in `static/app.js` and the maths it performs is in `content/tools.py`.
2. **Every worked example was re-verified against the live tool.** All 48 examples
   (16 tools x 3) were checked by driving the real page in a headless browser, injecting
   the example's inputs, and reading the rendered output back. The numbers in the prose
   are the numbers the tool actually produces - not numbers someone typed by hand.
3. **Every claim is sourced.** Articles link to primary sources - the IRS, the BLS,
   GOV.UK, EU regulation, NIST, the IANA registry, the SRE workbook - rather than to
   summaries of those sources.

If a number on the site is wrong, that is a bug in this repository. Open an issue.

## What is in here

### 16 calculators

| Category | Calculators |
|---|---|
| Invoicing & Payments | Invoice Generator |
| Freelance & Pricing | Freelance Rate Calculator |
| Finance | Profit Margin, Break-Even, VAT, Loan Payment |
| Career & Pay | Job Offer Comparison, Payroll, Overtime Pay |
| DevOps & Reliability | SLA Uptime & Error Budget, JSON Formatter & Validator |
| Productivity | Meeting Cost, Word Counter & Text Stats, Time Zone Meeting Planner |
| Quick Math | Percentage Calculator, Metric & Imperial Unit Converter |

All 16 run entirely client-side. There is no account, no server round-trip, and nothing
you type is transmitted anywhere.

### 39 written pieces

15 guides, 8 comparisons and 16 "how it works" pages - one for each calculator,
covering the formula, the assumptions it makes, and the situations where it will
mislead you. Every one carries a byline, published/reviewed dates and a `Sources` block
linking to the primary material behind it.

### The rest of the site

- 8 category pages, each opening with the mistake people actually make in that category
  and the algorithm that avoids it
- A methodology page documenting every formula, test case, rounding rule and edge case
- An editorial policy, a source index, a changelog, and full legal pages
- `sitemap.xml`, `robots.txt`, an RSS feed, and Open Graph images for every page

The site is 78 pages and roughly 131,000 words. Every page carries a byline, a last-reviewed
date and a `Sources` block, and every page links back to this repository - so a reader can
check the formulas instead of trusting them.

The accuracy notes under each calculator are written per tool, not per category: sixteen
calculators get sixteen different notes, because a rounding rule that matters for a loan
payment does not matter for a JSON validator. The eight category pages each open with their
own mistake and their own bridging text, so no two pages read the same.

### The author

ToolNest is written and maintained by **Martin Zhao** (`SITE["author"]` in `build.py`).
The name appears in the `<meta name="author">` tag, in the `Person` node of every
JSON-LD block and in the byline of every article, and it matches the commit metadata on
this repository.

## Repository layout

```
build.py              the generator: one pass over the content tree writes dist/
content/
  tools.py            calculator definitions: fields, defaults, formulas, copy
  tools_extra.py      the second half of the calculator set
  articles.py         guide and comparison definitions
  categories.py       the 8 category pages
  citations.py        the shared pool of primary-source citations
  pages.py            legal and trust pages
  loader.py           reads content/posts/*.md
  posts/*.md          39 articles with YAML front matter
  examples/*.json     48 worked examples, one file per group of 4 tools
static/
  app.js              every calculation happens here
  styles.css
  img/tools/*.png     real screenshots of each calculator
  img/diagrams/*.png  hand-drawn diagrams explaining how a calculation works
tools/
  ogimage.py          generates the Open Graph images
  shoot.py            headless-browser screenshots (Edge/Chrome)
  diagrams.py         draws the explanatory diagrams
  probe.py            drives a live calculator and reads the rendered result
  check_posts.py      content validation
scripts/
  deploy.ps1          Cloudflare Workers deployment
  verify_site.ps1     37 live checks against the deployed site
docs/
  OPERATIONS.zh-CN.md  full operating manual (Chinese)
```

## Build it locally

Requires Python 3.9+ and, for the Open Graph images, Pillow. There are no runtime
dependencies - the site itself is plain HTML, CSS and JavaScript.

```bash
pip install pillow

python build.py            # writes dist/
python build.py --check    # validates the build (JSON-LD, sitemap, ads, links)
python -m http.server 8099 --directory dist
```

Open <http://127.0.0.1:8099/>.

## Verify it

`build.py --check` is the fast gate: it fails on malformed JSON-LD, a missing canonical,
a duplicate `h1`, an orphaned sitemap entry, a missing `ads.txt`, broken internal links,
or a page with no byline and no sources.

`scripts/verify_site.ps1 -Url https://toolsnest.site` is the slow gate: it re-checks the
deployed site over HTTP, including TLS validity, the AdSense script tag, the presence of
real ad-slot IDs, and the structured data on article pages.

The numbers on the site were checked with a third method - `tools/probe.py` drives the
live page in a headless browser, sets the inputs, and reads the result element back out:

```bash
python tools/probe.py https://toolsnest.site/tools/profit-margin-calculator/   --setfile mode=change --sel "#pm-result"
```

## Deploy it

The production site is a Cloudflare Workers static-asset deployment; `dist/` is the
publish directory.

```bash
python build.py
pnpm dlx wrangler deploy
```

`scripts/deploy.ps1` wraps build + deploy and also accepts `-Author`, `-AuthorTitle`,
`-GscToken`, `-GscFile` and `-ConsentFile` so the byline, the Search Console verification
tag, the Search Console verification file and the consent banner can be changed without
editing code.

The byline is already set in `build.py` (`SITE["author"] = "Martin Zhao"`), so a plain
`deploy.ps1` reproduces the live site exactly; the `-Author` flag is only for when it
changes.

### Search Console verification

Two ways, both one command:

```powershell
# HTML tag: paste the token Google gives you
.\scripts\deploy.ps1 -Build -GscToken "AbCdEf123456"

# File: download google1234abcd.html, then point at it
.\scripts\deploy.ps1 -Build -GscFile "C:\Users\you\Downloads\google1234abcd.html"
```

The file variant copies the file into `static/`, which the build publishes verbatim at the
site root, so `https://toolsnest.site/google1234abcd.html` starts working without a code
change.

## Editorial standards

Articles are written against primary sources, not against other blogs. Where a rule
varies by jurisdiction, the page says which one it assumes and what to change if yours
differs. Where a calculator rests on an assumption that is broadly true but not
universally true - an overtime threshold that does not apply to every employee you are
modelling, for example - the assumption is stated on the page so you can overrule it.

Corrections are dated. Every page shows when it was last reviewed.

## Privacy

There is no analytics on this site. The calculators use no cookies and store nothing.
The AdSense script does set advertising cookies, which is why there is a consent
message, and why the advertising disclosure is written out in full rather than hidden.

## License

MIT - see [LICENSE](LICENSE).

The live site is at <https://toolsnest.site>. Issues and corrections are welcome.
