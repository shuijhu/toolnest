---
title: Meeting Fatigue: What a Meeting Costs
slug: meeting-fatigue-guide
kind: guide
category: productivity
tools: meeting-cost-calculator
summary: An 8-person hourly meeting costs $563 each time and $51,827 a year at twice a week. Here is the arithmetic and a rule for cancelling.
published: 2026-12-17
updated: 2026-12-18
---
A 60-minute meeting with 8 people at a loaded $65 an hour costs $563.33 once you add the
5 minutes it takes to join and settle. Run that twice a week for 46 weeks and it costs
$51,826.67 a year, which is 5.5% of one person's working time for everyone in the room.
Cancelling bad meetings is not a productivity tip, it is arithmetic you can defend.

## What a meeting actually costs

The formula is attendees multiplied by loaded hourly cost multiplied by hours, and then the
overhead before and after.

| Input | Value in this example | Note |
|---|---|---|
| Attendees | 8 | people who must attend |
| Loaded hourly cost | $65.00 | salary, contributions and overhead per productive hour |
| Nominal duration | 60 min | calendar time in the invite |
| Join and settle overhead | 5 min per person | cost of switching context |
| Meetings per week | 2 | recurring slot |
| Working weeks per year | 46 | 52 weeks less holidays and shutdown |

The hourly rate matters more than most people expect. The $65 figure is fully loaded, built
in the [payroll cost guide](/guides/payroll-cost-guide/) as $118,200 divided by 1,800
productive hours. Use the $50 salary-only rate instead and each meeting looks like $520.00
rather than $563.33, a 7.7% discount that decides whether a recurring slot feels affordable.

## Worked example: one recurring meeting

**Inputs**

- Attendees: 8
- Loaded hourly rate: $65.00
- Invite length: 60 minutes
- Join and settle overhead: 5 minutes per person
- Frequency: 2 meetings a week, 46 working weeks a year

**Step 1, time in the room.** 60 + 5 = 65 minutes per person per meeting.

**Step 2, one meeting.** 8 people × $65.00 × 65 ÷ 60 hours = 8 × $65.00 × 1.0833 = $563.33.

**Step 3, one week.** $563.33 × 2 = $1,126.67.

**Step 4, one year.** $1,126.67 × 46 = $51,826.67.

**Step 5, what it is per person.** $51,826.67 ÷ 8 = $6,478.33 each. And 92 meetings × 65
minutes = 5,980 minutes, which is 99.67 hours, or 5.5% of 1,800 productive hours.

**Result.** The slot costs $51,826.67 a year and 99.67 hours per attendee. The
[meeting cost calculator](/tools/meeting-cost-calculator/) does the same multiplication on
your own numbers.

## When does a meeting pay for itself?

**Inputs:** the $563.33 meeting cost, and a $56.00 loaded rate for an engineer, which is
salary plus employer contributions before overhead.

**Step 1, break-even hours.** $563.33 ÷ $56.00 = 10.06 hours. The meeting has to prevent
more than 10 hours of rework to earn its cost.

**Step 2, two outcomes.** Prevent 4 hours of rework and you save 4 × $56 = $224, so the
meeting costs $339.33 more than it saves. Prevent 11 hours and you save $616, so the
meeting returns $52.67.

**Step 3, the cheaper alternative.** A written update takes 30 minutes of one person's time:
30 ÷ 60 × $65 = $32.50. The meeting costs 17.3 times that.

**Result.** The meeting earns its place only if it prevents at least 10.1 hours of rework or
decides something worth more than $563.33. Otherwise it becomes a written update with a
deadline.

| Format | Attendees | Minutes | Cost |
|---|---|---|---|
| 60-minute meeting | 8 | 60 | $520.00 |
| 60-minute meeting, trimmed list | 5 | 60 | $325.00 |
| 30-minute meeting | 5 | 30 | $162.50 |
| 30-minute meeting, larger group | 10 | 30 | $325.00 |
| Written update | 1 | 30 | $32.50 |

Trimming the list from 8 people to 5 saves $195 a meeting, which is $17,940 a year at 92
meetings. Duration and headcount cost exactly the same per minute, so halve either one.

## The context-switch cost

Switching from focused work into a meeting costs a recovery period that nobody bills. Take
a recovery time of r minutes per attendee per meeting and multiply.

| Recovery time r | Cost per meeting | Cost per year at 92 meetings |
|---|---|---|
| 2 min | $17.33 | $1,594.67 |
| 5 min | $43.33 | $3,986.67 |
| 10 min | $86.67 | $7,973.33 |

