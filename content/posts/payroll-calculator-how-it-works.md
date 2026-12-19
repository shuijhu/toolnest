---
title: How the Payroll Calculator Splits Gross From Net
slug: payroll-calculator-how-it-works
kind: tool
category: career
tools: payroll-calculator
summary: The payroll calculator runs one subtraction: gross minus tax, Social Security and other deductions. Here is the exact arithmetic, every field, and where a flat rate drifts from a payslip.
published: 2026-12-15
updated: 2026-12-15
---
The payroll calculator turns a gross pay figure into a take-home figure with one subtraction: gross minus tax, minus Social Security, minus whatever else you deduct. Read the limitation before the numbers: this is a planning estimator built on flat percentage rates, not a payroll system. Real withholding comes from your Form W-4, your filing status, your state and local taxes, and the tax year in force, so every figure it prints is an estimate rather than a payslip.

It is still worth the two minutes. Run your real figures through the [payroll calculator](/tools/payroll-calculator/), then put two packages on the same take-home basis with the [job offer comparison tool](/tools/job-offer-comparison/).

## The formula the tool actually runs

Nine lines, no branching beyond a zero check:

```
periods    = payments per year from the frequency list (1, 12, 52, 260, 2080)
gross      = the gross amount you type for ONE period
tax        = gross x income tax rate / 100
ss         = gross x social security rate / 100
net        = gross - tax - ss - other deductions
annual gross = gross x periods
annual net   = net x periods
employer cost = annual gross x (1 + employer contribution rate / 100)
effective take-home rate = (net / gross) x 100
```

Nothing here reads a tax table, a bracket, or a wage cap. The rates you type are applied to every dollar of gross.

## Every input, field by field

| Field | Unit and default | If you get it wrong |
|---|---|---|
| Pay frequency | Payments per year: 1, 12, 52, 260, 2080 | Every annual figure scales by it |
| Gross amount per period | One period of gross pay; 60,000 | Everything else scales from it |
| Income tax rate (%) | Flat rate on gross; 20 | Moves the take-home line one for one |
| Social security (%) | Flat rate on gross; 7.5 | No wage-base cap is applied |
| Other deductions per period | Fixed deduction each period; 0 | Must be per period, not annual |
| Employer contributions (%) | Applied to annual gross; 15 | Does not change your net pay |

The Per hour option uses 2,080 hours, which is 40 hours across 52 weeks. At $35 an hour that is $72,800.00 a year; work 37.5 hours a week instead and the same $35 produces $68,250.00. The tool assumes a full-time year with unpaid holidays included.

## The deduction stack: three lines, not nine

The form asks for three deductions, not a list. Income tax and Social security are rates on gross. Everything else goes into Other deductions per period, including retirement contributions, health insurance premiums, union dues and student-loan repayments.

Three real deductions have no field of their own. Medicare has no separate line, so fold it into the Social security rate or into the tax rate, and check your rate against the IRS pages in the sources below. Federal unemployment, state unemployment and state income tax are absent entirely. And because the tool applies your percentage to every dollar of gross, it ignores the Social Security wage base the IRS applies each year, so a high earner and a low earner get the same effective deduction.

The employer contribution rate feeds only the employer cost row. The employer's Social Security and Medicare match is reported on the employer's Form 941, and its annual federal unemployment return is Form 940, both listed below. For the employee-versus-contractor comparison that follows from this figure, see the [employee versus contractor comparison](/compare/employee-vs-contractor/).

## How the effective take-home rate is derived

The effective take-home rate is the most quoted line on the tool and the most misread. It is net divided by gross, and it is labelled "Effective take-home rate" for a reason: it already includes Social Security and every other deduction. At a 20% tax rate, a 7.5% Social Security rate and no other deductions, the line reads 72.5%.

That is the share of gross that reaches you, not a tax rate. The 27.5% that leaves your pocket is the complement, and you have to subtract it yourself. When you convert a salary to an hourly freelance rate, use the net figure, not the gross one; the [freelance rate calculator](/tools/freelance-rate-calculator/) does that conversion with unpaid time and business costs included.

## Weekly, monthly, biweekly: choosing the frequency

The frequency list holds five values: Per year (1 payment), Per month (12), Per week (52), Per day (260) and Per hour (2,080). The input is always gross for one period, and the tool multiplies up by the number of periods.

The point most people miss is that the arithmetic is linear, so the frequency choice changes the per-period number and the rounding, not the annual answer. For a $78,000 salary at 20% tax and 7.5% Social Security:

| Frequency entered | Gross per period | Net per period | Annual net |
|---|---|---|---|
| Per year | $78,000.00 | $56,550.00 | $56,550.00 |
| Per month | $6,500.00 | $4,712.50 | $56,550.00 |
| Per week | $1,500.00 | $1,087.50 | $56,550.00 |

Biweekly is the gap. There is no 26-payment option, so a biweekly payslip has no direct setting. Enter the annual gross of $78,000 with Per year and divide the annual take-home of $56,550.00 by 26 to get $2,175.00 per cheque. Enter the $3,000 biweekly gross and leave it on Per week, and the tool annualises 52 payments and reports $113,100.00, exactly double.

