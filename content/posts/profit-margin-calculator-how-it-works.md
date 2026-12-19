---
title: How the Profit Margin Calculator Reads Your Margin
slug: profit-margin-calculator-how-it-works
kind: tool
category: finance
tools: profit-margin-calculator
summary: Gross margin, net margin, markup and the price needed for a target margin: how the profit margin calculator computes each one, and where it rounds.
published: 2026-12-17
updated: 2026-12-18
---
The [profit margin calculator](/tools/profit-margin-calculator/) exists to stop two different percentages being confused for each other. Markup measures profit against cost, margin measures profit against price, and the same profit produces two different numbers depending on which one you divide by. It also back-solves the only question that matters when you price work: what price do I have to charge to keep the margin I promised myself.

The tool has two modes, and they answer different questions. In revenue mode you already know what you sold something for and want the percentages. In cost mode you know your cost and want the price. Here is what each field does, what the output means, and where the arithmetic rounds.

## The two modes

Revenue mode takes revenue, cost of goods sold and other operating costs, then reports gross margin, markup, net profit and net margin. Cost mode takes a single total cost and a target margin, then back-solves the price you must charge.

The formulas behind both modes are these:

```
# revenue mode
gross_profit  = revenue - cogs
gross_margin% = revenue ? (gross_profit / revenue) * 100 : 0
markup%       = cogs    ? (gross_profit / cogs)    * 100 : 0
net_profit    = gross_profit - opex
net_margin%   = revenue ? (net_profit / revenue) * 100 : 0
price_needed  = (cogs + opex) / max(0.01, 1 - target_margin)

# cost mode
revenue       = total_cost / max(0.01, 1 - target_margin)
cogs          = total_cost
opex          = 0
```

Every division has a guard. When revenue is zero the percentages read 0.00% instead of a division error, and when the target margin reaches 100% the divisor is floored at 0.01 so the page keeps working.

One detail that surprises people: the target margin field lives in the cost box. In revenue mode it is hidden, but its last value is still used in the back-solve. So the "price needed" figure changes when you switch modes, even though you cannot see the field that drives it.

## The numbers the tool reports

| Output | Base | Reading it correctly |
|---|---|---|
| Gross margin | Revenue | Share of every sale left after direct costs |
| Markup | Cost | How much you added on top of what the work cost you |
| Net profit | Currency | Gross profit minus operating costs, before tax |
| Net margin | Revenue | Share of every sale left after all listed costs |
| Price needed for target margin | Price | The back-solved figure, and it means different things per mode |

In revenue mode the back-solve targets your **net** margin, because the denominator is `cogs + opex`, the full cost base. In cost mode operating costs are set to zero, so the target is reached on gross margin and net margin at the same time.

## Worked example: revenue mode with the default inputs

Revenue $10,000, cost of goods sold $6,000, other operating costs $1,500.

| Line | Result |
|---|---|
| Revenue | 10,000.00 |
| Cost of goods sold | 6,000.00 |
| Gross profit | 4,000.00 |
| Gross margin | 40.00% |
| Markup | 66.67% |
| Other operating costs | 1,500.00 |
| Net profit | 2,500.00 |
| Net margin | 25.00% |
| Price needed for a 40% target | 12,500.00 |

Read the last row carefully. The target of 40% is applied to the full cost of $7,500, so the price is 7,500 / 0.60 = $12,500. At $12,500 the net profit is $5,000, which is exactly 40% of the price. The gross margin at that price is 52%, not 40%. Anyone reading "price needed for 40% margin" as a 40% gross margin will quote too low.

## Worked example: cost mode and the 50% markup trap

Cost mode with a total cost of $6,000 and a 40% target margin gives a revenue of $10,000, a gross margin of 40.00% and a markup of 66.67%. That is the pair most people misquote.

The classic error is to apply a markup to the cost and call the result a margin. Work it through with round numbers. A job costs $100. Adding a 50% markup gives a price of $150. The profit is $50, but $50 over the price of $150 is 33.33%, not 50%. The margin is always lower than the markup, and the gap grows with the percentage.

To earn a 40% margin on that same $100 cost, the price has to be $100 / 0.60 = $166.67, which is a markup of 66.67%. The [markup vs margin guide](/guides/markup-vs-margin-guide/) has the full conversion table.

## Edge cases

