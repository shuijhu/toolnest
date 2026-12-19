---
title: How the Freelance Rate Calculator Builds a Rate
slug: freelance-rate-calculator-how-it-works
kind: tool
category: freelance
tools: freelance-rate-calculator
summary: Every step the freelance rate calculator takes: income plus costs, grossed up for tax and profit, divided by billable hours - with the rounding rules.
published: 2026-12-16
updated: 2026-12-16
---
The [freelance rate calculator](/tools/freelance-rate-calculator/) answers one question backwards: what must you bill per hour to finish the year with the income you want? It starts from a take-home target, adds your business costs, grosses the total up for tax and again for profit, then divides by the hours you can actually bill. The number worth quoting is not the hourly rate but the effective rate, because it divides the same revenue by every hour you work, billed or not.

Here is every formula the calculator applies, in order, including the rounding and the guards on edge cases.

## The formulas, in order

```
after_tax  = (target_income + annual_costs) / max(0.01, 1 - tax_rate)
revenue    = after_tax / max(0.01, 1 - profit_margin)

billable_hours = billable_hours_per_week x working_weeks
total_hours    = (billable_hours_per_week + non_billable_hours_per_week) x working_weeks

hourly_rate    = revenue / billable_hours
effective_rate = revenue / total_hours
day_rate_8h    = hourly_rate x 8
```

Three things in that block are worth reading twice.

**Costs are grossed up too.** The first line adds business costs to your take-home target *before* the tax gross-up, so costs carry the same blended tax load as the target income. On the default scenario that is $2,571.43 of the $28,285.71 tax total, which is $6,000 x 0.30 / 0.70. The calculator applies one rate to every cost and does not model whether a given expense is deductible, or over which period.

**Profit is reserved after tax.** The second line divides by `1 - profit_margin`, not by the markup. A 20% profit margin on revenue of $117,857 is $23,571 of reserved profit, which is what the calculator shows on the "Profit margin reserved" row of its breakdown table.

**Two different hours.** `billable_hours` divides the revenue into the rate you can put on an invoice. `total_hours` includes the admin, sales and downtime, and produces the effective rate.

### The worksheet behind the headline number

The breakdown table under the results is a two-term worksheet, worth reading as a statement rather than a list of outputs.

- Term one, the after-tax requirement: target take-home + business costs + tax loaded on top. This is what the business must earn before any profit is taken.
- Term two, the profit reserve: revenue minus the after-tax requirement. This is what the business keeps.

The rows above the hours reconcile against each other: target plus costs plus tax loaded gives the after-tax requirement, and adding the profit reserve gives the annual revenue figure, which is the number of invoices you have to send.

## The seven inputs

| Input | Unit | Default | What you get wrong if you misread it |
|---|---|---|---|
| Target annual take-home income | currency / year | 60,000 | If this is a pre-tax number, every later figure is too high |
| Annual business costs | currency / year | 6,000 | Software, insurance, accountant, equipment you pay for yourself |
| Tax + social security | percent | 30 | One blended rate, not a bracket; see the limits below |
| Target profit margin | percent | 20 | Applied to revenue, not to cost |
| Working weeks per year | weeks | 46 | Holidays, sick days and quiet weeks come out of this number |
| Billable hours per week | hours | 25 | The single most consequential input in the tool |
| Non-billable hours per week | hours | 15 | Admin, invoicing, sales, learning, downtime |

Billable hours deserve the most attention: everything downstream is proportional to it. The calculator's default of 25 billable hours out of 40 working hours is a planning assumption, not a fact about you. Put your own average for the last twelve months into the field, not your best month; if you have no records yet, track them for a quarter before you set a rate.

The tax field is a single percentage that you set. The IRS publishes self-employment tax separately from income tax, with its own base and rate, and estimated payments are expected during the year rather than at year end. The calculator reproduces neither bracket, so treat the field as a planning estimate and check the real figure against the sources listed at the end.

## Worked example: the default scenario

Inputs: target $60,000, costs $6,000, tax 30%, profit margin 20%, 46 weeks, 25 billable hours and 15 non-billable hours a week.

| Step | Calculation | Result |
|---|---|---|
| After-tax requirement | (60,000 + 6,000) / 0.70 | 94,285.71 |
| Revenue required | 94,285.71 / 0.80 | 117,857.14 |
| Tax loaded on top | 94,285.71 - 60,000 - 6,000 | 28,285.71 |
| Profit reserved | 117,857.14 - 94,285.71 | 23,571.43 |
| Billable hours per year | 25 x 46 | 1,150 h |
| Total working hours per year | 40 x 46 | 1,840 h |
| Required hourly rate | 117,857.14 / 1,150 | 102.48 |
| Effective hourly rate | 117,857.14 / 1,840 | 64.05 |
| Required day rate (8 h) | 102.484471 x 8 | 819.88 |

Two results matter. The required rate is $102.48 an hour, and your effective rate over the whole year is $64.05 an hour. The $38.43 difference is the price of your own admin time, and it is invisible on an invoice.

