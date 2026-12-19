---
title: Markup vs Margin: The Confusion That Costs Money
slug: markup-vs-margin-guide
kind: guide
category: finance
tools: profit-margin-calculator
summary: Markup is a percentage of cost, margin is a percentage of price. Both conversion formulas, a full conversion table, and a way to check any quoted price.
published: 2026-12-13
updated: 2026-12-13
---
Markup and margin are the same profit measured against two different bases, and mixing them up is one of the most expensive routine errors in small business pricing. The rule is short enough to memorise: markup is a percentage of your cost, margin is a percentage of your price, and the margin you get is always lower than the markup you applied.

This guide gives you the two conversion formulas, a full conversion table, and a four-step check you can run against any percentage price you are handed. The [profit margin calculator](/tools/profit-margin-calculator/) runs the same arithmetic live if you want to test a number while you read.

## The definitions

| Term | Base | Formula | Where it belongs |
|---|---|---|---|
| Markup | Cost | profit / cost | Internal pricing decisions |
| Gross margin | Price | (price − cost) / price | Pricing, reporting, benchmarks |
| Net margin | Price | (price − all costs) / price | Statements, valuation, health checks |
| Discount rate | Price | discount / price | Sales conversations, price lists |

Markup and gross margin describe the same profit, but they are not the same number. Everything below depends on keeping that straight.

## Why the confusion happens in practice

Three habits produce it.

**Cost-plus quoting.** "Add 40% to the cost" produces a 28.57% margin, because the base you divided by was cost. A buyer who wanted a 40% margin needs a 66.67% markup. Neither figure is wrong; they answer different questions.

**Discount arithmetic.** A discount is a percentage of the price, so it hits margin hard. Take a product priced at $100 with a $50 cost: a 50% margin. A 20% discount cuts the price to $80, leaves $30 of profit, and the margin falls to 37.50%. A fifth of the revenue disappeared, and the $30 of profit came out of a margin that was already thin. A 20% cut in markup, by contrast, moves the price from $75 to $70 and the margin from 33.33% to 28.57%.

**Benchmarking.** Published category margins are usually margins, while franchise and resale documents often quote markups. Compare a 30% category margin against a 30% "markup" allowance and the second looks generous. It is not: it is a 23.08% margin.

## The conversion, both directions

```
margin = markup / (1 + markup)
markup = margin / (1 - margin)
```

They are inverses of each other. Work with the one that matches the number you have: convert markup to margin when a document quotes a markup and you need a margin, and the other way round when you have a target margin and need to set a price.

### Markup to margin

| Markup on cost | Margin on price |
|---|---|
| 10% | 9.09% |
| 20% | 16.67% |
| 25% | 20.00% |
| 30% | 23.08% |
| 40% | 28.57% |
| 50% | 33.33% |
| 60% | 37.50% |
| 75% | 42.86% |
| 100% | 50.00% |
| 150% | 60.00% |
| 200% | 66.67% |

### Margin to markup

| Margin on price | Markup on cost |
|---|---|
| 10% | 11.11% |
| 20% | 25.00% |
| 30% | 42.86% |
| 33.33% | 49.99% |
| 40% | 66.67% |
| 50% | 100.00% |
| 60% | 150.00% |
| 66.67% | 200.03% |
| 75% | 300.00% |

The two 49.99% and 200.03% entries are rounding, not arithmetic failure. 33.33% is not one third, and one third is not exactly 66.67%. If a target has to land on a specific figure, carry the exact fraction through your spreadsheet and round only what you show the client.

## Worked example: the cost of getting it wrong

A job costs $250. Someone asks for "40%". The two readings land a long way apart.

| Reading | Price | Profit | Actual margin |
|---|---|---|---|
| 40% margin on price | 416.67 | 166.67 | 40.00% |
| 40% markup on cost | 350.00 | 100.00 | 28.57% |

The gap is $66.67 on every job, in revenue and in profit, for exactly the same work. Multiply that by fifty jobs and the difference is more than $3,300. This is the arithmetic behind most pricing mistakes: each number is defensible from the sheet it came from, and the sentence saying "40%" never says which sheet that was.

