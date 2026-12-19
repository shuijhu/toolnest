---
title: How the SLA Calculator Turns a Target Into a Budget
slug: sla-uptime-calculator-how-it-works
kind: tool
category: devops
tools: sla-uptime-calculator
summary: A 99.9% target allows 43.2 minutes of downtime a month. Here is the exact arithmetic, the burn rate and the rounding behind every number the page prints.
published: 2026-12-17
updated: 2026-12-17
---
Most "nines" talk hides the only number that matters: how long your service is allowed to be
broken. This page shows the arithmetic the [SLA uptime calculator](/tools/sla-uptime-calculator/)
runs, so you can reproduce any figure it prints by hand and argue with a customer using the
same numbers. The [availability tier comparison](/compare/sla-availability-tiers/) works
through what each tier buys you in practice.

Three results fall out of that arithmetic: the downtime your target permits in the measurement
window, the number of failed requests that allowance represents, and how fast a burn rate spends
it. One assumption is worth checking before you quote any of it: a "month" here is exactly 30 days
and a "year" exactly 365 days.

## The four inputs

| Input | Typical value | What it drives | If you get it wrong |
|---|---|---|---|
| Uptime target (%) | 99.9 | Every figure below | Above 100 the allowance goes negative; the page does not clamp the value |
| Measured over | 1 month (30 days) | Which period the allowance covers | Calendar months are not used, so a 31-day month is 3.2% tighter than the tool assumes and a 28-day February is 7.1% looser |
| Requests per month | 1,000,000 | The failed-request row only | The count is not rescaled when you switch the period |
| Current incident impact (%) | 10 | The two burn-rate rows | It is a multiplier, not a percentage of downtime: 10 means you are spending ten times too fast |

The last field is the one people misread. Its label says "impact", but the code treats the number
as a multiple of the sustainable rate, so the same 10 means something different in a day window
than in a year window.

## The formulas

Everything on the page comes from eight lines of arithmetic:

```
period_seconds = { day: 86400, week: 604800, month: 2592000, year: 31536000 }

unavailability  = 1 - target / 100
down_seconds    = period_seconds * unavailability
down_minutes    = down_seconds / 60
year_seconds    = 31536000 * unavailability
allowed_fails   = requests * unavailability
incident_min    = down_minutes / 4
consumed_pct    = min(100, burn * 100)
exhaust_seconds = period_seconds / burn      (0 when burn <= 0)
```

Two of those lines deserve a second look. `year_seconds` is always computed on a 365-day year, so
the "days / year" row does not change when you switch the measurement period — it is a constant
property of the target. And `incident_min` divides the allowance into four equal pieces on the
assumption of four incidents per period; it is a planning aid, not a measured figure.

Google's SRE book makes the same point in words. An error budget is the rate at which the SLO may
be missed, and the gap between the observed violation rate and that budget is what decides when
to slow down releases.

## Worked example: 99.9%, one month, a million requests, burn rate 10

```
unavailability = 1 - 99.9 / 100 = 0.001
down_seconds   = 2,592,000 * 0.001 = 2,592 s
down_minutes   = 2,592 / 60 = 43.2 min
allowed_fails  = 1,000,000 * 0.001 = 1,000 requests
incident_min   = 43.2 / 4 = 10.8 min
exhaust        = 2,592,000 / 10 = 259,200 s = 72.0 h
```

Here is what the page prints for those inputs:

| Row | Value |
|---|---|
| Allowed downtime | 43.2 min per month |
| Downtime as % of period | 0.1000% |
| Allowed downtime, seconds | 2,592 s |
| Allowed downtime, hours | 0.72 h |
| Downtime, days (yearly view) | 0.365 days / year |
| Allowed failures / month | 1,000 |
| Minutes per incident | 11 min |
| Budget burn rate | 10.0× |
| Error budget consumed | 100% |
| Time to exhaust at this burn rate | 72.0 h |

Read the last two rows together: at ten times the sustainable rate a 30-day budget is gone in 72
hours, three days into the window. The SRE Workbook's burn-rate table gives the same answer for a
99.9% target over 30 days — a rate of 10 exhausts the budget in 3 days, and a rate of 1,000 in 43
minutes, which is the 43.2 minutes this page shows at burn 1,000.

Two labels deserve a warning. "Error budget consumed" is a rate, not a running total: it is
`min(100, burn × 100)`, so it reports how fast you are spending, capped at 100%, and it says
nothing about the downtime you already had this month. Keep that total yourself; the
[percentage calculator](/tools/percentage-calculator/) does the subtraction in one field. "Minutes
per incident" splits the allowance into four equal pieces, so four incidents of 11 minutes each
would cost 44 minutes — more than the 43.2 you are allowed.

## Rounding and precision

Every line above runs on full floating-point values. Rounding happens once, at display time, and
each row uses its own rule, which is why two rows can look inconsistent.

