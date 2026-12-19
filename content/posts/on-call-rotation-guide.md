---
title: "On-Call Rotations People Survive: Load and Fairness"
slug: on-call-rotation-guide
kind: guide
category: devops
tools: sla-uptime-calculator
summary: A rotation that pages six people evenly still burns out two of them. How to size a rotation from real page volume and weigh out-of-hours load.
published: 2026-12-14
updated: 2026-12-18
---
Equal page counts do not make a fair rotation. A team can page each of six engineers the same
number of times and still destroy one of them, because one night page costs more than six
daytime ones. Fairness is equal out-of-hours pain, equal context loss, and equal recovery time.

This guide sizes a rotation from your own page data, then covers escalation, handoff, pay and
burnout. For the cost of the meetings that pile up on a day that already went badly, see the
[meeting cost calculator walkthrough](/tools/meeting-cost-calculator/how-it-works/).

## Page counts are the wrong metric

| Load dimension | What it measures | Why it outranks page count |
|---|---|---|
| Page frequency | Pages per person per week | The visible number, and the one teams usually balance |
| Out-of-hours share | Pages outside working hours | A 02:00 page costs a night of sleep and a morning of degraded work |
| Page duration | Minutes of active work per page | A 90-minute page is three 30-minute pages in cost |
| Context recovery | Time to become productive again | Interrupted work resumes slower than it starts |
| Escalation depth | Primary, secondary, escalation lead | Each level wakes another person |

Run the same rotation through two columns and you get two different fairness answers. Counting
pages gives a rotation that looks even. Counting out-of-hours minutes gives one that is even.

## Sizing the rotation from your own page volume

Start with numbers you can defend. Take the pager's history and write the assumptions down,
because the answer depends entirely on them.

Assumptions for this example, all of them ours to argue about:

- Actionable pages: 40 per month. The pager reported 120 over 90 days, of which 36 were
  self-resolving alerts no human needed to touch.
- Out-of-hours share: 30% of actionable pages land between 20:00 and 08:00, which is 12 pages a
  month. The [percentage calculator](/tools/percentage-calculator/) gives you that share from
  your own export.
- Active work per page: 25 minutes to acknowledge, diagnose, act and verify.
- Recovery after an out-of-hours page: 45 minutes before focused work resumes.

With 4.33 weeks in a month, the team takes 9.24 pages a week and 2.77 out-of-hours pages a week.
Size the rotation like this:

```
pages per person per week   = 9.24 / rotation_size
out-of-hours pages per week = (2.77 / rotation_size) * 70 minutes
```

| Rotation size | Pages per person per week | Out-of-hours pages per person per week | Broken time per person per week | Per year |
|---|---|---|---|---|
| 4 people | 2.31 | 0.69 | 48.5 min | 42.1 h |
| 6 people | 1.54 | 0.46 | 32.3 min | 28.0 h |
| 8 people | 1.16 | 0.35 | 24.2 min | 21.0 h |

Read the last column as capacity, not as a bonus: four people lose about two working days a year
to interrupted sleep, eight people about one day. We treat 0.5 out-of-hours pages per person per
week as our own trigger for a second responder on every night, and that is a planning assumption
rather than a measured threshold.

Now connect pages to service. One 30-minute outage on a 99.9% target spends 90 minutes of a
43.2-minute monthly budget, and the [SLA uptime calculator](/tools/sla-uptime-calculator/) prints
what remains. A rotation that cannot absorb three such incidents a month is undersized for the
target you are selling; the [availability tier comparison](/compare/sla-availability-tiers/)
covers what each tier costs.

## Primary and secondary escalation

| Role | Owns | Expected response | Should know |
|---|---|---|---|
| Primary | Investigating and fixing | Acknowledges inside the alert's SLA | Full service context and current changes |
| Secondary | Taking over and communicating | Wakes when the primary does not acknowledge | Enough to communicate, not necessarily to fix |
| Escalation lead | Deciding what happens next | Wakes after the secondary | Who to call outside, and what to say |

The secondary exists to remove work, not to add it. Agree the split in advance: the secondary
runs the communication while the primary keeps working, and takes over only on an explicit
hand-over phrase.

## The handoff note

A handoff note is read by someone who has not seen the service for a week, at the start of a
shift, possibly tired. Keep it short and in the same place every time.

| Field | Example | Why it belongs there |
|---|---|---|
| Current state | "Payments API degraded, queue draining" | One line, written at handover |
| Known issues | "Cert renews Thursday; expects a 2-minute blip" | Stops a planned event being paged as a surprise |
| Recent changes | "Deployed queue worker v2.4 at 14:20" | The most common trigger is the last change |
| Watches | "p99 above 800 ms since Tuesday" | Lets the next person start, not from zero |
| Who to call | "Payments vendor: Dana, +1 555 0100" | Shortens the path to the human who knows |

Budget ten minutes of your own attention to writing it. A rotation with no handoff note rebuilds
its context at every shift change, and that cost lands on whoever just woke up.

## Follow-the-sun coverage

