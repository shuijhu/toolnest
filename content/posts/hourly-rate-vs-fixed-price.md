---
title: Hourly vs Fixed Price: Scope, Estimate, Risk Transfer
slug: hourly-rate-vs-fixed-price
kind: compare
category: freelance
tools: freelance-rate-calculator
summary: How hourly and fixed-price work differ on estimating, scope creep and payment risk, with the 1.3x risk multiplier that turns a 1.75% margin into 24.4%.
published: 2026-12-01
updated: 2026-12-18
---
Hourly pricing moves the risk of running late onto the client. Fixed price moves it onto you.
That single difference explains every practical consequence: an hourly contract pays for what
happened, a fixed-price contract pays for what you estimated. Get the estimate wrong and a
$11,400 project becomes $14,820 of work at $71.25 an hour.

## What each model actually prices

| Dimension | Hourly rate | Fixed price |
|---|---|---|
| You are paid for | Time actually spent | The deliverable handed over |
| Who owns estimate error | The client, through the meter | You |
| Scope creep | Billed at the same rate | Absorbed, unless a change order is signed |
| Payment risk | Lower, because you stop and invoice | Higher, because you finish first |
| Cash-flow shape | Invoices as you work | Deposits and milestones |
| Needs a written spec | No | Yes, or the scope is whatever you remember |
| Fits best when | Requirements are uncertain | Work repeats and the scope is stable |
| Breaks down when | The client needs a fixed budget | The work is open-ended or invisible |

The rows that decide the choice are the first two. If you cannot estimate the work within
roughly 25% before you start, a fixed price is a guess with a margin attached.

## The fixed-price arithmetic, worked through

Inputs: a three-point estimate of 60, 90 and 150 hours, a billing rate of $120 an hour, a
loaded cost of $70 an hour, and an estimate where the likely and pessimistic figures sit far
apart.

```
weighted estimate (PERT) = (60 + 4 x 90 + 150) / 6 = 570 / 6 = 95 hours
risk multiplier (low confidence in the estimate) = 1.3
quoted price = 95 x 1.3 x $120 = 123.5 x $120 = $14,820
```

Now run two scenarios against a cost of $70 an hour.

```
scenario A: job runs to 160 hours
  cost                 = 160 x $70                       = $11,200
  revenue with 1.3x    = $14,820                          -> profit $3,620 (24.4%)
  revenue without it   = 95 x $120 = $11,400              -> profit $  200 ( 1.75%)
  effective rate with 1.3x = 14,820 / 160                = $92.63 an hour

scenario B: job runs to the pessimistic 150 hours
  cost                 = 150 x $70                       = $10,500
  revenue with 1.3x    = $14,820                          -> profit $4,320 (29.1%)
  revenue without it   = $11,400                          -> profit $  900 ( 7.9%)
```

Result: the risk multiplier is the difference between a 1.75% margin and a 24.4% margin on
the same work. Without it, a single overrun of 65 hours eats $7,800 of value, and the
[profit margin calculator](/tools/profit-margin-calculator/) will show you the same collapse
before you sign.

Three rules set the multiplier. Use 1.0 when the optimistic and likely figures are within 25%
of each other and the work has been done before. Use 1.15 to 1.3 when the spread is wide or
the work is new to you. Use 1.5 or more when a dependency is outside your control, such as an
unwritten API or a client with no decision maker.

## Scoping a fixed price

A fixed price is only fixed if the scope is written down. Six items belong in the document:

1. The deliverable, described as something a buyer can accept or reject.
2. Acceptance criteria, so "done" is a test rather than an opinion.
3. Explicit exclusions, which is the section that answers most scope arguments.
4. The revision count included in the price, usually two rounds.
5. A change-order clause with a trigger and a rate, such as any requirement not in the signed
   scope billed at $120 an hour.
6. The payment milestones and the deposit.

Under UCC section 2-305, where the parties have not agreed on a price, a reasonable price is
determined at the time of the contract, so do not leave the rate out of the document and hope
the conversation fills the gap. The [freelance scope guide](/guides/freelance-scope-guide/)
covers the change-request wording that makes the clause work.

