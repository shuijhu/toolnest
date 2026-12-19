---
title: How the Break-Even Calculator Splits Fixed Costs
slug: break-even-calculator-how-it-works
kind: tool
category: finance
tools: break-even-calculator
summary: The break-even tool divides fixed costs by contribution per unit, rounds the answer up, and floors at zero when contribution is zero or negative.
published: 2026-12-16
updated: 2026-12-16
---
The Break-Even Calculator answers one question: how many units sold, or how many billable
hours, cover your fixed costs in a month. It gets there by splitting every sale into a
contribution — the price minus the variable cost of delivering it — and then dividing the
fixed costs by that contribution. This page shows the exact formula the tool runs, the
rounding it applies, and the four inputs where its answer is technically true but
practically misleading.

## The two modes are two different models

The Mode switch has two settings, and they are not the same calculation with different
labels.

In **Products (units sold)** mode you supply three numbers: selling price per unit,
variable cost per unit, and units sold per month. Contribution is price minus variable
cost.

In **Services (billable hours)** mode you supply an hourly rate and billable hours per
month. The code sets the variable cost to zero in this mode, so contribution per hour
equals the rate and the contribution margin ratio always prints 100.0%. That is correct
for pure advice work with no direct cost. It is wrong if a subcontractor, a per-project
licence or a job-hosting fee scales with the hours you deliver: those costs are variable,
and leaving them out understates the break-even hours.

Because variable cost is hard-coded to zero in hours mode, the tool cannot tell you the
true hourly break-even if you carry direct costs. Work out your real cost per billable
hour first, then use products mode with the hour as the unit.

## The formula the tool runs

```
contribution per unit = price − variable cost
break-even quantity   = fixed costs ÷ contribution        (0 when contribution ≤ 0)
break-even revenue    = break-even quantity × price
revenue at volume     = volume × price
profit at volume      = revenue − fixed costs − (volume × variable cost)
headroom              = (volume − break-even) ÷ break-even × 100
margin of safety      = (volume − break-even) ÷ volume × 100
contribution ratio    = contribution ÷ price × 100
```

Two of those lines matter most. Headroom is measured against the break-even base: it
tells you how far above break-even your current volume sits. Margin of safety is
measured against your volume instead: it is the percentage drop in sales you could
survive before losing money. When volume is below break-even both numbers go negative,
which is how you spot an underwater month.

## Worked example 1 — a product line

Inputs: fixed costs $4,000 per month, selling price $99 per unit, variable cost $39 per
unit, 60 units sold per month.

| Tool output | Value |
|---|---|
| Break-even volume | 67 units / month |
| Break-even revenue | $6,600.00 |
| Contribution per unit | $60.00 |
| Contribution margin ratio | 60.6% |
| Revenue at current volume | $5,940.00 |
| Profit at current volume | $-400.00 |
| Headroom | -10% |
| Margin of safety | -11% |

```
contribution       = 99 − 39                 = $60.00
break-even         = 4,000 ÷ 60 = 66.67      →  67 units (rounded up)
break-even revenue = 66.67 × 99              = $6,600.00
profit at 60 units = (60 × 60) − 4,000       = −$400.00
```

Sixty units a month leaves the business $400 short of covering the month. Each unit
beyond 66.67 adds $60 toward the gap, so the shortfall is about 6.7 more units a month.

Watch the two money figures. The tool prints 67 units and $6,600.00 of break-even
revenue, but 67 × $99 is $6,633. That is not a bug. The volume is rounded up for
display because you cannot sell two thirds of a unit, while the revenue is computed from
the exact 66.67 quantity. Use the volume when you are setting a units target and the
revenue when you are setting a revenue target.

## Worked example 2 — a services business

Inputs: fixed costs $4,000 per month, hourly rate $80, 100 billable hours per month.

| Tool output | Value |
|---|---|
| Break-even volume | 50 hours / month |
| Break-even revenue | $4,000.00 |
| Contribution per hour | $80.00 |
| Contribution margin ratio | 100.0% |
| Revenue at current volume | $8,000.00 |
| Profit at current volume | $4,000.00 |
| Headroom | 100% |
| Margin of safety | 50% |

Fifty hours a month covers the fixed costs exactly. The 100.0% contribution ratio and the
100% headroom are artifacts of hours mode: with variable cost set to zero, contribution
always equals the rate, and headroom collapses to (volume − fixed ÷ rate) ÷ (fixed ÷
rate).

## Edge cases: the floor hides the answer

The code sets the break-even quantity to zero whenever contribution is zero or negative,
instead of dividing by zero. That guard keeps the page from printing infinity, but it
turns "no break-even exists" into "0 units", which reads like good news. Check the
contribution line first, every time.

| Input | What the tool prints | Why it misleads |
|---|---|---|
| Price $50, variable $50, fixed $2,000, 40 units | Break-even 0 units, revenue $0.00, margin of safety 100% | Contribution is $0.00, so every sale adds nothing; profit still reads $-2,000.00 |
| Price $45, variable $60, fixed $1,500, 20 units | Break-even 0 units, contribution $-15.00, ratio -33.3% | Each sale makes the loss bigger; profit reads $-1,800.00 |
| Fixed costs $0 | Break-even 0 units, headroom 0% | The headroom formula is skipped when break-even is zero, so 0% means "no base to measure", not "no headroom" |
| Fixed costs -$500 | Break-even -8 units, revenue $-825.00 | Negative fixed costs pass straight through; a negative break-even means the input is a credit, not a cost |

