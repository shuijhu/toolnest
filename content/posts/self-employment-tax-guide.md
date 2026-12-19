---
title: Self-Employment Tax and Quarterly Estimates
slug: self-employment-tax-guide
kind: guide
category: finance
tools: payroll-calculator
summary: Net profit, adjust it, apply the rate, subtract what you have already paid, divide by four: the quarterly estimate sequence and a worked example.
published: 2026-12-13
updated: 2026-12-13
---
Self-employment tax has one job: it makes the Social Security and Medicare system treat
your business income the way it treats wages. The quarterly estimate is the boring half
of the same problem, and it runs on a five-step sequence: net profit, adjust, apply the
rate, subtract what has already been paid, divide by four. This guide walks that
sequence and shows where each number comes from.

This is a process guide, not tax advice. Every rate, threshold and cap below is an
example assumption for planning. Rates change, so read the current figures off the IRS
pages at the end and confirm your position with a tax professional.

## How the tax is structured

The IRS describes self-employment tax as the Social Security and Medicare taxes that
apply to net earnings from self-employment, and two features make it different from the
tax deducted from a payslip.

**The base.** Net earnings from self-employment is not your salary: it is your net
profit from the activity, after business expenses, then reduced by the adjustments the
IRS specifies — the deductible part of the self-employment tax itself, and contributions
to a retirement plan for the self-employed. Every adjustment on that list lowers both
the self-employment tax and the income tax, which is why the retirement plan is worth
setting up before your first estimate.

**The cap.** The Social Security portion applies only up to the annual wage base for the
year; the Medicare portion applies to all of your net earnings. The wage base is
adjusted most years, so take the current figure from the IRS page rather than from any
article, including this one. Above a separate threshold the IRS applies an additional
Medicare tax, and that threshold is on the same page.

If you also have a job, your wages have already used part of the Social Security wage
base, and the two share it, so a large salary can push part of your business income out
of the Social Security portion.

## The quarterly estimate sequence

The IRS estimated-taxes page states that you must make quarterly payments if you expect
to owe $1,000 or more of tax for the year, and it publishes four due dates: April 15,
June 15, September 15, and January 15 of the following year. That last one catches
people out: it is the fourth-quarter payment, and it falls in the next calendar year.

The sequence behind each payment is the same every time:

| Step | What you do | Where the number comes from |
|---|---|---|
| 1 | Take the net profit for the period | Your ledger, after business expenses |
| 2 | Subtract the adjustments that reduce the base | Retirement contribution, deductible part of SE tax |
| 3 | Apply the self-employment rate to the adjusted base | IRS page, current rates |
| 4 | Add the income tax on the same base | Your bracket calculation |
| 5 | Subtract withholding and credits already paid | W-2 withholding, payments already made |
| 6 | Divide by four, or by the number of payments left | Payment due this quarter |

Two habits make this work. First, work from a ledger rather than a bank balance: net
profit is what remains after business expenses, not what landed in the account, and the
[invoice generator](/tools/invoice-generator/) helps you keep the invoices that feed it
itemised. Second, recalculate before each due date: if the year owes less you have paid
early and can correct it, if it owes more the correction comes with interest. Profit is
also a pricing decision, and the
[profit margin calculator](/tools/profit-margin-calculator/) shows what a price rise
does to the base you are taxed on.

## Worked example

All figures below are example assumptions. Read the current rates and thresholds off
the IRS pages before applying them to your own numbers.

| Line | Example figure |
|---|---|
| Gross receipts for the year | $96,000 |
| Business expenses | −$6,000 |
| Net profit | $90,000 |
| SEP-IRA contribution | −$18,000 |
| Adjusted base | $72,000 |
| Social Security portion (example: 12.4% of $72,000) | $8,928.00 |
| Medicare portion (example: 2.9% of $72,000) | $2,088.00 |
| Self-employment tax | $11,016.00 |
| Income tax (example: 22% flat on $72,000) | $15,840.00 |
| Total tax for the year | $26,856.00 |
| Withholding already taken | −$6,000 |
| Balance to pay | $20,856.00 |
| Quarterly payment | $5,214.00 |

```
adjusted base       = 90,000 − 18,000                     = 72,000
self-employment tax = (72,000 × 12.4%) + (72,000 × 2.9%)  = 11,016.00
income tax (example)= 72,000 × 22%                        = 15,840.00
balance             = 11,016.00 + 15,840.00 − 6,000       = 20,856.00
quarterly payment   = 20,856.00 ÷ 4                       = 5,214.00
```

Your real return will be lower: the IRS calculation applies the Social Security rate to
a base reduced by the employer-equivalent share, and the deductible part of the
self-employment tax comes off the income tax too. Treat $5,214 as a planning number,
then reconcile against the actual return. Note the order of operations: the $18,000
retirement contribution changes the base before any rate is applied, so it reduces two
taxes at once, while the withholding credit comes after the tax is calculated.

