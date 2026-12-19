---
title: "SLA Availability Tiers: 99.9 vs 99.95 vs 99.99"
slug: sla-availability-tiers
kind: compare
category: devops
tools: sla-uptime-calculator
summary: 99.9% allows 43.2 minutes of downtime a month, 99.95% allows 21.6, and 99.99% allows 4.32. Here is what each tier costs to hold, and when to pick it.
published: 2026-12-13
updated: 2026-12-13
---
99.9%, 99.95% and 99.99% are three different businesses, not three points on a slider. In a
30-day month they allow 43.2 minutes, 21.6 minutes and 4.32 minutes of downtime. At 99.99% one
short restart spends the whole budget, so promise the tier your architecture holds on its worst
week, not the tier a competitor prints.

## The arithmetic

Everything else follows from one line of arithmetic:

```
monthly_budget_minutes = (1 - availability) * 30 * 24 * 60
yearly_budget_minutes  = (1 - availability) * 365 * 24 * 60
```

| Tier | Downtime per 30-day month | In seconds | Downtime per 365-day year |
|---|---|---|---|
| 99.9% | 43.2 min (43 min 12 s) | 2,592 s | 8 h 45 m 36 s |
| 99.95% | 21.6 min (21 min 36 s) | 1,296 s | 4 h 22 m 48 s |
| 99.99% | 4.32 min (4 min 19 s) | 259.2 s | 52 m 34 s |

The month matters. A 31-day month allows 44.64 minutes at 99.9%, 22.32 at 99.95% and 4.464 at
99.99%; a leap year allows 8.78 hours at 99.9%. Write the contract in hours per year, or state
the month length you are measuring against, and your outage reports will match it.

## What each tier buys

At 99.9% you get 43.2 minutes a month, and 8.76 hours across a year, roughly one working day
of downtime. A 30-minute incident fits, leaving 13.2 minutes. Two of them do not. A team at
this tier can absorb a failed Friday deploy and a network blip in the same month.

At 99.95% you get 21.6 minutes a month and 4.38 hours a year. The same 30-minute incident now
breaks the month by 8.4 minutes. This is why the step from 99.9 to 99.95 is larger than the
number suggests: the budget halves, so you can afford one incident a month instead of one
medium incident plus one small one, and the operational habit changes with it. An incident is no
longer affordable because it is "under an hour"; it has to fit inside 21.6 minutes.

At 99.99% you get 4.32 minutes a month and 52.56 minutes a year. A 5-minute outage is already
over budget. Deploys have to roll without a user-visible gap, failover has to be automatic, and
a region has to be able to lose capacity without paging anyone. The
[SLA uptime calculator](/tools/sla-uptime-calculator/) prints the same three numbers for any
target and period so you can check the arithmetic against your own target.

## Side by side

| Dimension | 99.9% | 99.95% | 99.99% |
|---|---|---|---|
| Longest single incident inside the budget | 43.2 min | 21.6 min | 4.32 min |
| One 30-minute incident | Fits, 13.2 min left | Breaks it by 8.4 min | Breaks it by 25.7 min |
| A 4-minute deploy outage | 9.3% of the budget | 18.5% of the budget | 92.6% of the budget |
| Redundancy you need | Standby environment, failover by runbook | Multi-zone with automated failover | Multi-region with tested failover |
| Who must answer | On-call in business hours | On-call acknowledging inside 15 minutes | Round-the-clock across time zones |
| What it does not buy | Protection against data loss | Protection against data loss | Protection against data loss |

## What the tiers actually cost

The price is not the percentage. It is redundancy, failover, and the number of people who have
to be awake at 03:00.

| Tier | The real cost | Where it shows up |
|---|---|---|
| 99.9% | A standby environment and a failover runbook that gets rehearsed | Cloud spend, one on-call rota |
| 99.95% | Automated failover plus spare capacity for a zone loss | Engineering time, load tests, data replication |
| 99.99% | Multi-region, round-the-clock response, regular failover drills | The rota, and the runbooks that support it |

