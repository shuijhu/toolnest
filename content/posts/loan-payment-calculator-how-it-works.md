---
title: How the Loan Payment Calculator Builds Amortization
slug: loan-payment-calculator-how-it-works
kind: tool
category: finance
tools: loan-payment-calculator
summary: How the loan tool derives the periodic rate, builds the amortization schedule, prices an extra payment, and where its 1,200-period cap bites.
published: 2026-12-16
updated: 2026-12-16
---
The Loan Payment Calculator turns a principal, an annual rate and a term into one number
you have to pay each period, and then shows you where every dollar of that payment goes.
The schedule it builds is a plain annuity: interest is charged on the balance that is
left, the rest of the payment knocks that balance down, and the last row is a rounding
artifact. This page walks through the formula, the first-year split, what an extra
payment really buys, and the two cases where the tool's output is wrong rather than
merely rounded.

## The formula the tool runs

```
periodic rate  r = annual rate ÷ 100 ÷ payments per year
number of payments n = years × payments per year
level payment  A = P × r ÷ (1 − (1 + r)^(−n))      (when r > 0)
level payment  A = P ÷ n                            (when r = 0)
interest in period k    = balance at start of period k × r
principal in period k   = A + extra − interest
balance after period k  = balance before − principal
```

The payment is level, not declining. Each period the interest falls because the balance
falls, so the principal share rises by the same amount. Over a thirty-year loan the
payment never changes; the split does, and the split is where the money goes.

## How the frequency selector changes the numbers

The frequency menu offers monthly (12), fortnightly (26), quarterly (4) and weekly (52).
The selector does two things: it divides the annual rate by the number of periods, and
it multiplies the term by the same number. So $200,000 at 5.5% over thirty years
becomes $1,135.58 a month across 360 payments, $523.86 a fortnight across 780 payments,
or $261.88 a week across 1,560 payments.

Note the assumption underneath: the annual rate is nominal and compounds once per payment
period. A nominal 5.5% paid monthly is an effective 5.641% a year; paid fortnightly it is
5.648%; paid weekly it is 5.651%. More frequent compounding means more interest over the
same nominal rate, and the tool reflects that — the same loan costs $208,808.08 in total
interest paid monthly and $208,610.48 paid fortnightly.

## Worked example 1 — $200,000 at 5.5% over 30 years, monthly

| Tool output | Value |
|---|---|
| Payment per period | $1,135.58 |
| Total interest | $208,808.08 |
| Total repaid | $408,808.08 |
| Periods to pay off | 360 (30 years) |
| Payoff time | December 2056 |
| Interest in the first year | $10,932.76 |
| Principal in the first year | $2,694.18 |

The first four periods of the schedule:

| # | Payment | Interest | Principal | Balance |
|---|---|---|---|---|
| 1 | $1,135.58 | $916.67 | $218.91 | $199,781.09 |
| 2 | $1,135.58 | $915.66 | $219.91 | $199,561.17 |
| 3 | $1,135.58 | $914.66 | $220.92 | $199,340.25 |
| 4 | $1,135.58 | $913.64 | $221.94 | $199,118.32 |

Twelve payments of $1,135.58 come to $13,626.94. Of that, $10,932.76 is interest and
$2,694.18 is principal: four dollars in five of your first year go to the lender. By
year three the split has moved, and it keeps moving — which is why an early extra
payment is worth more than a late one.

## Worked example 2 — the same loan with $200 extra a month

| Tool output | Without extra | With $200 extra |
|---|---|---|
| Payment per period | $1,135.58 | $1,335.58 |
| Total interest | $208,808.08 | $138,639.78 |
| Total repaid | $408,808.08 | $338,639.78 |
| Periods to pay off | 360 (30 years) | 254 (21 years) |
| Payoff time | December 2056 | February 2048 |
| Interest in the first year | $10,932.76 | $10,871.32 |
| Principal in the first year | $2,694.18 | $5,155.61 |
| Interest saved | — | $70,168.30 |

The extra payment does not lower the rate. It lowers the balance the rate is applied to,
so the saving compounds. In year one the extra $200 cuts the interest bill by $61.44 and
adds $2,461.43 to principal. Across the loan, $50,800 of extra payments (254 periods at
$200) removes $70,168.30 of interest and brings the payoff forward by 8.83 years.

Look closely at the first-year interest line: it barely moves, from $10,932.76 to
$10,871.32. That is not a rounding error, it is the shape of the effect. In year one the
balance is still near the original principal, so the rate applies to nearly the same
amount; the benefit shows up in the balance you carry into year two, and in the interest
you never pay across the remaining nine years.

The affordability check happens outside this tool, because the tool prices the loan and
not your business. The [break-even calculator](/tools/break-even-calculator/) shows how
much of a monthly payment your margin can carry before the month turns negative, and
the [profit margin calculator](/tools/profit-margin-calculator/) shows the other route —
what a small price change does to the revenue that services the same loan.

## Edge cases

**Interest rate of 0.** The tool switches to the P ÷ n branch and prints $555.56 a month
on a $200,000, thirty-year loan, $0.00 of interest and $200,000.00 repaid. But
360 × $555.56 is $200,001.60. The total comes from the exact unrounded payment, so the
displayed rows will not multiply back to the displayed total. The same appears on a
$1,000, one-year, 0% loan: $83.33 × 12 is $999.96 against a $1,000.00 total.