Now change one input: billable hours drop from 25 to 20 a week, with the same 15 non-billable hours. Billable hours become 920, so the required rate rises to $128.11 and the day rate to $1,024.84. The effective rate does not move at all, because the total is still 40 hours a week. Twenty-five percent fewer billable hours means twenty-five percent more per hour.

## Worked example: the edge cases

**A tax rate of 100%.** The divisor `1 - tax_rate` becomes zero, so the calculator applies the floor `max(0.01, ...)` and divides by 0.01 instead. With the default inputs this produces an after-tax requirement of $6,600,000, revenue of $8,250,000 and an hourly rate of $7,173.91. The number is nonsense, but it is nonsense rather than `Infinity` or `NaN`. The guard exists so the page keeps working while you type; do not read a clamped result as a rate.

**Billable hours set to zero.** Here the guard is a different one: the code tests the divisor before dividing, so the required hourly rate and the day rate both display $0.00 while the effective rate still computes as $170.81 against the 690 total hours. The browser blocks zero in that field, but the arithmetic guard protects the display.

Both cases show the same principle: the calculator never crashes and never prints `NaN`, but it never tells you the input was impossible. The checking is yours.

## Rounding and precision

All currency output uses exactly two decimal places with thousands separators. Hours are printed with no decimals, so 1,150 h and 1,840 h. Every division runs on the unrounded values and the rounding happens at the point of display, which has one consequence worth knowing: the day rate is 102.484471 x 8 = $819.88, not 102.48 x 8 = $819.84. The four-cent gap is why you should quote the day rate the calculator prints rather than multiplying the hourly figure you can read.

The same rule applies to the worksheet rows. Target plus costs plus tax loaded equals $94,285.71, and adding the profit reserve of $23,571.43 gives the $117,857.14 revenue figure, all computed from the same underlying floats. Retyping the rounded numbers into a spreadsheet gives small differences at the margin; compare at the dollar level, not the cent.

## What this tool does not cover

- **No tax jurisdiction.** There is no country or region selector, no brackets, no credits and no thresholds. The tax field is one blended percentage you choose.
- **No withholding.** If a client withholds tax at source, the calculator has no way to model the reduced payment you receive.
- **No benefits or pension modelling.** No health cover, no retirement contribution, no paid leave and no accrued holiday are priced in. Business costs are a single flat annual number.
- **No depreciation.** A $3,000 laptop bought this year is treated exactly like $3,000 of subscriptions. Which costs are deductible, and over what period, depends on tax rules you must check locally.
- **No quarterly cash timing.** The tool works in annual figures only, so it says nothing about which month a tax payment lands in.

## Using the output

Quote the effective rate as your floor. If a client pays less than that per hour of your working time, the work is cheaper than the job you left, however good the invoice looks.

The [pricing models guide](/guides/freelance-pricing-models-guide/) covers how hourly, fixed fee, retainer and value-based pricing react when your utilisation moves, and the [hourly vs value-based comparison](/compare/hourly-vs-value-based-pricing/) gives you the decision table. When you have the fixed number, run it through the [profit margin calculator](/tools/profit-margin-calculator/) to see what margin the quote actually delivers after costs, and the [break-even calculator](/tools/break-even-calculator/) to find the volume that covers your fixed costs.

Tax, employment status and deductions differ by jurisdiction. Treat every number on this page as a planning estimate and confirm the tax side with a qualified adviser in your area.

:::faq
Q: Why is my required rate higher than the rate I think I should charge?
A: Because a rate built only from billable hours ignores the admin, invoicing, sales and learning time that never reaches an invoice. At the default settings the gap is $102.48 billed versus $64.05 effective. The billed rate has to cover the effective rate before anything is profit.
Q: How many billable hours should I put in?
A: The number you actually bill over a full year, including slow months. The calculator's default is 25 billable hours a week out of 40 working hours, which is a placeholder. Every 5 billable hours you remove from the week raises the required hourly rate by roughly 25% when the total stays at 40 hours.
Q: Should the profit margin be higher than the tax rate?
A: They do different jobs. The tax percentage grosses up the money you keep, and the profit margin reserves the money you reinvest or save. A 20% profit margin on $117,857 of revenue reserves $23,571; set it to 0 and the required rate falls to $81.99 an hour, because nothing is being set aside for a bad year.
Q: Can I use the required hourly rate to price a fixed-fee project?
A: Yes, as the floor rather than the quote. Estimate the hours, multiply by the effective rate, then add an overrun buffer equal to the hours you can absorb before the margin disappears. The [pricing models guide](/guides/freelance-pricing-models-guide/) shows how to size that buffer.
:::

:::sources
- [IRS — Self-employment tax (Social Security and Medicare)](https://www.irs.gov/businesses/small-businesses-self-employed/self-employment-tax-social-security-and-medicare-taxes)
- [IRS — Estimated taxes for self-employed](https://www.irs.gov/businesses/small-businesses-self-employed/estimated-taxes)
- [IRS — Deducting business expenses](https://www.irs.gov/businesses/small-businesses-self-employed/deducting-business-expenses)
:::