The [on-call rotation guide](/guides/on-call-rotation-guide/) covers sizing the people side of
that, because a 99.99% promise with a 12-hour response time is a breach waiting to happen. The
[break-even calculator](/tools/break-even-calculator/) helps on the money side: price the
second region and the failover tooling against the service credits you would pay out when you
miss a tier.

## How the tiers interact with error budgets

The budget and the target are the same number seen from two sides. Google's SRE book calls an
error budget "a rate at which the SLOs can be missed" and notes that comparing the violation
rate against the budget "is used as an input to the process that decides when to roll out new
releases". It also separates two words people mix up: an SLO is the internal target, while
"SLAs are service level agreements: an explicit or implicit contract with your users that
includes consequences of meeting (or missing) the SLOs they contain".

Budget size changes how you alert. Google's SRE Workbook recommends paging on 2% budget
consumption over a 1-hour window (burn rate 14.4), 5% over 6 hours (burn rate 6), and a ticket
at 10% over 3 days (burn rate 1). Those percentages are the same for every tier, but the
seconds behind them are not. A 30-second blip costs 1.2% of a 99.9% monthly budget and 11.6%
of a 99.99% one: the same event, ten times the penalty. Two percent of a 99.99% budget is 5.2
seconds, so an hourly alert window cannot protect it. At that tier you need minute-level windows
and a pager that answers in minutes.

## Decision table

| Situation | 99.9% | 99.95% | 99.99% | What decides it |
|---|---|---|---|---|
| Internal tool with no external contract | Yes | | | Nobody is waiting on it; measure it, do not promise it |
| Paid SaaS with capped credits | Yes | Yes | | Take 99.95% only if failover is already automated |
| Client-facing API with uptime credits | | Yes | Yes | 99.95% for one region plus a warm standby, 99.99% for multi-region |
| Payments, health data, or contract penalties | | | Yes | Multi-region and round-the-clock response are the price |
| Static site served from an edge cache | | | Yes | The edge takes the origin out of the request path |
| One-person product with no on-call | Yes | | | Do not promise a tier you cannot page for |

## When neither is right

- **Batch and async work.** If the job runs nightly, an availability percentage measures the
  wrong thing. Use freshness, completion time and throughput instead.
- **Data loss.** A service that loads 99.99% of the time can still corrupt a row. Add a
  durability objective, backups and restore drills; availability does not cover them.
- **Five nines.** 99.999% is 25.92 seconds of downtime in a 30-day month and 5.26 minutes in a
  year. That is not a step up from 99.99%. It is a different company.
- **A team that cannot staff 24/7.** A 99.9% target with written exclusions, a credit cap and
  honest measurement is better than a 99.99% promise you will breach.
- **Planned maintenance.** If the service needs a maintenance window, exclude it in writing,
  cap the number of windows per quarter, and count it against its own budget.

:::faq
Q: Is 99.95% a real tier or a sales trick?
A: Real, and it is the awkward one: 21.6 minutes in a 30-day month. It suits services with
automated failover and no second region, and it is the tier where one 25-minute incident breaks
the month.
Q: Should I publish an SLA at all?
A: Publish a target and a credit policy. Google's SRE book notes that most people mean SLO when
they say SLA, and offers a test: ask what happens if the SLOs are not met. No explicit
consequence means you are looking at an SLO, not an SLA.
Q: Which tier should a two-person product promise?
A: 99.9%, measured honestly. If you cannot wake two people at 03:00, a 99.95% promise is a
breach waiting for its first incident.
Q: Does a higher tier reduce support tickets?
A: Not by itself. It changes who is on the pager, not who files tickets. The reduction comes from
the failover work and the alerting that goes with it.
Q: How do I move from 99.9% to 99.95%?
A: Fix the two things that break first: automate the failover, and measure outages in requests
as well as minutes. Then watch the monthly budget until it is comfortably under 21.6 minutes.
:::

:::sources
- [Google SRE Book — Service Level Objectives](https://sre.google/sre-book/service-level-objectives/)
- [Google SRE Workbook — Alerting on SLOs](https://sre.google/workbook/alerting-on-slos/)
- [Google SRE Workbook — Implementing SLOs](https://sre.google/workbook/implementing-slos/)
:::
