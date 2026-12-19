---
title: How the Job Offer Tool Values Equity and Bonus
slug: job-offer-comparison-how-it-works
kind: tool
category: career
tools: job-offer-comparison
summary: How the job offer tool normalises bonus, equity, employer match, commute and cost of living, and the limits to know before you trust its verdict.
published: 2026-12-15
updated: 2026-12-15
---
The Job Offer Comparison tool answers one question: once salary, bonus, equity, employer match, commuting and location sit on one basis, which offer is worth more? It converts both packages to an annual figure, divides each by your cost-of-living index, and reports the gap in dollars, percent and monthly take-home terms. The arithmetic is short enough to check by hand, which matters when the number drives a decision you cannot undo.

Check both packages in the [job offer comparison tool](/tools/job-offer-comparison/) and sanity-check the monthly line against the [payroll calculator](/tools/payroll-calculator/).

## The formula the tool actually runs

Everything reduces to five lines per offer, then two comparisons:

```
per offer:
  cash      = salary x (1 + bonus%) + equity + match - commute cost
  adjusted  = cash / (cost-of-living index / 100)

across both offers:
  difference   = adjusted_A - adjusted_B
  winner       = "Too close to call" if |difference| < 1, otherwise A or B
  difference % = |difference| / |adjusted_B| x 100
  monthly net  = winning adjusted x (1 - tax rate) / 12
  commute time = commute hours per week x 52 x your hourly rate
```

Two details matter more than the rest. The tax rate appears only in the last two lines, so it never influences which offer wins. And the percentage difference is measured against offer B, so the number changes when you swap the two sides.

## Every input, field by field

Nine fields drive the result, and one is easy to misread.

| Field | Unit and default | If you get it wrong |
|---|---|---|
| Base salary | Annual gross; 90,000 (A), 95,000 (B) | Scales the comparison |
| Bonus (%) | Percent of base; 10 (A), 5 (B) | Multiplied into salary |
| Equity value / year | Cash realised each year; 0 | Overstates a cliffed grant |
| Employer match | Annual match value; 0 | Understates a match-heavy package |
| Commute cost / year | Cash cost of travel; 3,000 (A), 0 (B) | Deducted from that offer |
| Cost of living index | 100 = reference city; 100 | Divides the total |
| Tax rate (%) | Flat rate; 30 | Monthly net line only |
| Your hourly rate | Your charge per hour; 50 | Prices commute time |
| Commute hours per week | Hours per week; 0 | Shared by both offers |

The last row is the trap: the commute time field sits outside the two offer columns, so the tool has one commute figure for both jobs.

## Bonus: one field, three different numbers

The bonus input is one percentage of base salary, and the tool cannot tell a guaranteed bonus from a target from a maximum. Run the comparison three times, once per scenario, and read the range. Take a $120,000 base with no equity, no match, $4,800 of commute cost and an index of 130:

| Bonus scenario | Cash total | Cost-of-living adjusted |
|---|---|---|
| Guaranteed, 0% | $115,200.00 | $88,615.38 |
| Target, 15% | $133,200.00 | $102,461.54 |
| Maximum, 20% | $139,200.00 | $107,076.92 |

The gap between the guaranteed and maximum rows is $18,461.54 a year, usually wider than the gap between two competing offers, so never compare a bonus-heavy package on its target number. The [raise versus bonus comparison](/compare/raise-vs-bonus/) covers that trade.

## Equity is an annual number you assert

The equity field is "Equity value / year". The tool adds it to the cash total and stops: no share price, no vesting schedule, no liquidity discount and no tax on exercise appear in the code. Whatever you type is treated as cash arriving every year.

That makes the field an annualisation, not a valuation. If a grant of $120,000 vests evenly over four years, enter $30,000, but only if the schedule really is even: a one-year cliff makes the first twelve months worthless, and leaving after two years turns two years of a four-year grant into nothing. Value what you can realise in the time you expect to stay.

## Commute: two costs, only one of them per offer

The per-offer commute cost is cash: fuel, parking, a season ticket. It is subtracted from that offer's cash total.

The commute time cost is separate: hours per week times 52 times your hourly rate. At 3 hours a week and a $60 rate that is $9,360.00 a year, shown on its own line and not deducted from either offer because it is shared. If the two jobs differ in length, do the conversion yourself and enter the difference in each offer's cash field.

For the cash side, the IRS publishes standard mileage rates for a defensible per-mile figure. Ordinary commuting is not a deductible employee expense, so treat it as a pricing input. The [freelance rate calculator](/tools/freelance-rate-calculator/) gives you the hourly figure this field wants.

## The cost-of-living index is your input, not the tool's data

The tool ships no index. The field defaults to 100 for both offers and the browser range runs from 40 to 250. Entering 130 asserts that life there costs 30% more than your reference city, and the tool divides that offer's package by 1.3. Two offers in one city should use 100 and 100.

Check the index against the rent and childcare you face. Published indexes use a basket of prices you do not buy, so if your index may be off by ten points, type the alternative and compare the results.

## Where the tax rate enters

