---
title: SLA Error Budgets: How to Set and Negotiate a Target
slug: sla-error-budget-guide
kind: guide
category: devops
tools: sla-uptime-calculator
summary: How to pick and negotiate an SLA target: 99.9% allows 43.2 minutes of downtime a month and a 14.4x burn rate pages on-call.
published: 2026-11-30
updated: 2026-12-18
---
A target of 99.9% looks like precision and behaves like a rounding error. It allows 43.2
minutes of downtime in a 30-day month, and on a 10-million-request service it allows 10,000
failed requests. Choosing that number is a negotiation, and the terms you agree on the
exclusions, the window and the remedy decide more than the target does.

The two things most worth getting right are the burn-rate policy you page on and the sentence
that says whether a dependency's outage counts against you. Get the second one wrong and a
good month can still breach.

## Budget arithmetic to have in the room

The error budget is the share of time or requests the service is allowed to fail. For a target
S of 99.9% over a 30-day window:

```
window minutes      = 30 x 24 x 60          = 43,200 min
error budget        = (1 - 0.999) x 43,200  =     43.2 min
allowed failures    = 0.001 x 10,000,000 requests = 10,000 requests/month
```

| Target | Budget per 30 days | Budget per 90 days | Allowed failures per 10M requests |
|---|---|---|---|
| 99.0% | 432 min (7 h 12 min) | 1,296 min | 100,000 |
| 99.9% | 43.2 min | 129.6 min | 10,000 |
| 99.99% | 4.32 min | 12.96 min | 1,000 |

The [SLA uptime calculator](/tools/sla-uptime-calculator/) runs this for any target and window,
which is the fastest way to turn "we are nearly always up" into a number a customer can
compare against.

## Choosing the window before choosing the target

| Window | Budget at 99.9% | What it does to behaviour |
|---|---|---|
| 28-day rolling | 40.32 min | Smooths month-end artefacts, awkward to reconcile with invoices |
| Calendar month | 43.2 min | Matches billing cycles, but a bad month cannot be split |
| Quarterly | 129.6 min | Forgives one incident, hides chronic partial failure |
| Yearly | 525.6 min | Only where users accept an annual outage |

The choice of window is a negotiation about who carries the risk of clustering. A calendar month
lets one bad afternoon consume a quarter of the year's budget. A rolling window gives the
buyer a reset every 28 days but leaves you unable to bill on calendar months.

## Four levers you actually negotiate

| Lever | What you want | What the other side will ask for | Cost of conceding |
|---|---|---|---|
| Measurement window | 28-day rolling | Calendar month | Up to 2.88 min of extra budget |
| Dependency failures | Included | Excluded | The largest single lever, either way |
| Valid request | Any real user request | Only requests meeting a definition | Can exclude exactly your worst traffic |
| Remedy | Service credit, capped | Termination right | Credits paid do not repair the record |

The dependency row is the one that decides the contract. Excluding upstream outages protects
you during your provider's worst week and leaves your customer holding an outage you did not
cause and cannot fix. Including them is honest, and it obliges you to track a dependency list
so you can show which failures were upstream.

Treat every valid-request definition as a trap door. "Valid requests exclude bots, scanners and
health checks" sounds reasonable until you notice that 40% of your traffic is a bot and the
error budget only covers the other 60%.

## Choosing the target from the business, not from a round number

Three inputs decide a defensible target: what an hour of downtime costs the business, how long
your detection and response floor is, and how much of your failure surface you do not control.

Worked example: a checkout service where the business states that an hour of downtime costs
$4,000. Detection is 15 minutes and the shortest safe rollback is 20 minutes, so the practical
floor is 35 minutes of error time per incident. The business can absorb one such incident a
quarter before it starts losing customers.

```
cost per minute of downtime = 4,000 / 60        = $66.67
one incident (35 min)        = 35 x 66.67        = $2,333
quarterly budget if one incident is acceptable = $2,333
target = 1 - (2,333 / (90 x 24 x 60 x 66.67))    = 1 - (2,333 / 8,640,000) = 0.99973
```

Result: a target near 99.97%, which no customer would find round and no engineer would
defend. That is the point. Ask for a quarterly review of the target instead of a monthly
promise, and state the detection floor in the contract so the numbers are interpretable.

If your business cannot price an hour of downtime, fall back to the mean time between
incidents you have actually survived, and set the target at twice the worst month you have
had.

