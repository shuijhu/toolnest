---
title: Employee vs Contractor: What You Actually Net
slug: employee-vs-contractor
kind: compare
category: career
summary: An $85,000 salary nets $59,798 after tax. A contractor at $85 an hour nets $79,602 and needs 34.8 billable hours a week to match the package.
published: 2026-12-18
updated: 2026-12-18
tools: payroll-calculator
---

Employee status and contractor status pay on the same scale and land in different places. On the numbers below, an $85,000 salary leaves you $59,798 in cash plus a $15,831 benefits package. A contractor charging $85 an hour takes home $79,602, but funds the same benefits privately. The total package sits $13,761 apart.

## What each status actually provides

| Dimension | Employee | Contractor |
|---|---|---|
| Pay when work exists | Salary, paid monthly, on a fixed date | Invoices, often paid 30 to 60 days late |
| Pay when work stops | Continues, subject to notice | Stops the day the last invoice ends |
| Health cover | Usually funded by the employer | Funded by you, or you go without |
| Retirement saving | Employer contribution on top | Your own money, with no employer match |
| Paid leave | 120 hours a year in this example | Billable hours you never invoice |
| Equipment and software | Provided or reimbursed | Your cost, passed on or absorbed |
| Tax handling | Withheld at source, nothing to file | Quarterly estimates, paid in arrears |
| Unemployment support | Often statutory | None |
| Notice period | Often one to three months | Only what the contract says |
| Sick pay | Often paid, after a waiting period | Only if you can invoice the day |
| Client acquisition | One employer finds the work | You find the next client yourself |

The two columns differ in kind, not just in amount. An employee sells time and receives a package. A contractor sells an outcome and receives a payment.

## The worked example

Every tax figure below is a worked assumption for one country, not a rule. Change them for yours.

```
employee:
  gross salary              = $85,000.00
  income tax at 22%         = 85,000 x 0.22          = $18,700.00
  employee social security  = 85,000 x 0.0765        = $6,502.50
  net take-home             = 85,000 - 18,700 - 6,502.50   = $59,797.50
  benefits funded by the employer:
    health cover            = $7,200.00
    pension at 4% of salary = 85,000 x 0.04          = $3,400.00
    120 hours leave at 43.59 = 120 x 43.59           = $5,230.77
    benefits total          = 7,200 + 3,400 + 5,230.77      = $15,830.77
  total value of the package = 59,797.50 + 15,830.77        = $75,628.27
```

The contractor side uses the same tax rates plus self-employment tax, which has no employer half.

```
contractor:
  billable rate              = $85.00 an hour
  billable hours             = 30 a week x 52 = 1,560
  gross billed               = 1,560 x 85                    = $132,600.00
  business costs             = $9,000.00
  net earnings after costs   = 132,600 - 9,000               = $123,600.00
  self-employment tax (US): 15.3% on 92.35% of net earnings
    taxable base             = 123,600 x 0.9235              = $114,144.60
    SE tax                   = 114,144.60 x 0.153            = $17,464.12
  taxable income             = 123,600 - 17,464.12           = $106,135.88
  income tax at 25%         = 106,135.88 x 0.25             = $26,533.97
  net take-home              = 123,600 - 17,464.12 - 26,533.97 = $79,601.91
  benefits funded privately:
    health cover             = $7,200.00
    pension at 4% of gross   = 132,600 x 0.04                = $5,304.00
    120 hours leave at 43.59 = $5,230.77
    benefits total           = 7,200 + 5,304 + 5,230.77      = $17,734.77
  total value of the package = 79,601.91 - 17,734.77         = $61,867.14
```

So the cash comparison flatters the contractor by $19,804, and the package comparison flips it. The employee package is worth $75,628.27 against $61,867.14, a gap of $13,761.13.

## Break-even: how many hours you must sell

The break-even moves with what you count. Hold business costs and private benefits at the levels above, and treat the tax rates as flat.