| Row | Rounding rule | Example |
|---|---|---|
| Allowed downtime | hours with 2 decimals when the allowance is 60 min or more, otherwise minutes with 1 decimal | 43.2 min |
| Downtime, seconds | whole seconds | 2,592 s |
| Downtime, hours | 2 decimals | 0.72 h |
| Days per year | 3 decimals | 0.365 days / year |
| Allowed failures | whole requests, thousands separated | 1,000 |
| Minutes per incident | whole minutes | 11 min |
| Burn rate | 1 decimal | 10.0× |
| Budget consumed | whole percent, capped at 100 | 100% |
| Time to exhaust | hours with 1 decimal when 1 hour or more, otherwise minutes with 1 decimal | 72.0 h |

Three consequences follow. The per-incident row is the coarsest, because it rounds 10.8 to 11. The
days-per-year row rounds at three decimals, so 99.95% prints 0.182 days a year although the
underlying figure is 0.1825 — the printed number flatters you by 0.3%. And the primary row
switches unit at 60 minutes: a 99.99% target in a month shows "4.3 min", while the same target
over a year shows "52.6 min", both produced by the same rules.

## Worked example: the edge cases

| Input | What the page prints | Why |
|---|---|---|
| Target 100%, month, burn 10 | 0.0 min, 0 s, 0 failures, 0.000 days / year, exhaust 72.0 h | The allowance is genuinely zero, but the exhaustion figure depends only on the period and the burn rate, so it keeps printing. The SRE Workbook treats 100% as a target that leaves no room to change anything |
| Target 150% | −21,600.0 min, −1,296,000 s, −500,000 failures | Nothing clamps the input to 0–100. The form field carries a 50–100 range, but a typed or pasted 150 is used as-is |
| Burn rate 0 | Consumed 0%, time to exhaust "—" | The exhaustion line divides by the burn rate, so the code suppresses it at zero instead of printing Infinity |
| Requests 0 | 0 allowed failures, downtime unchanged | The request count scales the failed-request row only; it has no effect on the time-based allowance |

The negative numbers are the loudest possible signal that an input is wrong, and the page
deliberately does not hide them.

## What this tool does not cover

- **It does not choose your SLI.** The SRE Workbook treats the SLI as the ratio of good events to
  total events and asks you to start from what matters to users. This page takes a percentage as
  given.
- **It does not implement multi-window burn-rate alerting.** The Workbook's starting
  configuration pages at 14.4× over 1 hour and 5 minutes, and at 6× over 6 hours and 30 minutes.
  This page takes one multiplier and prints two derived numbers.
- **It does not apply exclusion rules.** Planned maintenance, client-side 4xx errors and
  single-region failures all count as downtime.
- **It does not use calendar months or years.** A 31-day month and a 28-day February are both
  treated as 30 days.
- **It does not track a running total** of what you have already spent this period.
- **It does not price the human cost of meeting a tight target.** Redundancy, failover drills
  and night-time cover are budget decisions, not arithmetic.

:::faq
Q: How many nines do I actually need?
A: It depends on who is affected and what a failure costs them, not on the number itself. For a
paid product with a support inbox, 99.9% (43.2 minutes a month) is the usual starting point,
99.95% halves that to 21.6 minutes, and 99.99% leaves 4.3 minutes.
Q: Why does 99.9% allow 43.2 minutes but the yearly view says 0.365 days?
A: Both describe the same 31,536 seconds of annual allowance: 31,536 ÷ 86,400 = 0.365 days, and
43.2 ÷ 60 = 0.72 hours. The two rows use different denominators, which is why the yearly number
looks smaller.
Q: The page says "Error budget consumed 100%". Have I used my whole budget?
A: No. That row is `min(100, burn × 100)`, so at burn rate 10 it reads 100% no matter how much
downtime you have actually accumulated. Use "Time to exhaust" to see how long the current rate can
continue, and track the real downtime separately.
Q: Can I use this to decide whether an incident fits inside the budget?
A: Yes, and that is the intended use. Add up the incident's downtime, compare it with the
allowance for your period, and subtract it from what remains. The
[percentage calculator](/tools/percentage-calculator/) takes the remaining allowance directly.
Q: Does the request count matter if my service is not measured in requests?
A: It only changes the "Allowed failures" row. If you measure availability as time up rather than
successful requests, leave that field alone and use the downtime and burn-rate rows. The SRE
Workbook's advice for a low-traffic service is to reconsider the SLI, not to inflate the request
count.
:::

:::sources
- [Google SRE Book — Service Level Objectives](https://sre.google/sre-book/service-level-objectives/)
- [Google SRE Workbook — Alerting on SLOs](https://sre.google/workbook/alerting-on-slos/)
- [Google SRE Workbook — Implementing SLOs](https://sre.google/workbook/implementing-slos/)
:::