A second worked example, this time round numbers. Cost $100, markup 50%, price $150. The margin on that price is 50 / 150 = 33.33%. If you had instead priced for a 33.33% margin, the price would be $149.99 and the markup 49.99%. One cent apart on a $150 price, but it is why a quote built on a 50% markup and a quote built on a 33.33% margin are never quite the same number.

## How to check any percentage price against cost

1. **Find the base.** Ask what the percentage is taken from: cost, price, or something else such as last year's sales. If the document does not say, it is not a price you can act on.
2. **Recover the profit.** Profit is price minus cost. If you know only the price and the percentage, work the base backwards: for a margin, cost = price x (1 − margin); for a markup, cost = price / (1 + markup).
3. **Divide by the base the claim names.** Margin check: profit / price. Markup check: profit / cost. Then compute the other one and see how far apart they are.
4. **Sanity-check the result.** Margin must be below 100% and, for any positive cost, below the markup. A margin above the markup means the price or cost was entered on the wrong side.

Run the numbers in the [profit margin calculator](/tools/profit-margin-calculator/) as a cross-check, and use the [percentage calculator](/tools/percentage-calculator/) for the single-step percentage changes that come up when a client asks for a discount on top of a quote.

## Common mistakes

- **Applying a margin percentage to cost.** This is the original error and it underprices every quote by the difference between the two columns in the tables above.
- **Comparing a markup with a margin.** Before you accept "30% is standard here", establish which base the number uses.
- **Discounting from the price and forgetting the margin.** A 20% discount is not a 20% hit to profit; it is a 20% cut to revenue and a much larger proportional hit to the profit you had.
- **Treating gross margin as net margin.** Operating costs are what turn a 40% gross margin into a 25% net margin. The gap between the two is the part of your business that does not scale.
- **Rounding the percentage before the money.** Set the price from the exact fraction, then round the displayed percentage for the client. The reverse order leaks a small amount on every sale.

## Further reading

The [freelance pricing models guide](/guides/freelance-pricing-models-guide/) applies these margins to hourly, fixed fee and retainer pricing. The [hourly vs value-based comparison](/compare/hourly-vs-value-based-pricing/) covers what to do when the value of the work is easier to defend than the hours. The [profit margin calculator's own principles](/tools/profit-margin-calculator/how-it-works/) spell out every formula and rounding rule behind the numbers above.

Which costs belong in the cost figure is a tax question as much as a commercial one, and the rules differ by jurisdiction. Check the treatment of expenses with a qualified adviser in your area before you set a price on a multi-year footing.

:::faq
Q: If a client asks for 40% margin, what do I actually add to the cost?
A: A 66.67% markup, because cost = price x (1 − 0.40). On a $250 cost that is a price of $416.67. Adding 40% to the cost would give $350 and only a 28.57% margin.
Q: Is markup ever the right number to use?
A: Yes, for internal decisions where the cost is the thing you control: whether a job is worth taking at a given cost, how a supplier's price changes affect you, and pricing where you deliberately want a fixed multiple of the work. Report externally on margin.
Q: Why does a 50% markup only give a 33.33% margin?
A: Because the profit of $50 is measured against the price of $150, not the cost of $100. 50 / 150 = 33.33%. Any markup above 100% pushes the margin past 50%, and the gap between the two numbers keeps widening.
Q: Does this change how I set my freelance rate?
A: It changes how you check one. The [freelance rate calculator](/tools/freelance-rate-calculator/) reserves a profit margin on revenue, which is the margin definition above. The distinction matters most when you quote fixed fees, where a markup-based quote quietly lands under the margin you meant.
:::

:::sources
- [IRS — Deducting business expenses](https://www.irs.gov/businesses/small-businesses-self-employed/deducting-business-expenses)
- [IRS — Recordkeeping requirements for business](https://www.irs.gov/businesses/small-businesses-self-employed/recordkeeping)
- [GOV.UK — VAT (tax overview)](https://www.gov.uk/browse/tax/vat)
:::