```
net take-home as a function of billable hours h:
  net = 0.6440284 x (85h - 9,000)
  where 0.6440284 = (1 - 0.153 x 0.9235) x (1 - 0.25)

cash only, matching the employee's $59,797.50:
  85h - 9,000 = 59,797.50 / 0.6440284 = 92,849.16
  h = 1,198.2 hours a year = 23.0 billable hours a week

total package, matching the employee's $75,628.27:
  85h - 9,000 = (75,628.27 + 17,734.77) / 0.6440284 = 144,967.33
  h = 1,811.4 hours a year = 34.8 billable hours a week
```

Twenty-three hours a week to match the salary in cash. Thirty-five hours a week to match the package the employer actually bought. The [break-even calculator](/tools/break-even-calculator/) handles the version where your rate and your costs differ from these figures.

That second number is the one to plan against. It leaves no room for a slow month, an unpaid invoice or a client who disappears.

## The cost of a bad quarter

Assume thirteen weeks pass with no new work, while your costs continue exactly as before.

```
bad quarter (13 idle weeks):
  hours lost                  = 30 x 13 = 390
  gross billed if it happened = 390 x 85               = $33,150.00
  net earnings in the quarter = 33,150 - 9,000         = $24,150.00
  SE tax                      = 24,150 x 0.1412955     = $3,412.29
  income tax at 25%          = (24,150 - 3,412.29) x 0.25 = $5,184.43
  net for the quarter         = 24,150 - 3,412.29 - 5,184.43 = $15,553.28
  fixed costs still running  = (9,000 + 17,734.77) / 4 = $6,683.69 a quarter
  employee net for the same quarter = 21,250 x 0.7035  = $14,949.38
```

A contractor in that quarter collects $15,553 of billable income, then funds $6,684 of costs from savings. An employee collects $14,949 and keeps health cover, the pension and the paid leave. With no work at all, the contractor's $15,553 disappears and the $6,684 does not.

Three bad quarters mean a reserve of $20,051, before personal costs. Add the tax reserve on top. Year-one tax of $43,998.09 is 33.2% of $132,600 of gross. That money is paid after the invoice is settled. The employee's tax is withheld at 29.7% of gross with nothing to chase.

An employee's position in the same quarter depends on the notice period and on any statutory protection for redundancy. Those rules differ by country, and there is no equivalent for a contractor. Check your own labour authority before you plan a break.

## The rate that closes the gap

You can move the hours, or you can move the price. Hold everything else at the example levels and solve for the rate at 30 billable hours a week.

```
cash parity with the employee's $59,797.50:
  rate x 1,560 - 9,000 = 59,797.50 / 0.6440284 = 92,849.16
  rate = 101,849.16 / 1,560 = $65.29 an hour

package parity with the employee's $75,628.27:
  rate x 1,560 - 9,000 = (75,628.27 + 17,734.77) / 0.6440284 = 144,967.33
  rate = 153,967.33 / 1,560 = $98.70 an hour
```

Cash parity needs $65.29 an hour, which is 23.2% below the rate in the example. Package parity needs $98.70 an hour, which is 16.1% above it. The distance between those two rates is what the employer paid for your benefits.

## Five numbers to take with you

1. **Your after-tax hourly rate.** The rate on your invoice is a number for a client, not for you.
2. **The hours you must sell each week.** The break-even figure is your real target, not the hours you hope to work.
3. **Your fixed monthly costs.** Software, insurance, health cover and a pension contribution run whether you invoice or not.
4. **The tax percentage you must reserve.** Every invoice funds two payments later, and that reserve belongs in a separate account.
5. **The weeks you can go without an invoice.** Multiply it by your weekly fixed costs to get the reserve you need.

## Decision table

| Situation | Choose employee status | Choose contractor status |
|---|---|---|
| You need the same amount every month | Yes | No |
| You need health cover funded for you | Yes | No |
| You are still building a track record | No | Yes |
| Your skills are scarce and market-priced | No | Yes |
| You can wait 60 days for a payment | No | Yes |
| You cannot miss a month's income | Yes | No |
| Your client treats you as part of the team | Yes | No |
| You want to be paid for unpaid thinking | No | Yes |
| You want to set your own price | No | Yes |
| You want an employer contribution to retirement | Yes | No |
| You want to work on two clients at once | No | Yes |
| You are close to retirement | Yes | No |