Follow-the-sun hands the pager to a team in another time zone so nobody works nights. It works
when incidents are diagnosable from telemetry and documentation, when each region has enough
users to justify a staffed shift, and when the handover survives a language boundary. It breaks
when incidents needing deep product context cross the handover at the worst moment, when the
second team does not know the service and produces conflicting changes, and when the handover
becomes a daily ceremony that eats the time it was meant to save. With eight people across two
time zones, a strong secondary and a written handoff usually buy more relief than a full split.

## Pay, comp time and what is fair

| Option | What it buys | What it costs |
|---|---|---|
| Comp time for out-of-hours pages | Clear time back, easy to budget | Only meaningful if taken, not banked |
| On-call premium or stipend | Signals that night work has a price | Becomes expected; it does not reduce interruption cost |
| Compensation shifts | Visible fairness, extra capacity that week | The swap still has to be scheduled |
| Nothing extra | Simple to run | Reads as "the pager is part of the job" |
Whichever you pick, write the rule down and apply it to every page, including the ones you
resolved in four minutes. The unfairness people remember is the exception, not the money.

## Burnout signals to watch

| Signal | What it looks like | What to do |
|---|---|---|
| Rising acknowledge time | Median climbs, page volume flat | Fix alert quality before you fix people |
| One name on every night page | Same person in every escalation | Re-balance by time zone, not willingness |
| Shortcuts in incident notes | "False positive, ignored", no reason | Restore one line of context |
| Heroics | One engineer absorbing two shifts | Off the pager for a week, not a weekend |
| Absence clustering | Sick days around shift boundaries | Treat it as a staffing problem |

Alert noise is the first cause to check. Google's SRE Workbook starts its burn-rate alerting from
a 99.9% target with a 14.4× burn over one hour and a 5-minute window, plus a 6× burn over six
hours and a 30-minute window: precise pages instead of a stream of warnings.

### Common mistakes

- **Balancing pages instead of hours.** A rotation that equalises pages but not out-of-hours
  minutes keeps producing one unhappy engineer.
- **Rotating by person but not by calendar.** If the roster rotates and the shift boundaries do
  not, the same person keeps the same Sunday morning for months.
- **Leaving the primary alone.** One responder for a service with a 43.2-minute monthly budget
  is a single point of failure with a pager attached.
- **Filling gaps ad hoc.** When someone is on leave the rota silently grows; record the gap so
  the arithmetic above stays honest.
- **Turning the review into a court.** Google's postmortem chapter is blunt: writing a
  postmortem is not punishment, and where finger-pointing takes hold, people stop bringing
  issues to light for fear of punishment. NIST's incident handling guide puts the same lesson
  elsewhere, with post-incident activity as its own phase of the lifecycle.

### The review people actually attend

Define the triggers before the incident: user-visible degradation beyond a threshold, data loss
of any kind, any on-call intervention such as a rollback or a traffic reroute, a resolution time
above a threshold, and a monitoring failure that meant a human found the problem. That list comes
straight from Google's SRE chapter, and publishing it in advance removes the argument about
whether a review is warranted.

Keep the review about the system. The SRE chapter's test is whether the people involved had good
intentions and the information they needed. If they did not, the fix belongs in the tooling, the
alerts and the runbooks, not in a person's record. An atmosphere of blame risks creating a
culture in which incidents and issues are swept under the rug.

:::faq
Q: How many people should be in the rotation?
A: Enough that each person gets fewer than about half an out-of-hours page a week, and that
there is always a second person who can take over. Start from your real page volume and run the
arithmetic above; a rotation of four for a service that pages weekly is a staffing decision
waiting to become an attrition problem.
Q: Should the primary and secondary both be on the same rotation?
A: Usually yes, and the secondary should sit one step further down the list so the wake-up order
is unambiguous. What matters is that the two roles have different jobs: one investigates, the
other communicates and can take over cleanly.
Q: Do we owe comp time for a page we woke up for but did not need?
A: Yes, in our view, and this is where the fairness complaint starts. A false alarm still cost
someone sleep. Count it, or change the alert.
Q: How do we start a blameless review if we have never run one?
A: Define the triggers, pick a fixed date after each incident, and write the template before the
first one. Google's chapter is explicit that postmortems are expected after any significant
undesirable event, that the criteria should be set in advance, and that no postmortem should be
left unreviewed.
Q: Is follow-the-sun worth it for a team of five?
A: Not yet. Follow-the-sun needs enough engineers in each region to staff a shift, plus the
documentation and handoff discipline to survive the boundary. Until you have those, a secondary
responder and a written handoff buy more relief per euro.
:::

:::sources
- [Google SRE Book — Postmortem Culture: Learning from Failure](https://sre.google/sre-book/postmortem-culture/)
- [Google SRE Workbook — Alerting on SLOs](https://sre.google/workbook/alerting-on-slos/)
- [NIST SP 800-61 Rev. 2 — Computer Security Incident Handling Guide](https://csrc.nist.gov/pubs/sp/800/61/r2/final)
- [Google SRE Book — Service Level Objectives](https://sre.google/sre-book/service-level-objectives/)
:::