These three rows are worked values, not a published average. Measure how long your team
actually takes to get back into flow and use that number instead. Add the 10-minute row to
the meeting itself and this recurring slot costs $59,800.00 a year.

Back-to-back meetings leave no recovery time at all. A 30-minute gap between them costs
8 people × 0.5 hours × $65 = $260 of paid time, and it is the cheapest way to cut the
switching penalty. If the same people also carry on-call shifts, the two loads add up, and
the [on-call rotation guide](/guides/on-call-rotation-guide/) covers scheduling that load.

## A rule you can defend

1. **No agenda, no meeting.** If nobody can name the decision the meeting has to produce, it
   becomes a written update. The test is one page with the decision at the top, and the
   [word counter](/tools/word-counter/) keeps it to 200 words.
2. **The invite list is the decision list.** Each attendee costs $70.42 a meeting, so three
   passive ones add $211.25, which is 37.5% of the meeting cost.
3. **50 minutes, not 60.** 8 people × 10 minutes × $65 ÷ 60 = $86.67 saved per meeting and
   $7,973.33 a year at 92 meetings.
4. **Break-even in hours.** If you cannot name 10.1 hours of rework the meeting prevents,
   cancel it or shorten it.
5. **One written summary across time zones.** The
   [timezone meeting planner](/tools/timezone-meeting-planner/) finds a fair slot, and a
   written summary keeps the people who missed it in the loop.

| Signal before the invite goes out | Action |
|---|---|
| No agenda 24 hours ahead | Send a written update instead |
| Invite list is larger than the decision list | Trim the list |
| No decision expected this time | Cancel |
| Expected rework saving under 10.1 hours | Shorten or cancel |
| Attendees spread across time zones | Publish the summary in writing |

The reasoning behind these rules is borrowed from reliability engineering. A service level
objective states the outcome before anyone starts measuring it, and a meeting should name
its outcome for the same reason. Google's SRE book on monitoring distributed systems makes
the related point that you cannot cut what you do not measure, and attendance is the easiest
number to count. The SRE chapter on handling overload treats attention as a capacity that
runs out, and a week of recurring meetings is an overload problem for the people in it.
Finally, write the decision down and keep it. IRS recordkeeping guidance for businesses
makes the same point about keeping records that support your numbers, and a one-line
decision log settles "what did we agree" without another meeting.

## Common mistakes

- **Using salary instead of loaded cost.** A $50 salary-only rate makes this meeting look
  like $520.00 instead of $563.33, and that 7.7% is what keeps the slot alive.
- **Counting only the people who talk.** Three quiet attendees still cost $211.25 and still
  lose 99.67 hours a year.
- **Treating the calendar invite as the cost.** The 5 minutes of settling in and the
  recovery afterwards turn a 60-minute meeting into a 70-minute one.
- **Adding another meeting to fix a decision problem.** If meetings produce no decisions,
  the fix is an agenda and an owner, not a new recurring slot.
- **Waiting for a perfect replacement before cancelling.** The cost is paid 92 times a year
  whether or not you replace the slot with something better.

:::faq
Q: How much does a one-hour meeting with 5 people cost?
A: 5 × $65.00 × 1 hour = $325.00 without overhead, or $352.08 once you add the 5-minute
settle-in for each person.
Q: What is the cheapest format that still works?
A: A 30-minute meeting with 5 people costs $162.50, and a written update to one person
costs $32.50. Both are cheaper than a 60-minute meeting with 8 people at $520.00.
Q: How many hours of rework justify a $563.33 meeting?
A: More than 10.06 hours at a $56.00 loaded rate. Four hours of avoided rework, worth $224,
does not clear the bar. Eleven hours, worth $616, does.
Q: Do people really lose time switching into a meeting?
A: Measure it on your own team rather than trusting a number from elsewhere. The worked
table shows $17.33, $43.33 and $86.67 per meeting for 2, 5 and 10 minutes of recovery, and
each row scales to $1,594.67, $3,986.67 and $7,973.33 a year.
Q: Our meetings are for status updates. Are they worth it?
A: Status is a broadcast, not a discussion. At 8 people and $563.33 a meeting, a written
update with a 24-hour deadline costs $32.50 and gives back 99.67 hours a year.
:::

:::sources
- [Google SRE Book — Service Level Objectives](https://sre.google/sre-book/service-level-objectives/)
- [Google SRE Book — Monitoring Distributed Systems](https://sre.google/sre-book/monitoring-distributed-systems/)
- [Google SRE Book — Handling Overload](https://sre.google/sre-book/handling-overload/)
- [IRS — Recordkeeping requirements for business](https://www.irs.gov/businesses/small-businesses-self-employed/recordkeeping)
:::
