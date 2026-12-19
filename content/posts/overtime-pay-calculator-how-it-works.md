---
title: How the Overtime Pay Calculator Multiplies Your Rate
slug: overtime-pay-calculator-how-it-works
kind: tool
category: career
tools: overtime-pay-calculator
summary: At 25 an hour with 8 overtime hours, a week pays 1,300.00 for 48 hours. Here is exactly how the multiplier is applied and what it never covers.
published: 2026-12-18
updated: 2026-12-18
---
The [overtime pay calculator](/tools/overtime-pay-calculator/) multiplies your hourly rate by a multiplier and multiplies that by the extra hours. At 25 an hour with 8 overtime hours at 1.5 times, one week pays 1,300.00 for 48 hours worked. The multiplier applies to the hourly rate only, never to the week's total pay, and the tool holds no overtime threshold of its own.

## What actually runs

```
base   = rate * regularHours
ot     = rate * multiplier * overtimeHours
dt     = rate * 2 * doubleHours
total  = base + ot + dt
hours  = regularHours + overtimeHours + doubleHours
eff    = hours ? total / hours : 0
premium = ot + dt
month  = total * weeks / 12
year   = total * weeks
```

Every input is read with a fallback, so a blank box becomes 0 and the multiplier falls back to 1.5. Double time is hard-wired at twice the rate, because the multiplier field is for premium hours only.

## The six inputs

| Input | Label and unit | Typical value | If you get it wrong |
|---|---|---|---|
| ot-rate | Hourly rate, per hour, min 0, step 0.5 | 25 | Zero gives 0.00 everywhere; a decimal like 22.75 is accepted and carried exactly |
| ot-regular | Regular hours per week, min 0, step 0.5 | 40 | Entering 48 puts all 48 hours at straight time and the overtime pay collapses to 0.00 |
| ot-weeks | Weeks per year, min 1, max 52, step 1 | 52 | 52 assumes no unpaid leave; 48 drops the annual figure by 8 weeks of pay |
| ot-extra | Overtime hours per week, min 0, step 0.5 | 8 | This is already the premium part; entering 48 instead of 8 multiplies the pay by six |
| ot-mult | Overtime multiplier, min 1, max 4, step 0.05 | 1.5 | 1 gives straight time for premium hours, so the premium tile shows pay but no extra |
| ot-double | Double-time hours per week, min 0, step 0.5 | 0 | Double time is always 2 times, so there is no field to change it |

The form is split into a Base section and an Extra hours section, and every field recalculates as you type.

## Worked example 1: a week with 8 overtime hours

Inputs: rate 25, regular hours 40, overtime hours 8, multiplier 1.5, double hours 0, weeks 52.

```
base  = 25 * 40        = 1,000.00
ot    = 25 * 1.5 * 8   =   300.00
dt    = 25 * 2 * 0     =     0.00
total = 1,000 + 300    = 1,300.00
hours = 40 + 8 + 0     =    48 h
eff   = 1,300 / 48     =    27.08
month = 1,300 * 52 / 12 = 5,633.33
year  = 1,300 * 52     = 67,600.00
```

The tile labelled "Overtime premium" shows 300.00, and that number needs care. It is the pay for the 8 premium hours, not the surplus above straight time. The surplus is 300.00 − 25 × 8 = 100.00, so the label "extra earned per week" describes the intent of the field rather than the arithmetic.

The effective hourly rate of 27.08 is the other figure to read twice. It divides the whole weekly pay by every hour worked, regular and premium, so it sits below 32.50. That 32.50 is the rate you would charge a client for all 48 hours at 25 an hour plus a 30% uplift. An employer paying 1,300.00 for 48 hours of work is buying an hour of labour at 27.08, not 25.

## Which base the multiplier applies to

The multiplier multiplies the hourly rate, never the weekly pay. Applying it to the total instead gives 1,300.00 × 1.5 = 1,950.00, which is 650.00 more than the tool reports, and it double-counts the 40 regular hours that were never premium in the first place. The same applies to double time: 25 × 2 × 4 = 200.00 for four hours, not 1,300.00 × 2.

## Worked example 2: the edges