In the first two rows the business loses money at every volume it can reach, yet the tool
reports a break-even of zero units and a margin of safety of 100%. That 100% is
arithmetic from the guard, not a cushion.

The rounding boundary is worth one more look. With a $50 contribution, fixed costs of
$3,960 give exactly 80.0 units, so the tool prints 80. Fixed costs of $3,970 give 79.4,
which also prints as 80, because the quantity is always rounded up. Fixed costs of $4,010
give 80.2, and the tool prints 81 — correctly, because 80 units at a $50 contribution
covers $4,000 and leaves $10 of the $4,010 unpaid.

## Rounding and precision

- All arithmetic runs at full double precision. Rounding happens only when a value is
  printed, never inside the calculation.
- The break-even volume is rounded up to whole units with a ceiling, because a partial
  unit cannot be sold. Every other figure on the page derives from the unrounded
  quantity.
- Currency prints with two decimals and a leading dollar sign. Negative amounts print as
  $-400.00, with the sign after the symbol, so a spreadsheet formula expecting -$400.00
  needs adjusting.
- Headroom and margin of safety print as whole percentages: a real 12.5% margin of safety
  shows as 13%, and -10.4% shows as -10%.
- The contribution margin ratio keeps one decimal.
- There is no second rounding pass. A break-even that lands on exactly 80.0 stays 80
  rather than drifting to 80.000001.

## What this tool does not cover

- **One product line only.** A single price and a single variable cost. Mixed products
  need a weighted average contribution, which you must build yourself; the
  [profit margin calculator](/tools/profit-margin-calculator/) handles the price side of
  that.
- **No tax.** The break-even point is pre-tax. Income tax and self-employment tax both
  sit on the profit above break-even, so the real break-even is higher. See
  [self-employment tax and quarterly estimates](/guides/self-employment-tax-guide/).
- **No seasonal demand.** It assumes the same volume every month. For a seasonal business,
  run it twelve times and treat the worst month as the target.
- **No capacity ceiling.** It will tell you to sell 400 units a month when you can deliver
  120.
- **No step costs.** A cost that starts at a threshold — a second contractor, a second
  office — breaks the straight-line model.
- **No cash timing.** Break-even is a profit-and-loss line, not a cash plan. The months
  before you reach it still need financing, and payment terms decide how much; the
  [payment terms guide](/guides/invoice-payment-terms-guide/) does that arithmetic.

Two references matter more than they look. The IRS page on deducting business expenses
is the authority on which costs you can deduct at all, and a cost you cannot deduct does
not belong in your fixed-cost line. The IRS recordkeeping page sets out how long you must
keep the receipts and invoices behind that split, which is the same evidence habit the
SBA business guide asks you to have before you commit to fixed costs. If your fixed-cost
line cannot be evidenced from records, treat it as an estimate and rerun the calculator
with a range.

## How to read a result you can act on

A break-even number is only useful with two anchors: the capacity you can actually
deliver, and the cash you can survive on until you get there. Check the first before you
celebrate the second. A break-even of 67 units a month means nothing if your order book
supports 40, and it is a financing problem rather than a pricing problem if you cannot
fund the fixed costs for the months before you reach it. The
[freelance rate calculator](/tools/freelance-rate-calculator/) is the next step if the
answer is that your price is too low for the volume you can actually win.

:::faq
Q: Why does the break-even revenue not equal the break-even volume times the price?
A: Because the revenue is computed from the exact, unrounded break-even quantity while the
volume is rounded up. In the example above, 67 × $99 is $6,633 but the tool shows
$6,600.00, the exact revenue at which the business breaks even.
Q: What does it mean when the break-even quantity shows 0 units?
A: It means contribution per unit is zero or negative, and the tool's floor replaced an
undefined result with zero. Check the contribution line: at $0.00 contribution no volume
can cover the fixed costs, and below zero every sale increases the loss.
Q: Why is the contribution margin ratio always 100% in hours mode?
A: Hours mode sets the variable cost to zero, so contribution equals the hourly rate and
the ratio is always 100.0%. If you carry direct costs per hour, enter them in products
mode instead.
Q: Should my own salary be in the fixed costs?
A: If you pay yourself a fixed monthly amount regardless of the hours worked, yes, it is a
fixed cost of the business. If you are paid by the hour, it is a variable cost, and the
freelance rate calculator is the right tool for setting it.
Q: How accurate is the answer when prices change?
A: Break-even is a single-price calculation. A price cut changes the contribution, not
just the revenue: at $89.10 instead of $99 with $39 of variable cost, contribution falls
to $50.10 and break-even rises to 80 units.
:::

:::sources
- [IRS — Deducting business expenses](https://www.irs.gov/businesses/small-businesses-self-employed/deducting-business-expenses)
- [IRS — Recordkeeping requirements for business](https://www.irs.gov/businesses/small-businesses-self-employed/recordkeeping)
- [U.S. Small Business Administration — Business Guide](https://www.sba.gov/business-guide)
:::