**Zero cost.** With revenue of $10,000, no cost of goods sold and $1,500 of operating costs, gross margin reads 100.00% and markup reads 0.00%. The markup figure is not a rounding error: markup is profit divided by cost, and there is no cost to divide by, so the calculator prints zero instead of an undefined value. Read "0% markup" as "no markup was calculated here", not "there is no markup".

**Zero revenue.** With revenue at zero and $6,000 of cost of goods sold, gross margin reads 0.00%, markup reads -100.00% and net margin reads 0.00%. All three are the guards working, not real ratios.

**Costs above gross profit.** With revenue $10,000, cost of goods sold $6,000 and operating costs of $5,000, gross margin still reads 40.00% while net profit is -$1,000 and net margin is -10.00%. The tool reports a loss rather than hiding it, and the back-solve for a 40% target rises to $18,333.33.

## Rounding and precision

All currency figures are printed with two decimals and thousands separators. Gross margin, markup and net margin are printed with two decimals as well, using a fixed two-digit format rather than rounding to a convenient number.

That creates one trap worth knowing. Enter a target margin of 33.33% in cost mode and the markup comes back as 49.99%, not 50%. Enter a markup of 50% and the margin comes back as 33.33%. The exact relationship is margin = markup / (1 + markup), and 33.33% is not the same number as one third. The discrepancy is a fraction of a percent, but it shows up in a quote that is supposed to land exactly on a target.

The back-solved figures are also computed from unrounded values, so the printed rows do not always reconcile to the penny. A cost of $500 with a 40% target shows revenue of $833.33 and gross profit of $333.33, and 333.33 / 833.33 is 39.9996%, which rounds to 40.00% in the output but not in your spreadsheet. Trust the percentage line, and keep the unrounded revenue for any calculation you build on top.

## What this tool does not cover

- **No currency handling.** Every amount is labelled with a dollar sign and there is no currency selector, so amounts in other currencies will be mislabelled. The [VAT calculator](/tools/vat-calculator/) handles currency presets and tax-inclusive prices.
- **No tax.** Margins are pre-tax. Income tax and social security are not deducted, and neither is VAT or sales tax.
- **No inventory accounting.** Cost of goods sold is a single number. There are no units, no stock levels and no costing method.
- **No product mix.** One blended cost, so you cannot see which product carries the business.
- **No depreciation or capital costs.** Equipment is either in the cost line or it is not.
- **No cash timing.** Margin is recognised on revenue regardless of when the invoice is paid, so it is not a cash measure. The [payment terms guide](/guides/invoice-payment-terms-guide/) covers the gap between the two.

Tax treatment of the costs you list varies by jurisdiction, and which expenses qualify is set by rules you must check locally. Use this tool for the commercial arithmetic and confirm the tax position separately.

:::faq
Q: Which number should I quote to a client, markup or margin?
A: Margin. Markup describes how you built the price and is a number that varies with the cost base; margin describes how much of each pound the client pays you keep, which is the figure that survives a change in costs. Quote the margin, keep the markup internal.
Q: Why does cost mode give a different "price needed" from revenue mode?
A: In cost mode operating costs are set to zero, so the back-solve targets gross margin. In revenue mode the denominator includes operating costs, so it targets net margin instead. At $10,000 of revenue with $6,000 of cost of goods sold and $1,500 of operating costs, the tool reports $12,500 for a 40% target, which is a 40% net margin and a 52% gross margin.
Q: Can I use this to set a freelance hourly rate?
A: For the target-margin back-solve, yes: put your annual costs in the cost field, set your target margin, and the price you need to charge appears. The [freelance rate calculator](/tools/freelance-rate-calculator/) does the same job with tax and billable hours added, which is the better starting point for a rate.
Q: Does a low markup always mean a low margin?
A: No. A 10% markup is a 9.09% margin, so low markups compress the gap, but a service with no direct cost at all has a very high margin and a meaningless markup. Judge the business on margin, and use the [percentage calculator](/tools/percentage-calculator/) for one-off percentage work.
:::

:::sources
- [IRS — Deducting business expenses](https://www.irs.gov/businesses/small-businesses-self-employed/deducting-business-expenses)
- [IRS — Recordkeeping requirements for business](https://www.irs.gov/businesses/small-businesses-self-employed/recordkeeping)
- [GOV.UK — VAT (tax overview)](https://www.gov.uk/browse/tax/vat)
:::