## Burn-rate policy: how you detect the breach before the month ends

A budget is spent gradually, so alerting cannot wait for the month to close. The standard
approach is multi-window, multi-burn-rate alerting, which the SRE workbook sets out in detail.
For a 30-day window at a 99.9% target, the budget is 43.2 minutes, or 1.44 minutes per day.

| Long window | Short window | Burn rate | Budget consumed | Instantaneous error rate | Action |
|---|---|---|---|---|---|
| 1 hour | 5 min | 14.4x | 2% in 1 hour | 1.44% | Page |
| 6 hours | 30 min | 6x | 5% in 6 hours | 0.60% | Page |
| 1 day | 2 hours | 3x | 10% in 1 day | 0.30% | Ticket |
| 3 days | 6 hours | 1x | 10% in 3 days | 0.10% | Ticket |

```
page at 14.4x on the 1h window:  0.02 x 43.2 min = 0.864 min = 51.8 s of error in that hour
51.8 s / 3600 s                                     = 1.44% instantaneous error rate
page at 6x on the 6h window:      0.05 x 43.2 min = 2.16 min of error across 6 hours
2.16 min / 6                                       = 0.36 min/h = 0.60% instantaneous rate
```

Result: with a 14.4x burn rate, the page fires when roughly 1.44% of requests fail for an
hour. The [percentage calculator](/tools/percentage-calculator/) converts the budget into the
share of requests it represents, and the [unit converter](/tools/unit-converter/) turns the
43.2-minute budget into seconds for a dashboard.

Two rules make this work. Both windows in a pair must breach before you page, so a 5-minute
blip does not wake anyone if the hour average is healthy. And a burn-rate page is a request to
act now, not a statement that the SLO has already failed.

## Common mistakes

- **Promising a target your detection cannot support.** With 30 minutes of detection, half a
  43.2-minute budget is gone before anyone knows. Measure your real detection time first.
- **Excluding dependencies and calling it reliability.** If your largest outage sits with a
  provider, an exclusion clause converts your worst month into a warranty you cannot invoke.
- **Alerting on a single window.** One window either flaps on short bursts or misses a fast
  burn that a longer window smooths away.
- **Letting service credits define availability.** If a credit can restore compliance, the
  contract sells the same reliability twice and your dashboard stops matching reality.
- **Picking the target because it is a round number.** 99.9% is a habit, not a decision. Start
  from what the business can absorb and work backwards.

## Reviewing and enforcing

A target that is never revisited becomes a historical figure. Review it quarterly against the
actual burn rate, and record the outcome of every incident against the budget. The
[on-call rotation guide](/guides/on-call-rotation-guide/) covers the staffing side of a page,
and the [availability tiers comparison](/compare/sla-availability-tiers/) sets out what the
tier names mean when a customer quotes them back to you.

The SRE book is explicit that error budgets work only when the consequences are real:
exhausting the budget should slow down releases and change priorities. Without that
consequence, the budget is a number on a slide.

:::faq
Q: How much downtime does a 99.9% target allow?
A: 43.2 minutes over 30 days, 129.6 minutes over 90 days, and 10,000 failed requests for every
10 million requests served.
Q: What burn rate should page the on-call engineer?
A: 14.4x sustained over a 1-hour window with a confirming 5-minute window, which equals a 1.44%
instantaneous error rate for a 99.9% target.
Q: Should an outage at my cloud provider count against my SLA?
A: Decide deliberately and write it down. Including it needs a dependency list and a
pass-through credit; excluding it protects you and leaves your customer exposed.
Q: What target fits a small internal tool nobody outside the company uses?
A: Measure the last six months of actual downtime and set the target at twice your worst
month. Internal tools rarely need a contractual number at all.
Q: Who should approve the target?
A: The business owner who can price an hour of downtime, the engineer who owns detection and
rollback, and whoever signs the contract. If one of the three disagrees, the target is not
agreed yet.
:::

:::sources
- [Google SRE Book — Service Level Objectives](https://sre.google/sre-book/service-level-objectives/)
- [Google SRE Workbook — Implementing SLOs](https://sre.google/workbook/implementing-slos/)
- [Google SRE Workbook — Alerting on SLOs](https://sre.google/workbook/alerting-on-slos/)
- [Google SRE Book — Postmortem Culture: Learning from Failure](https://sre.google/sre-book/postmortem-culture/)
:::