## How a SEP-IRA changes the base

A SEP-IRA is a retirement plan for the self-employed, funded by your own contributions.
Its contribution is one of the adjustments the IRS lists, so it reduces net earnings from
self-employment, and the same contribution is deductible for income tax. One
contribution, two effects.

The contribution limit is set by the IRS as a share of net earnings and is adjusted for
cost of living, so the current percentage belongs on the IRS retirement-plan pages. The
timing rules matter too: a SEP has conditions attached to when it can be established and
funded, and they are not simply "open it any time".

Either way, this is the one decision that lowers your quarterly payment rather than
merely timing it.

## Safe harbour and the annualized income method

The IRS estimated-taxes page sets out two ways to calculate the payments. The regular
method is the one above. The annualized income method is for people whose income is
uneven or who had a large one-off item: it works out your tax from actual income and
expenses up to a chosen date, then spreads that result over the periods in which you
earned the income, so a quarter that lands one large invoice does not force a quarter's
worth of tax into that quarter.

The safe harbour is what stops the IRS charging a penalty for paying too little during
the year. The IRS states it as 90% of the tax you owe for the current year, or 100% of
the total tax you paid for the prior year, with a higher multiplier when your prior-year
income was above the threshold on that page.

If last year's tax is known, the prior-year figure gives you a floor you can pay without
recalculating each quarter. If your business grew, that floor is too low, so you need
the current-year estimate as well and pay the larger of the two.

## Recordkeeping

The IRS recordkeeping page sets out what to keep and how long to keep it, at least three
years for most records and longer for some. It is the same evidence you need for the two
places your estimate depends on: the business expenses that produce your net profit, and
the adjustments that reduce the base.

- Every invoice you issue, and proof of payment against it
- Receipts for expenses, and the bank statement line showing the payment
- Retirement plan contribution records
- The worksheet behind each quarterly estimate payment, and your filed returns

The IRS page on deducting business expenses is worth reading next to it: a cost that
does not qualify does not belong in the net profit driving your estimate. If you
reconcile the bank account every month, the net profit for a quarter is a number you
read off, not a reconstruction from a shoebox of receipts in April. Getting paid on time
is the other half: the
[late payment guide](/guides/invoice-late-payment-guide/) covers collection, the
[payment terms guide](/guides/invoice-payment-terms-guide/) what you put on the invoice.

## Common mistakes

1. **Setting aside income tax only.** Profit above break-even is taxed twice: once as
   income tax and once as self-employment tax. Budget the self-employment tax on top, or
   the first quarter will be short.
2. **Starting from gross receipts.** The base is net earnings, after business expenses.
   Using gross receipts inflates the estimate and leaves you under-prepared in the worst
   month.
3. **Doubling the retirement contribution.** One SEP-IRA contribution reduces the
   self-employment base and is deductible for income tax. One contribution with two
   effects is not two claims.
4. **Never re-estimating.** The first-quarter number was made with a January-sized
   business. After a big quarter, recompute before the next due date.

:::faq
Q: Do I still owe self-employment tax if I have a salaried job?
A: Generally yes. Your employer's withholding covers the income tax on your wages, not
the self-employment tax on your business profit. Your wages also reduce the room left
under the Social Security wage base, so the two interact. The IRS page on self-employment
tax explains how the two are combined.
Q: How much should I set aside each quarter?
A: Work backwards through the sequence: your forecast net profit, less the adjustments,
times the self-employment rate, plus income tax on the same base, less withholding and
credits, divided by four. Setting the money aside as income arrives is far easier than
finding it in April.
Q: What if my income is uneven?
A: Use the annualized income method described in the Form 1040-ES instructions, which
spreads the tax over the periods you actually earned the income. The IRS estimated-taxes
page is the starting point for it.
Q: Does a SEP-IRA reduce self-employment tax?
A: Yes. The contribution is one of the adjustments the IRS lists, so it reduces net
earnings from self-employment, and the same contribution is deductible for income tax.
The contribution limit is set by the IRS and changes, so take the current figure from the
IRS retirement-plan pages.
Q: When are the quarterly payments due?
A: April 15, June 15, September 15, and January 15 of the following year for the fourth
quarter. Dates shift when a holiday falls on a due date, and the IRS publishes the
adjusted dates for each year.
:::

:::sources
- [IRS — Self-employment tax (Social Security and Medicare taxes)](https://www.irs.gov/businesses/small-businesses-self-employed/self-employment-tax-social-security-and-medicare-taxes)
- [IRS — Estimated taxes for self-employed](https://www.irs.gov/businesses/small-businesses-self-employed/estimated-taxes)
- [IRS — Recordkeeping requirements for business](https://www.irs.gov/businesses/small-businesses-self-employed/recordkeeping)
- [IRS — Deducting business expenses](https://www.irs.gov/businesses/small-businesses-self-employed/deducting-business-expenses)
:::