## Worked example: $35 an hour

Enter $35 an hour with the Per hour option, a 20% income tax rate, a 7.5% Social Security rate, no other deductions and a 15% employer contribution rate.

| Line | Amount |
|---|---|
| Gross per hour | $35.00 |
| Income tax at 20% | $7.00 |
| Social Security at 7.5% | $2.63 |
| Net take-home per hour | $25.38 |
| Effective take-home rate | 72.5% |
| Annual gross | $72,800.00 |
| Annual take-home | $52,780.00 |
| Employer cost per year | $83,720.00 |

The employer spends $83,720.00 for a $72,800.00 salary, and the employee's $35 an hour is $25.38 an hour after tax and Social Security. To price the same hours as freelance work, feed the $52,780.00 annual take-home into the rate calculator rather than the gross.

## Edge cases: boundaries the tool does not guard

Enter $999.99 gross per week over 52 weeks at 20% tax and 7.5% Social Security. The per-period net is $724.99275, printed as $724.99, and the annual net is $37,699.62. Multiply the printed weekly figure by 52 and you get $37,699.48, fourteen cents lower. The annual number is built from the unrounded value, not from the rounded one.

Deductions larger than net: with $1,500 gross per week and $2,600 of other deductions per period, the net per period is −$1,512.50 and the annual take-home is −$78,650.00, with an effective rate of −100.8%. The tool accepts it without a warning because it never checks whether the deduction is plausible.

Zero gross: with no gross pay and $50 of other deductions, the net per period is −$50.00 and the annual take-home is −$600.00, while the effective rate reads 0.0% because the division is guarded when gross is zero. A rate of 0.0% next to a negative take-home figure is a guard, not an answer.

## Rounding and precision

All arithmetic runs in double-precision floating point, and nothing is rounded until it is displayed. Money is printed with two decimals and thousands separators, and the effective take-home rate with one decimal, so 72.46% prints as 72.5%.

The rule that matters is where the rounding happens. Annual figures are multiplied from the unrounded per-period value and rounded once at the end. A monthly example makes it visible: $1,999.99 gross per month at the same rates gives $1,449.99 per month and $17,399.91 a year, while twelve printed months come to $17,399.88, three cents apart. Never rebuild an annual figure by multiplying what you read on screen.

## What this tool does not cover

- **No real withholding.** No W-4 elections, filing status, brackets, allowances, credits or state and local tax.
- **No Medicare line and no wage-base cap.** Social Security is applied as a flat percentage to all gross.
- **No retirement or insurance fields.** Both go into one "other deductions" box, per period.
- **No pre-tax versus post-tax treatment.** Every deduction is taken after tax, so a 401(k) contribution lowers the net without lowering the tax, which is the opposite of how a real pre-tax contribution behaves.
- **No overtime, bonus or commission logic.** Enter a larger gross, and use the [overtime pay calculator](/tools/overtime-pay-calculator/) to size the hours first.
- **No benefits valuation** in the employer cost figure, which is gross plus a flat percentage and nothing more.
- **No tax or financial advice.** Confirm any figure that matters against the IRS pages below or your payroll provider.

:::faq
Q: Is the take-home figure exact?
A: No. It applies flat rates to gross. Real payroll uses tax brackets, W-4 elections, deductions and per-year wage caps, so the true figure can differ. Use it to compare two options, not to predict a bank deposit.
Q: Should Medicare go in the tax rate or the Social security rate?
A: It has no field of its own, and the two FICA halves are administered together, so put it in the Social security rate if you want the deduction stack labelled correctly. Keep the rate realistic, since the tool applies it to all gross without the annual wage cap.
Q: I am paid biweekly. How do I enter that?
A: There is no 26-payment option. Enter the annual gross with Per year, then divide the annual take-home by 26: $78,000 gross gives $56,550.00 a year, or $2,175.00 per biweekly cheque. Leaving a biweekly gross on Per week doubles every annual figure.
Q: Where do retirement contributions and health insurance go?
A: Into Other deductions per period, and they must be converted to one period first. A $6,600 annual premium on monthly pay is $550 per month, not $6,600.
Q: Does the employer contribution rate change my take-home?
A: No. It only feeds the employer cost row. The take-home figures come from gross, the two rates and the other deductions, and the employer rate never touches them.
:::

:::sources
- [IRS — Form W-4, Employee's Withholding Certificate](https://www.irs.gov/forms-pubs/about-form-w-4)
- [IRS — Form 941, Employer's Quarterly Federal Tax Return](https://www.irs.gov/forms-pubs/about-form-941)
- [IRS — Form 940, Employer's Annual Federal Tax Return](https://www.irs.gov/forms-pubs/about-form-940)
- [IRS — Form 1040, U.S. Individual Income Tax Return](https://www.irs.gov/forms-pubs/about-form-1040)
- [IRS — Self-employment tax (Social Security and Medicare)](https://www.irs.gov/businesses/small-businesses-self-employed/self-employment-tax-social-security-and-medicare-taxes)
:::
