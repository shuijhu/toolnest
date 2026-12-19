---
title: How the Percentage Calculator Handles Every Mode
slug: percentage-calculator-how-it-works
kind: tool
category: quickmath
tools: percentage-calculator
summary: Five tabs, five formulas, two inputs. Here is exactly what each percentage mode computes, where it rounds, and how it behaves at zero.
published: 2026-12-16
updated: 2026-12-16
---
The percentage calculator has five tabs and two input boxes, and each tab is one arithmetic
formula. Nothing is inferred from the labels: Value A and Value B are just numbers, and which one
is the base, which one the rate, and which one the answer changes from tab to tab. That is where
mistakes happen.

The whole tool is about 20 lines of JavaScript: no spreadsheet model, no hidden assumption about
which value is "the" value, and no memory of your last calculation.

## The five modes

| Tab | Value A is | Value B is | Result format | Formula |
|---|---|---|---|---|
| X % of Y | the rate | the amount | number, 2 dp | (B ÷ 100) × A |
| X is what % of Y | the part | the whole | percentage, 2 dp | A ÷ B × 100 |
| % change | the old value | the new value | percentage, 2 dp | (B − A) ÷ A × 100 |
| Discount | the discount rate | the original price | number, 2 dp | B × (1 − A ÷ 100) |
| Increase | the increase rate | the original price | number, 2 dp | B × (1 + A ÷ 100) |

Read the tab labels as sentences. "X % of Y" means X is a rate and Y is an amount. "X is what % of
Y" means X is the part and Y is the whole. "% change" means A happened first and B second. Both
price tabs treat B as the price before the change: a discount of 20 on 200 gives 160, and an
increase of 20 on 200 gives 240.

## The formulas as coded

```
of:     result = (b / 100) * a
is:     result = b ? (a / b) * 100 : 0
change: result = a ? ((b - a) / a) * 100 : 0
disc:   result = b * (1 - a / 100)
inc:    result = b * (1 + a / 100)
```

The two question marks are the entire error handling: a zero in B in "X is what % of Y" returns
0, and a zero in A in "% change" returns 0, instead of dividing by zero. Neither mode tells you it
hit the guard — the result simply reads 0.00%.

## Worked example: the page as it opens

The default state is the "X % of Y" tab with A = 15 and B = 200, and it calculates:

```
result = (200 / 100) * 15 = 30
Result:       30.00
Working:      (200.00 ÷ 100) × 15.00 = 30.00
Decimal form: 30.00
```

The "Decimal form" row is the raw result for every mode, formatted the same way, so a percentage
result appears there as a bare number — 30.00, with no percent sign.

## One input pair, five answers

Same page, same two boxes, different tabs:

| Mode | A | B | Result | Working shown |
|---|---|---|---|---|
| X % of Y | 15 | 200 | 30.00 | (200.00 ÷ 100) × 15.00 = 30.00 |
| X is what % of Y | 60 | 200 | 30.00% | 60.00 ÷ 200.00 × 100 = 30.00% |
| % change | 200 | 150 | -25.00% | (150.00 − 200.00) ÷ 200.00 × 100 = -25.00% |
| Discount | 20 | 200 | 160.00 | 200.00 × (1 − 20.00 ÷ 100) = 160.00 |
| Increase | 20 | 200 | 240.00 | 200.00 × (1 + 20.00 ÷ 100) = 240.00 |

One formatting quirk: in the "X is what % of Y" tab the small caption under the big number still
reads "of the value", the same caption the first tab uses, even though this result is a
percentage. Read the number, not the caption.

## Percentage points versus percent change

These are the two most commonly confused numbers in commercial work. The calculator answers both —
one per tab.

A conversion rate that moves from 40% to 45% has gone up by 5 percentage points. The "% change"
tab, with A = 40 and B = 45, reports 12.50%:

```
(45 − 40) ÷ 40 × 100 = 5 ÷ 40 × 100 = 12.50%
```

Both statements are true and answer different questions. "Five points" describes the size of the
move in rate terms; "12.5%" describes it relative to the old rate. The base changes the answer:
reverse the move, from 45% to 40%, and the "% change" tab gives −11.11%, because five points is
now measured against a larger base.

The practical rule: use points when you are quoting a rate on an invoice, a fee schedule, or a
SLA; use percent change when you are comparing two periods of the same metric, like revenue
year-on-year. The [VAT invoice guide](/guides/vat-invoice-guide/) covers the first case in more
detail, and the [profit margin calculator](/tools/profit-margin-calculator/) is the tool for the
second, since margin changes are usually reported as points.

## Moving up and moving down are not symmetric

A 20% discount on 200 gives 160.00. A 20% increase on that 160 gives 192.00, not 200.00. The
tool shows this faithfully, and it is worth showing a client why:

```
200.00 − 20%  = 160.00
160.00 + 20%  = 192.00      (a net loss of 8.00, or 4.00%)
200.00 + 20%  = 240.00
240.00 − 20%  = 192.00      (the same 192.00)
```

Going down 20% and up 20% lands 4% below the start; the reverse route lands there too, because
both subtract a percentage of a different base. To recover 200 from 160 you need a 25% increase,
not 20%: the "% change" tab with A = 160 and B = 200 gives 25.00%.

## The VAT direction problem

