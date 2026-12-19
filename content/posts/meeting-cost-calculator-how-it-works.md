---
title: How the Meeting Cost Calculator Prices an Hour
slug: meeting-cost-calculator-how-it-works
kind: tool
category: productivity
tools: meeting-cost-calculator
summary: Eight attendees at a $65 loaded rate cost $563.33 for a 60-minute meeting. Here is the exact arithmetic, the overhead rule, and the limits of the number.
published: 2026-12-16
updated: 2026-12-16
---
The meeting cost calculator prices one hour of somebody's loaded cost, then multiplies it by the
people in the room, the booked length, and the overhead you allow before and after. It measures
nothing. Every input is an assumption you supply, so the output is only as good as those
assumptions.

The default row the page opens with — 8 attendees, a $65 loaded hourly rate, a 60-minute meeting,
once a week for 46 weeks, 5 minutes of pre/post overhead — produces $563.33 per meeting and
$25,913.33 a year. That annual figure is the one to put on a slide. This page shows how every
part of it is produced, so you can rebuild the number by hand and defend it in a budget meeting.

## The six inputs

| Input | Default | What it drives | If you get it wrong |
|---|---|---|---|
| Attendees (including you) | 8 | Multiplies every money row | A 30-minute part-timer counted as a full attendee inflates the total |
| Average loaded hourly cost | $65/h | The unit price of an attendee-hour | It is an input, never a derived number — see below |
| Minutes long | 60 | The booked calendar slot | The slot on the invite, not the minutes of talking |
| Meetings per week | 1 | The weekly row | Fractions are accepted, so 0.5 works for a fortnightly meeting |
| Weeks per year | 46 | The annual row | 46 leaves six weeks for leave; 52 prices a full calendar year |
| Pre/post minutes per person | 5 | The effective-hours row | It is added to the booked length, not subtracted from it |

## The formulas

Every figure on the page comes from these seven lines:

```
eff_minutes  = minutes + pre_post_minutes
per_meeting  = people × rate × (eff_minutes / 60)
per_week     = per_meeting × meetings_per_week
per_year     = per_week × weeks_per_year
per_attendee = rate × (eff_minutes / 60)
group_rate   = people × rate
save_15      = people × rate × (15 / 60)
days_1p      = (eff_minutes / 60) / 8
```

Three deserve a second look. `eff_minutes` adds the pre/post allowance to the booked
length, so the number the tool charges is larger than the meeting: it prices the time the meeting
*occupies*, not the time it *produces*. `per_attendee` divides out the headcount but keeps the
overhead, so it answers "what does this cost one person?". `days_1p` converts the effective hours
into days at a flat 8 hours.

## Worked example: the default 8-person weekly meeting

```
eff_minutes  = 60 + 5 = 65 min = 1.0833 h
per_meeting  = 8 × 65 × (65 / 60) = 520 × 1.083333 = $563.33
per_week     = 563.3333 × 1  = $563.33
per_year     = 563.3333 × 46 = $25,913.33
per_attendee = 65 × (65 / 60) = $70.42
group_rate   = 8 × 65 = $520.00 / h
save_15      = 8 × 65 × 0.25 = $130.00
days_1p      = 1.0833 / 8 = 0.14 days
```

Here is what the page prints for those inputs:

| Row | Value |
|---|---|
| Cost per meeting | $563.33 |
| Cost per week | $563.33 |
| Cost per year | $25,913.33 |
| Cost per attendee | $70.42 |
| Meeting hours incl. overhead | 1.08 h |
| Combined hourly cost of attendees | $520.00 / h |
| Equivalent days of work (1 person) | 0.14 days |
| Savings if shortened by 15 min | $130.00 per meeting |

Read the last row against the third. Trimming 15 minutes saves $130 per meeting, and $5,980 over
46 weeks of the same meeting. That is the argument to make, and it is airtight because it depends
only on the rate and the headcount, not on any claim about productivity.

## The loaded hourly rate is your number, not the tool's

The page does not derive the hourly rate. It reads it from the "Average loaded hourly cost"
field and multiplies. If you need that rate, build it from payroll data. Here is one worked
derivation that lands on the default $65:

| Component | Annual | Per hour (1,800 h) |
|---|---|---|
| Base salary | $72,000.00 | $40.00 |
| Employer payroll tax and benefits (35% of salary, assumed) | $25,200.00 | $14.00 |
| Tools, software, equipment, space (assumed) | $19,800.00 | $11.00 |
| Loaded hourly cost | $117,000.00 | $65.00 |

The 1,800 hours is the assumption to argue about first: it divides salary by hours the person
is paid to be available, not hours at a desk. Every employer cost sits on top of the salary —
the employer's share of Social Security and Medicare is reported on Form 941, and federal
unemployment tax on Form 940 — so both belong in a salaried employee's loaded rate. Payroll tax
rates and thresholds change and differ by jurisdiction, so check current figures with your
accountant or the IRS before you budget with them.

The same $65/hour means two different things depending on who is in the room. A contractor
invoices $65/hour and the business pays $65/hour, with no employer tax on top, because the
classification test decides that. Use one number for both only when you are certain which side of
it you are on. The [freelance rate calculator](/tools/freelance-rate-calculator/) works the other
direction, from an income target to a chargeable rate.

## Effective minutes: the part that never appears on the invite

