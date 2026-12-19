---
title: How the Time Zone Meeting Planner Finds Overlaps
slug: timezone-meeting-planner-how-it-works
kind: tool
category: productivity
tools: timezone-meeting-planner
summary: New York and London share 3 usable hours, while Shanghai and Los Angeles share none. Here is the arithmetic behind every slot the planner marks good.
published: 2026-12-18
updated: 2026-12-18
---
The [time zone meeting planner](/tools/timezone-meeting-planner/) tests all 24 hours of one day against every participant's working window, using the offsets your browser reads from the IANA time zone database. On 8 December 2026, New York and London share exactly 3 usable hours, while Shanghai and Los Angeles share none at all. The whole difference is one subtraction: 5 hours of separation against 16.

## What actually runs

```
baseUtc(date, firstZone)      // midnight in the first participant's zone, expressed in UTC
for h = 0 .. 23:
    instant = baseUtc + h hours
    for each participant:
        local = Intl.DateTimeFormat(zone).format(instant)
        ok    = local.hour >= start && local.hour < end
    status = good if every ok, bad if none, partial if some
```

Three rules decide every result. The day starts at midnight in the first participant's zone, so that row is the reference for all the others. A working window is half-open, so the end hour is exclusive: 17 is not inside 09 to 17. And the test uses the local hour only, with the minutes thrown away.

Every offset is a count of minutes from UTC, which is the convention MDN documents for `Date.getTimezoneOffset()`, and it is the same convention RFC 3339 uses when it writes an offset as ±HH:MM. That format is why a half-hour or 45-minute zone is a legal value rather than a rounding error.

## The inputs

| Input | Typical value | What it drives | If you get it wrong |
|---|---|---|---|
| Date | 2026-12-08 | The instant every row is measured from, and which daylight saving rule applies | A date on the wrong side of a transition leaves every offset stale |
| Your time zone | America/New_York | The base row of the table and the first participant row | If it disagrees with row 1, every cell shifts by an hour |
| Participant name | Priya | The column heading and the summary chip | Cosmetic; a blank label falls back to "Participant" |
| Participant time zone | Europe/London | The zone used to compute that column's local hour | Choosing a city label instead of the zone shifts the column by 30 or 45 minutes |
| Start (hour) | 9 | The first local hour that person can take | An empty field parses as 0, so they look free from midnight |
| End (hour) | 17 | The last local hour, exclusive | Entering 17 and 9 for a night shift matches no hour at all |

The "Your time zone" box offers 15 entries, while each participant row offers 25. Paris, Warsaw, Dubai, Seoul, Hong Kong, Perth, Toronto, Mexico City, Lagos and Cairo are only reachable as participant rows.

## Worked example 1: New York and London on 8 December 2026

Inputs: You in America/New_York, 09 to 17. Participant in Europe/London, 09 to 17.

Offsets on that date: New York is UTC−5, London is UTC+0. The separation is 0 − (−5) = 5 hours, so London runs 5 hours ahead of New York. For a New York row at hour h, the London hour is h + 5.

| New York row | London local | Status | Why |
|---|---|---|---|
| 08:00 | 13:00 | partial | London is inside its window, New York is not |
| 09:00 | 14:00 | good | Both sit inside 09 to 16:59 |
| 10:00 | 15:00 | good | Still inside both windows |
| 11:00 | 16:00 | good | Hour 16 passes the test, because 16 < 17 |
| 12:00 | 17:00 | partial | The end hour 17 is exclusive, so London drops out |

Of the 24 rows tested, 3 are good, 10 are partial and 11 are bad. The chip under the form reads "3 slots work for everyone". For two people with identical 8-hour windows the closed form is overlap = max(0, 8 − separation) = max(0, 8 − 5) = 3 hours, which matches the row count exactly.

## Worked example 2: the zero-overlap case

Inputs: You in Asia/Shanghai, 09 to 17. Participant in America/Los_Angeles, 09 to 17, same date.

Shanghai is UTC+8 and Los Angeles is UTC−8, so the separation is (−8) − (+8) = −16 hours: Los Angeles runs 16 hours behind Shanghai. The closed form gives max(0, 8 − 16) = 0.

- Shanghai 09:00 is 17:00 on the previous day in Los Angeles. The end hour is exclusive, so Los Angeles is out.
- Shanghai 16:00 is 00:00 the same day in Los Angeles, which is before 09:00.
- The only Los Angeles rows inside its window are Shanghai 01:00 to 08:00, exactly the hours Shanghai is asleep.