One sentence on the tool's own explanatory text deserves a correction, because it is quoted often.
The page says that to move down by a percentage you divide, offering $100 ÷ 1.2 = $83.33 as an
example. That division answers a different question: the price before a 20% increase, or the net
value inside a VAT-inclusive price. A 20% drop from $100 is $80.00, which is what the Discount tab
returns.

The division is useful for tax work, because prices are quoted VAT-inclusive or VAT-exclusive
and the two directions give different numbers for the same deal. The GOV.UK VAT overview sets
out a standard UK rate of 20%, and Your Europe's guide to VAT rates across the EU shows the rate
itself changes from country to country. At 20%:

| Direction | Inputs | Result |
|---|---|---|
| Net £100, add 20% VAT (Increase) | A = 20, B = 100 | 120.00 |
| Gross £120, strip VAT out (divide by 1.2) | not in the tool | 100.00 |
| Gross £120, take 20% off (Discount) | A = 20, B = 120 | 96.00 — the wrong answer for this job |

The last row is the trap: a discount is not a VAT extraction. Use the
[VAT calculator](/tools/vat-calculator/) to take a tax out of a gross figure. Rates change and
differ between jurisdictions, so check the current figure for your country and your accountant's
reading of it before you put it in a quote.

The same tool handles the percentage rules inside tax planning. The IRS's estimated-tax guidance
sets a safe harbour at 90% of the tax due for the year: if you expect to owe $5,000, paying
$4,500 avoids the underpayment penalty. The "X % of Y" tab does that multiplication — A = 90,
B = 5,000 gives 4,500.00 — but it cannot tell you whether the threshold applies to you.

## Rounding and precision

All arithmetic runs on full double-precision numbers, and rounding happens once, at display time.

- The "of", "Discount" and "Increase" results use two decimal places with thousands separators,
  so 1,234.567 shows as 1,234.57.
- The two percentage modes use `toFixed(2)` with no thousands separator, so 1,234.56% prints as
  1234.56% — no comma. It is the same value, formatted by a different helper.
- The "Decimal form" row always uses the two-decimal, comma-separated formatter.
- If a result is not a finite number, the formatter prints an em dash instead of a number.

Because only the display is rounded, a discounted price of 15.992 prints as 15.99. Subtract that
from 19.99 and the saving looks like 4.00, while the true saving is 3.998. Quote the final price,
not the difference of two rounded numbers.

## Worked example: the edge cases

| Input | Result | Why |
|---|---|---|
| B = 0 in "X is what % of Y" | 0.00% | The guard returns 0; the working line still prints the division |
| A = 0 in "% change" | 0.00% | The guard returns 0; the working line still prints the division |
| Discount of 120 on a price of 200 | -40.00 | Nothing clamps the rate; a discount above 100% gives a negative price |
| Increase of −20 on a price of 200 | 160.00 | A negative rate is arithmetically a discount |
| A = 0.1, B = 0.3 in "X % of Y" | 0.00 | The true value is 0.0003, which collapses at two decimal places |
| A = 1e308, B = 1e308 in "X % of Y" | — | The product overflows to infinity; the formatter prints an em dash |
| An empty input box | treated as 0 | `parseFloat("")` is not a number, so the reader falls back to 0 |

## What this tool does not cover

- **No compounding.** One rate applies to one base; twelve monthly increases are done one at a
  time.
- **No continuous percentage.** There is no exponential or logarithmic form for a rate that
  applies every instant.
- **No margin or markup.** Those live in the [profit margin calculator](/tools/profit-margin-calculator/)
  and the [markup versus margin guide](/guides/markup-vs-margin-guide/): the two divide by
  different bases.
- **No unit-aware arithmetic.** A and B are bare numbers, so mixing dollars and hours is
  something you have to catch yourself.
- **No rounding control.** Two decimal places is fixed; there is no way to ask for a whole-unit
  figure.
- **No currency handling.** No exchange rate is applied, and minor units are ignored.

:::faq
Q: Which tab do I use for a 15% tip on an $80 bill?
A: "X % of Y" with A = 15 and B = 80 gives 12.00. Add it to 80. The Discount tab is wrong here:
a 15% discount on 80 gives 68.00, not 92.00.
Q: Why does the "% change" tab give a different answer to "how many points did it move"?
A: Because the two use different bases. From 40% to 45% is 5 points, and against the old value
of 40 the same move is 12.50%.
Q: What happens if I divide by zero?
A: Two modes guard it and return 0.00% — "X is what % of Y" with B = 0, and "% change" with A = 0.
No error is raised, and the working line still shows the division.
Q: Can I get the price back from a discounted price?
A: Not directly. Use the "Increase" tab with the recovery rate: a 25% increase on 160 gives
200.00, because 160 ÷ 0.8 = 200 is the same thing.
Q: Does it handle VAT-inclusive prices?
A: The arithmetic you need is there — a gross £120 at 20% is £100 of net value — but the tool
does not know about VAT rates, so use the [VAT calculator](/tools/vat-calculator/) for that.
:::

:::sources
- [GOV.UK — VAT (tax overview)](https://www.gov.uk/browse/tax/vat)
- [Your Europe — VAT rates across the EU](https://europa.eu/youreurope/business/taxation/vat/index_en.htm)
- [IRS — Estimated taxes for self-employed](https://www.irs.gov/businesses/small-businesses-self-employed/estimated-taxes)
:::