A 60-minute meeting at 10:00 does not occupy 60 minutes of anyone's day. It occupies 60 minutes
of the slot, plus the time to arrive, orient, and switch back to the previous task. The tool's
last input is where that allowance goes, and its own copy calls it the "pre-meeting tax".

The field is labelled "Pre/post meeting minutes per person" and is added to the booked length
once. If you genuinely lose five minutes before and five after, the number to enter is 10, not 5.
At 10 minutes the default meeting rises from $563.33 to $606.67, which is 7.7% more. This is the
most common way people under-price a meeting: the overhead is entered as a per-side number when
the arithmetic wants the total.

There is no way to express "5 before plus 5 after" other than by typing 10, and no field for a
different allowance per person, so a meeting with a two-hour contractor and seven interns gets a
single blended rate.

## What a year of one meeting costs

The recurrence is three multiplications: one meeting, times meetings per week, times weeks per
year. The 46-week default is a working-year assumption, so the tool prices 46 of the 52 weeks and
leaves holiday, shutdown and training time out of the total. If your team takes four weeks off,
enter 48. To price the full 52 weeks the organisation pays for, enter 52, and treat that as a
capacity cost rather than a time-in-meeting cost.

The "Cost per week" row covers this meeting alone, not your week. A single meeting at $563.33 a
week is a rounding error next to a full diary.

## Rounding and precision

All arithmetic runs on full floating-point values; rounding happens once, at display time.

| Row | Rule | Example |
|---|---|---|
| All money rows | 2 decimals, thousands separated | $25,913.33 |
| Effective hours | 2 decimals, from `toFixed(2)` | 1.08 h |
| Equivalent days | 2 decimals, from `toFixed(2)` | 0.14 days |
| Combined hourly rate | 2 decimals | $520.00 / h |

Two consequences follow. The money rows never show more than two decimals, so a saving of
$129.999 displays as $130.00 — the trim saving is round only because the underlying value lands
there. And the effective-hours row rounds to 1.08 h while the money rows use the unrounded 65/60,
so $563.33 divided by $65 is not exactly 8.67 hours.

## Worked example: the edge cases

| Input | What the page prints | Why |
|---|---|---|
| 0 attendees | $0.00 per meeting, week and year; $0.00 saving | The headcount multiplier zeroes every total. The per-attendee row still shows $70.42 and the days row still shows 0.14, because neither depends on the headcount |
| 0 minutes long | $43.33 per meeting, $5.42 per attendee | The booked length drops out but the 5-minute overhead does not, so a "free" meeting still costs the room 5 minutes each, and the 15-minute saving still reads $130.00 |
| Rate of 0 | Every row $0.00, effective hours still 1.08 h | A zero rate means free labour; the tool does not fall back to a default rate |
| Rate of −30 | −$260.00 per meeting, −$60.00 saving | Nothing clamps a negative rate, and the negative money prints with a minus sign. Treat it as an input error |
| 12 people, 45 min, $95, 2 a week, 46 weeks | $950.00 per meeting, $87,400.00 a year, $285.00 saved per trim | Overhead of 5 minutes turns a 45-minute slot into 50 minutes, an 11.1% increase |

## What this tool does not cover

- **It does not measure productivity or decision quality.** A meeting that costs $563.33 and
  decides nothing is indistinguishable from one that ships a feature.
- **It does not know who actually attended.** The headcount is an input, so no-shows are invisible.
- **It does not connect to your calendar.** No import, no agenda length, no pre-read size, and no
  record of what the meeting produced.
- **It does not compute any tax.** The overhead field's internal name comes from the
  "pre-meeting tax" phrase in the tool's copy; it is a number of minutes.
- **It does not price the alternatives.** A written update that takes 20 minutes to read is not
  on the page. Pair the numbers with the
  [meeting fatigue guide](/guides/meeting-fatigue-guide/) for choosing which meetings to cut, and
  the [time zone planner](/tools/timezone-meeting-planner/) for the cost of spreading a team
  across regions.

:::faq
Q: What is a loaded hourly cost, in practice?
A: Salary converted to an hourly figure, plus employer overhead. The derivation above reaches
$65.00 from a $72,000 salary over 1,800 hours, $25,200 of employer payroll tax and benefits, and
$19,800 of tools and space. Replace each with your own payroll data.
Q: How do I justify cutting a meeting on this number alone?
A: Lead with the annual figure, then offer the cheaper alternative: a written update, a recorded
demo, or a decision document with a deadline. For the default meeting the annual cost is
$25,913.33 and a 15-minute trim saves $5,980 a year.
Q: Should the pre/post minutes be 5 or 10?
A: The field is added to the booked length once, so enter the total you lose. Five minutes before
and five after is 10, which raises the default meeting from $563.33 to $606.67.
Q: Does the tool tell me whether the meeting was worth it?
A: No. It has no record of what the meeting produced. It gives you the price of the room so the
trade-off can be argued in numbers.
Q: What if only three of the eight invited people show up?
A: The page still charges for eight, because the headcount is your input. Re-run it with 3 to get
the real cost of the meeting that happened.
:::

:::sources
- [IRS — Form 941, Employer's Quarterly Federal Tax Return](https://www.irs.gov/forms-pubs/about-form-941)
- [IRS — Form 940, Employer's Annual Federal Tax Return](https://www.irs.gov/forms-pubs/about-form-940)
- [IRS — Independent contractor, or self-employed or employee?](https://www.irs.gov/businesses/small-businesses-self-employed/independent-contractor-self-employed-or-employee)
:::