The planner reports 0 good, 16 partial and 8 bad, and marks the early Los Angeles cells with a day shift of −1 day. Two people can only meet if their working windows overlap at all, and with 8-hour windows that requires a separation below 8 hours. Add a third zone and the widest pair decides. Shanghai, London and New York on the same date give 0 good slots and 21 partial rows, because the separation between Shanghai and New York is 13 hours.

## Half-hour and 45-minute zones

Only Kolkata, at UTC+5:30, has a fractional offset among the 25 zones, and it changes the answer because the test compares whole hours. With Shanghai as the base, Kolkata's hours run 2.5 behind, so rows 12 to 16 are good: 5 slots. With Kolkata as the base, Shanghai runs 2.5 ahead, so rows 9 to 14 are good: 6 slots. The true overlap is 5.5 hours, but hour granularity truncates it and the base zone decides which end you lose.

The IANA database also contains 45-minute zones such as Chatham at +12:45, Eucla at +8:45, Kathmandu at +5:45 and Marquesas at −9:30. None of them is in the tool's list, so a planner in Kathmandu picks a nearby zone and carries up to 45 minutes of error.

## Daylight saving

Offsets come from the IANA database for the date you choose, so the transitions are handled for you, but they move the arithmetic. In 2026 New York changes on 8 March and 1 November, while London changes on 29 March and 25 October. Between 8 and 28 March, New York is at −4 and London at 0, so the separation is 4 hours and the overlap is 4 hours. The same thing happens between 25 and 31 October. For the rest of the year the separation is 5 hours and the overlap is 3.

## Rounding and precision

The planner works in whole hours and never shows minutes. Every cell prints as HH:00, so Kolkata's :30 is dropped and a participant sitting at 16:30 counts as hour 16, which still passes a window ending at 17. The only marker beyond the hour is the day shift, computed by comparing calendar dates rather than by arithmetic. Two edges follow from the half-open test. A fractional window such as 9 to 9.5 can only be satisfied by an hour of exactly 9, so no row is good when the two zones are 5 hours apart. An overnight window entered as 17 to 9 matches nothing at all, leaving all 24 rows bad.

## What this tool does not cover

- No sub-hour slots. A 09:30 or 09:45 start is invisible, so use 9 and treat the row as the hour that begins at 09:00.
- No overnight shifts and no wrap-around logic, so a 22:00 to 06:00 window cannot be entered.
- No cities outside the 25-zone list, and no 45-minute offsets at all.
- No meeting length, no calendar invite and no attendee names beyond the label you type.
- No fairness advice. Rotate the 09:00 slot rather than always handing it to the same person, and price the hours with the [meeting cost calculator](/tools/meeting-cost-calculator/). The [meeting fatigue guide](/guides/meeting-fatigue-guide/) covers what a repeated early slot does to the people who keep taking it.
- It reports the offsets for one date, so a weekly meeting needs re-checking at both transition dates.

:::faq

Q: How many participants can I add?
A: One row per person, and the table redraws on every change. With Shanghai, London and New York on 8 December 2026 the planner shows 21 partial rows and 3 bad, so extra participants usually mean fewer options.

Q: What happens when no hour works for everyone?
A: Those rows are marked partial and counted in the summary chip, but no row is marked good. Pick the row with the most participants inside their window and move it, or split the meeting into a written update and one short call.

Q: Does it handle daylight saving?
A: Yes. Offsets are read for the date you pick, so 10 March 2026 gives New York and London 4 good hours while 8 December 2026 gives 3.

Q: Why does the Los Angeles column show the previous day?
A: Los Angeles is 16 hours behind Shanghai, so most rows land on the earlier calendar date. The planner marks those cells −1d and compares each zone's date with the base participant's date.

Q: My working day starts at 09:30. What do I type?
A: Type 9. The test runs on the integer hour, so 9 covers 09:00 to 09:59 local, and a 09:30 start is treated as 09:00.
:::

:::sources
- [MDN — Time zone (IANA)](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Date/getTimezoneOffset)
- [IANA — Time Zone Database](https://www.iana.org/time-zones)
- [RFC 3339 — Date and Time on the Internet](https://www.rfc-editor.org/rfc/rfc3339.html)
:::