Two rows deserve a second look. If you cannot survive a month without income, the salary is worth less than the rate on your invoice. If you can wait 60 days, the delay itself is a price you are choosing to pay.

## The middle path

Some contracts sit between the two columns. A client guarantees a minimum number of hours each month. You invoice for them whether or not the work appears. That clause removes most of the downside in the bad quarter, because the fixed costs keep getting paid.

```
minimum 120 hours a month at $85 an hour:
  annual gross        = 120 x 85 x 12          = $122,400.00
  net earnings        = 122,400 - 9,000        = $113,400.00
  SE tax              = 113,400 x 0.1412955    = $16,022.91
  income tax at 25%   = (113,400 - 16,022.91) x 0.25 = $24,344.27
  net take-home       = 113,400 - 16,022.91 - 24,344.27 = $73,032.82
  total package value = 73,032.82 - 17,734.77 = $55,298.05
```

A guarantee of 120 hours a month lands $20,330 below the employee package. It sits under the 130 hours a month in the example. A guarantee at 130 hours a month delivers exactly the $61,867.14 above. The guarantee removes the variance, not the gap. Closing the gap takes the $98.70 rate, and that is a sales conversation, not a contract clause.

## What to check before you sign

1. **The rate, in writing.** Name an hourly rate or a day rate, not a vague salary for contractors.
2. **Payment terms.** Net 30 or net 60 changes how many invoices you must have open at once. The [invoice generator](/tools/invoice-generator/) keeps the dates straight.
3. **Who pays the tax.** A contractor is usually treated as paying tax in arrears, and the first year is the hardest.
4. **What happens when the work stops.** Notice, and any guarantee of hours, decide how a bad quarter feels.
5. **Your own rate.** The [freelance rate calculator](/tools/freelance-rate-calculator/) turns a rate and a utilisation into a real hourly figure.

Classification rules are set country by country, and getting a contract wrong can trigger back tax, penalties and interest. The IRS publishes a three-part test in the United States, and other jurisdictions use their own versions. Check your own tax authority before you sign either kind of agreement. The [self-employment tax guide](/guides/self-employment-tax-guide/) covers what the first year looks like.

The [payroll cost guide](/guides/payroll-cost-guide/) shows the same question from the employer's side. The [raise versus bonus comparison](/compare/raise-vs-bonus/) covers the review that follows when you stay. The [fixed fee versus retainer comparison](/compare/fixed-fee-vs-retainer/) covers the contract you write for yourself.

:::faq
Q: Who earns more, an employee or a contractor?
A: On cash alone the contractor wins here, at $79,602 against $59,797. Once you fund health cover, a pension and unpaid leave yourself, the employee package is worth $13,761 more.
Q: How many billable hours do I need to match my salary?
A: Twenty-three a week matches the cash, and 34.8 a week matches the full package. Plan against the second figure, because your own costs run in every week, not only the billable ones.
Q: Is contractor work better for income stability?
A: No. A contractor in a bad quarter nets $15,553 of billable income and still has $6,684 of fixed costs to fund, while an employee keeps $14,949 of pay.
Q: What taxes does a contractor pay that an employee does not?
A: In the United States a contractor pays both halves of social security, which is 15.3% on 92.35% of net earnings, plus income tax in arrears. Tax rules differ by country, so check your own tax authority.
Q: How much should I save before going independent?
A: Three idle quarters cost $20,051 of fixed costs here. Add a reserve for tax, because 33.2% of your gross is paid later than the invoice is settled.
:::

:::sources
- [IRS — Self-employment tax (Social Security and Medicare)](https://www.irs.gov/businesses/small-businesses-self-employed/self-employment-tax-social-security-and-medicare-taxes)
- [IRS — Independent contractor, self-employed or employee?](https://www.irs.gov/businesses/small-businesses-self-employed/independent-contractor-self-employed-or-employee)
- [IRS — Estimated taxes for self-employed](https://www.irs.gov/businesses/small-businesses-self-employed/estimated-taxes)
- [IRS — Form 941, Employer's Quarterly Federal Tax Return](https://www.irs.gov/forms-pubs/about-form-941)
- [GOV.UK — Starting a business and running it](https://www.gov.uk/browse/business)
:::