The payment shape matters as much as the clauses. A 50/40/10 structure on the $14,820
example gives $7,410 at signing, $5,928 at the midpoint and $1,482 on acceptance. With no
deposit you fund 47.5 hours of work, $3,325 of cost, before any money arrives. The
[break-even calculator](/tools/break-even-calculator/) shows how many fixed-price jobs at
that margin cover a month of fixed costs.

## Where hourly wins on mechanics

Hourly is not the weaker model. It is the correct model when one of these is true:

- The requirement cannot be written before you start exploring it.
- The client has a budget but no idea what the outcome looks like.
- The work is research, debugging or support, where hours are the unit the client understands.
- You cannot estimate the work within 25% and the risk is not worth carrying.

A third option removes most of the tension. Price the work as time and materials with a
not-to-exceed ceiling: the client sees a cap, you stop when you reach it, and the conversation
about scope happens before the ceiling rather than after the invoice.

## Decision table

| Situation | Pick hourly when | Pick fixed price when |
|---|---|---|
| Requirements | Not written down and likely to move | A signed spec with acceptance criteria exists |
| Budget | The client accepts an open meter | The budget is fixed and the output is defined |
| Duration | Uncertain and outside your control | Bounded by a dependency you control |
| Work type | Research, support, debugging | Repeatable delivery of the same thing |
| Your estimate | Spread wider than 25% | Optimistic and likely within 25% |
| Payment risk | Cash flow matters now | A deposit and milestones are acceptable |
| Team capacity | You need flexible hours | The slot needs booking in advance |
| Recurring need | Ongoing, open-ended | A backlog with a fixed size |

## Common mistakes

- **Multiplying an estimate by a round number.** A fixed price of $12,000 on a $14,820 job is
  the same as working for free. Build the price from hours, rate and multiplier.
- **Saying the scope is in the email.** Email is not a scope document, and it is not
  acceptance criteria.
- **Booking fixed-price work without a deposit.** You finance the client's uncertainty.
- **Using hourly when the client is comparing you on price.** They will read the total against
  a competitor's fixed quote, not against your rate.
- **Treating a fixed price as a fixed effort.** The price is fixed. The effort is yours.

## When neither is right

If the outcome matters more than the effort, neither model is the answer, and you should look
at pricing on results instead. If the need is continuous rather than a project, a retainer
fits better than a sequence of fixed prices. The
[fixed-fee versus retainer comparison](/compare/fixed-fee-vs-retainer/) covers that split, and
the [hourly versus value-based comparison](/compare/hourly-vs-value-based-pricing/) covers
when the meter is simply the wrong unit. The [freelance pricing models guide](/guides/freelance-pricing-models-guide/)
maps which model fits which kind of buyer.

:::faq
Q: What is a normal risk multiplier for a fixed-price quote?
A: 1.0 to 1.15 for repeat work you have estimated before, 1.3 for new work with a wide spread
between the likely and pessimistic figures, and 1.5 or more when a dependency is outside your
control.
Q: How do I set an hourly rate if I mostly quote fixed price?
A: Derive it from your target income, then add the same multiplier on top of the estimated
hours. The [freelance rate calculator](/tools/freelance-rate-calculator/) does the first half.
Q: Should a fixed-price contract include a cap on revisions?
A: Yes. Two rounds included, further rounds at your hourly rate. Without a cap, revisions are
unlimited work at a fixed price.
Q: What deposit should I ask for?
A: 30% to 50% for a first-time client, 0% to 20% for a repeat client with a payment history.
The deposit exists to cover the cost of the first weeks of work, not to make money.
Q: How do I handle a client who wants a fixed price for work I cannot estimate?
A: Quote discovery as a separate fixed-price block with its own acceptance criteria, then
re-quote the delivery once the findings exist.
:::

:::sources
- [Cornell LII — Uniform Commercial Code § 2-305 (price; reasonable price when price not agreed)](https://www.law.cornell.edu/ucc/2/2-305)
- [IRS — Independent contractor, or self-employed or employee?](https://www.irs.gov/businesses/small-businesses-self-employed/independent-contractor-self-employed-or-employee)
- [U.S. Small Business Administration — Business Guide](https://www.sba.gov/business-guide)
:::