**Principal of 0.** Every field reads $0.00, the periods line reads 0, and the payoff
time reads the current month. The tool does not flag the input as invalid, so check the
principal before trusting anything else on the page.

**A thirty-year weekly loan.** The schedule builder stops after 1,200 periods. A weekly
thirty-year loan needs 1,560 payments, so the tool reports payoff in 1,200 periods, 23
years, with $192,619.94 of total interest and a balance of $78,369.34 still outstanding at
the cut-off. The same loan run to completion costs $208,525.78 in interest. A fortnightly
loan over thirty years needs 780 periods, inside the cap, and reports $208,610.48
correctly. If a weekly schedule matters to you, read the outstanding balance line: a
non-zero balance at the end of the schedule means the loan did not amortize away inside
the tool's own limits.

**The payoff date is measured from today.** There is no loan start-date field. The tool
takes the number of periods, converts it to months, and adds them to the current date.
Your real payoff date is that many months after your first payment, which is months
earlier than the tool shows.

## Rounding and precision

- The calculation runs at full double precision. Rounding happens at print time only,
  never inside the loop.
- Currency rows print with two decimals and a dollar sign.
- The final payment is trimmed to the remaining balance, but the row still shows the
  scheduled payment. With the $200 extra, the last row shows $1,335.58 while the actual
  final payment is $738.54. The payment column is the plan, not always the bill.
- The loop stops once the balance is under half a cent, so the last payment can leave a
  fraction of a cent unpaid.
- Periods to pay off shows whole years, so 254 periods reads as 21 years, while the
  time-saved line keeps two decimals and reads 8.83 years.
- The displayed payment always includes the extra payment; the base payment is not shown
  separately.
- The rate field accepts a minimum of 0, and a blank rate is read as 0, which switches
  the tool to the interest-free branch rather than raising an error.

## What this tool does not cover

- **No fees.** Origination, arrangement, appraisal, registration and mortgage insurance
  are not in the payment. Add them to the principal or to your monthly cash need.
- **No insurance.** Property, life and payment cover are separate cash flows.
- **No adjustable-rate modelling.** The rate is fixed for the whole schedule. For a
  variable rate, rerun the tool at the rate you expect to pay and compare the payoff
  dates.
- **No early-closure penalties or notice periods.** If overpaying costs a fee or needs
  sixty days' notice, subtract that from the $70,168.30 saving before you commit.
- **No tax.** Interest on a loan used for business is generally deductible against the
  business income you report, and the IRS page on deducting business expenses is where
  that rule lives. The tax benefit is not in these numbers. It also changes what you
  report, which changes your quarterly estimate — see
  [self-employment tax and quarterly estimates](/guides/self-employment-tax-guide/).
- **No interest-only periods, offset accounts, refinancing break-even or settlement
  figures.**
- **No missed-payment scenarios.** The schedule assumes every payment lands on time.

For a business-purpose loan the same arithmetic matters twice, so keep the records
straight: the IRS recordkeeping page sets out how long you hold the loan agreement, the
invoices the money funded and the payment records, and the IRS estimated-taxes page
covers the quarterly consequence. If the loan funds a hire rather than equipment, the
[payroll cost guide](/guides/payroll-cost-guide/) shows the monthly outflow the loan is
supposed to cover.

:::faq
Q: Does the payment include fees, insurance and setup costs?
A: No. The tool works from principal, rate, term and frequency only. Origination fees,
mortgage insurance and property tax have to be added by hand, usually to the monthly cash
need rather than to the principal.
Q: Why does the total repaid not equal the payment multiplied by the number of periods?
A: Because the total is computed from the exact unrounded payment, while the displayed
payment is rounded to cents, and the final payment is trimmed to the remaining balance.
A 0% loan shows this most clearly: $83.33 a month across twelve months is $999.96
against a $1,000.00 total.
Q: What happens if I set the rate to 0?
A: The tool divides the principal by the number of periods instead of using the annuity
formula, so the payment is $555.56 on a $200,000, thirty-year loan and the interest line
reads $0.00. The arithmetic is right; the payment-to-total mismatch from the rounding
above is what trips people up.
Q: Does it model an adjustable-rate mortgage?
A: No. The rate is fixed across the whole schedule. To sanity-check a variable loan, run
the tool at a pessimistic rate and at the rate you expect, then compare the two payoff
dates and the two interest totals.
Q: Can I trust the payoff date it reports?
A: Use it as a duration, not a date. It is measured from today rather than from your
first payment, so the real payoff lands months earlier. For a business loan, a fixed
payment you can cover every month is the number to plan against, and the
[break-even calculator](/tools/break-even-calculator/) shows whether the extra principal
fits inside your margin.
:::

:::sources
- [IRS — Deducting business expenses](https://www.irs.gov/businesses/small-businesses-self-employed/deducting-business-expenses)
- [IRS — Recordkeeping requirements for business](https://www.irs.gov/businesses/small-businesses-self-employed/recordkeeping)
- [IRS — Estimated taxes for self-employed](https://www.irs.gov/businesses/small-businesses-self-employed/estimated-taxes)
:::