The tax rate is one flat percentage feeding one output: the monthly take-home estimate for whichever side has the larger raw difference. It applies to the cost-of-living adjusted figure, not to cash, so that line is a purchasing-power number rather than what lands in your account. For $169,200.00 of cash at an index of 130, the adjusted figure is $130,153.85 and the monthly estimate is $8,134.62, while real post-tax cash would be $10,575.00 a month.

Real withholding is not a flat rate. It starts from your Form W-4, listed below, and depends on filing status, state and local taxes, and the tax year. The [payroll cost guide](/guides/payroll-cost-guide/) covers what the employer stacks on top of your salary.

## Worked example: $120,000 against $100,000

Offer A: $120,000 base, 15% bonus, $30,000 equity, $6,000 match, $4,800 commute cost, index 130. Offer B: $100,000 base, 8% bonus, $15,000 equity, $5,000 match, $1,200 commute cost, index 100. Tax rate 25%, hourly rate $60, commute 3 hours a week.

| Line | Offer A | Offer B |
|---|---|---|
| Base + bonus | $138,000.00 | $108,000.00 |
| Equity per year | $30,000.00 | $15,000.00 |
| Employer match | $6,000.00 | $5,000.00 |
| Commute cost | −$4,800.00 | −$1,200.00 |
| Cash total | $169,200.00 | $126,800.00 |
| Cost-of-living adjusted | $130,153.85 | $126,800.00 |

The difference is $3,353.85, or 2.6% of offer B, so the tool names Offer A. The monthly net estimate is $8,134.62 and the shared commute time cost is $9,360.00. Offer A is not simply the bigger salary: $38,400 more cash becomes $3,353.85 after the index divides it.

## Edge case: the $1 band and the divisor

A winner is declared only when the adjusted difference reaches $1. Below that the tool prints "Too close to call", and because the comparison runs after the index division, that band shrinks:

| Salaries compared | Adjusted difference | Verdict shown |
|---|---|---|
| $100,000 vs $99,999, index 100 | $1.00 | Offer A |
| $100,000 vs $99,999, index 130 | $0.77 | Too close to call |
| $100,000 vs $99,998, index 130 | $1.54 | Offer A |

The same $1 gap that wins in a flat city is worth $0.77 once divided by 1.3, so the tool refuses to call it. The percentage column reads 0.0% in all three rows because it is rounded to one decimal. Read the verdict from the winner line.

An index of 0 silently falls back to 100 instead of dividing by zero, so the number you typed is ignored without warning. And when the verdict is "Too close to call", the monthly net line still comes from whichever offer has the larger raw difference.

## Rounding and precision

All arithmetic runs in double-precision floating point and nothing is rounded until display. Money is printed with two decimals and thousands separators; the difference percentage gets one decimal. In the worked example, $169,200.00 divided by 1.3 is $130,153.846153..., printed as $130,153.85, and multiplying that printed number by 1.3 gives $169,200.01. Keep unrounded figures when you repeat this in a spreadsheet, and do not expect the tool and the spreadsheet to agree to the cent.

## What this tool does not cover

- **No cost-of-living data.** You supply the index; the tool has no dataset to check it against.
- **No equity valuation.** No share price, no vesting schedule, no liquidity or tax modelling.
- **No benefits valuation beyond the employer match.** Health insurance, paid leave, equipment, training, severance and equity refresh are not priced.
- **No normalisation of role or level.** It compares packages, not jobs.
- **No employer-side cost.** The employer's payroll tax half is reported on Forms 941 and 940, and the [payroll calculator](/tools/payroll-calculator/) estimates that side separately.
- **No tax model, and no financial advice.** The single rate is a planning assumption, rates change with the tax year, and a real decision deserves a real number.

:::faq
Q: Should I enter the bonus as a percentage of base salary or as a dollar amount?
A: As a percentage. The tool multiplies the base salary by (1 + bonus%) before adding equity and the match. A $10,000 bonus on a $100,000 salary is 10%; the same $10,000 on a $60,000 salary is 16.7%.
Q: Why is the monthly net figure lower than my salary after tax?
A: Because it is derived from the cost-of-living adjusted figure rather than from cash. In the worked example, $169,200.00 of cash at a 25% rate is $10,575.00 a month, but the tool divides by 1.3 first and shows $8,134.62. It is a purchasing-power figure, not a bank deposit.
Q: The percentage difference reads 0.0% while the tool names a winner. Which do I trust?
A: The winner line. The percentage is measured against offer B and rounded to one decimal, so any gap below roughly $50 on a $100,000 package prints as 0.0%. The verdict only changes at a $1 adjusted difference.
Q: Does the tool price the risk in a bonus-heavy or equity-heavy offer?
A: No. A guaranteed bonus and a maximum bonus are the same field. Run the comparison three times with the guaranteed, target and maximum figures and treat the spread as the risk band.
Q: Can it compare offers in two different countries?
A: Only if you convert both to the same currency and use the same cost-of-living basis yourself. There is no currency conversion and no index data in the tool.
:::

:::sources
- [IRS — Form W-4, Employee's Withholding Certificate](https://www.irs.gov/forms-pubs/about-form-w-4)
- [IRS — Form 941, Employer's Quarterly Federal Tax Return](https://www.irs.gov/forms-pubs/about-form-941)
- [IRS — Standard mileage rates](https://www.irs.gov/tax-professionals/standard-mileage-rates)
:::