- A multiplier of 1.0 gives ot = 25 × 1 × 8 = 200.00, total = 1,200.00, eff = 25.00 and a premium tile of 200.00. The premium pay equals straight time for those hours, so the surplus above straight time is 0.00.
- With 0 regular hours and 10 overtime hours, base = 0.00, ot = 375.00, total = 375.00, hours = 10, eff = 37.50, month = 1,625.00, year = 19,500.00. The effective rate rises above the base rate because every hour carried the premium.
- With a rate of 0, every figure prints 0.00, including the effective rate, so the tiles confirm the arithmetic is running.
- Adding double time changes two lines at once. At rate 30, with 40 regular hours, 8 overtime hours at 1.5 and 4 double hours, the three pay lines are base 1,200.00, ot 360.00 and dt 240.00. They add up to 1,800.00 for 52 hours, an effective 34.62, a premium of 600.00 and 93,600.00 for the year.

## Daily thresholds and weekly thresholds

The tool takes the split between regular and premium hours as given, so the threshold question is yours to answer. Take 6 days of 9 hours, 54 hours in a week, at rate 30. Under a weekly threshold of 40 hours, 40 hours are straight time and 14 hours are premium: 1,200.00 + 630.00 = 1,830.00. Under a daily threshold of 8 hours, 48 hours are straight time and 6 hours are premium: 1,440.00 + 270.00 = 1,710.00. The two rules differ by 120.00 for the same 54 hours.

Those two shapes are not interchangeable. In the United States, the federal rule for covered non-exempt employees uses an overtime threshold of 40 hours in a workweek. The premium rate is one and a half times the regular rate, and the overtime premium is reported as wages on Form 941. Several states add daily overtime rules and double-time rules on top of that, and other countries set their own thresholds and premium rates. Rules differ by jurisdiction, by employment grade and by contract, so check your own official source before relying on any multiplier. The [overtime compliance guide](/guides/overtime-compliance-guide/) shows how those rules are usually written down.

## Rounding and precision

All figures print with two decimals, and the rounding happens only at display time. The monthly average divides by 12, so 67,600.00 ÷ 12 = 5,633.33, and multiplying that printed figure by 12 gives 67,599.96, four cents under the annual total of 67,600.00. The same applies to the effective rate: 1,300 ÷ 48 = 27.0833, which prints as 27.08. The stored values keep full precision, so no error accumulates between the tiles and the breakdown table, and the total per week always equals the sum of the three pay lines.

## What this tool does not cover

- No threshold logic. It never decides which hours are premium; you supply the split.
- No taxes, no withholding and no deductions. The W-4 certificate sets withholding on gross pay, so the figures here are pre-withholding. The [payroll calculator](/tools/payroll-calculator/) covers the deduction side.
- No shift, weekend, holiday or on-call premium. Enter those hours as overtime with a matching multiplier, for example 1.25 for a 25% weekend premium.
- No time off in lieu, no salaried staff and no unpaid leave, and weeks per year is capped at 52.
- No pay frequency other than weekly, monthly average and annual.
- No jurisdiction check. The multiplier is a number you enter, not a legal rate.

:::faq

Q: Is 1.5 times the legal overtime rate everywhere?
A: No. It is the common contractual and US federal premium for covered non-exempt employees, but states and countries set their own thresholds and rates, so verify with your official source.

Q: Why does the overtime premium tile show 300.00 when the extra is only 100.00?
A: The tile reports the pay of the premium hours, which is 25 × 1.5 × 8 = 300.00. The surplus above straight time is 300.00 − 200.00 = 100.00.

Q: What if I do 8 hours a day for 6 days?
A: Enter 40 regular hours and 14 overtime hours for a weekly threshold. A daily threshold of 8 hours means 48 regular hours and 6 overtime hours, which pays 120.00 less at rate 30.

Q: Does the monthly figure match the annual figure?
A: Not exactly. The monthly average of 5,633.33 multiplied by 12 gives 67,599.96, while the annual total is 67,600.00, because the monthly number is rounded for display only.

Q: How do I price a delivery job that includes evening work?
A: Add the premium hours to the regular hours, then price the work with the [freelance rate calculator](/tools/freelance-rate-calculator/) and compare the two options in the [employee versus contractor comparison](/compare/employee-vs-contractor/).
:::

:::sources
- [IRS — Form 941, Employer's Quarterly Federal Tax Return](https://www.irs.gov/forms-pubs/about-form-941)
- [IRS — Form W-4, Employee's Withholding Certificate](https://www.irs.gov/forms-pubs/about-form-w-4)
- [IRS — Recordkeeping requirements for business](https://www.irs.gov/businesses/small-businesses-self-employed/recordkeeping)
:::
