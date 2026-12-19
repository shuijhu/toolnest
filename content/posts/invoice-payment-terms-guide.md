---
title: Net 15 vs Net 30 vs Net 45: How to Pick a Payment Term
slug: invoice-payment-terms-guide
kind: guide
category: invoicing
tools: invoice-generator
summary: Net 15, Net 30 and Net 45 differ by more than two weeks of delay. Here is the cash-flow arithmetic behind each term and how to choose one.
published: 2026-12-13
updated: 2026-12-13
---
Pick your payment term by running two numbers: how long you can survive unpaid, and how
long your client needs to run its own approval process. Anything else — what your
competitor writes on the form, what feels professional — is decoration.

The gap between Net 15 and Net 60 is not a rounding difference. On a $12,000 invoice it
is $1,555 of cash sitting in someone else's account for the whole period. That gap has
a rent, a payroll date, and a tax bill attached to it. The
[invoice generator](/tools/invoice-generator/) prints the due date
from the invoice date, so you can check the clock on every document before you send it.

## What the term actually controls

A payment term states the number of calendar days between the **invoice date** and the
**payment due date**. Net 30 means the invoice is due 30 days after it is dated. It says
nothing about when the work was delivered, when the invoice was sent, or when the
client received it.

Two terms can look identical and behave differently:
| Term | Clock starts | Invoice dated | Due date | Days in your account |
|---|---|---|---|---|
| Net 15 | Invoice date | Mar 1 | Mar 16 | 15 |
| Net 30 | Invoice date | Mar 1 | Mar 31 | 30 |
| Net 30 from receipt | Client receipt | Sent Mar 1, received Mar 8 | Apr 7 | 38 |

The third row is the trap. If your contract says "net 30 from receipt" and the client is
slow to open its inbox, you have silently sold yourself eight extra days. If it says
"net 30 from invoice date", a late delivery is the client's problem, not yours.

Define the clock explicitly in your invoice and in your terms of service. Say
"payment due 30 calendar days from the invoice date" and print both dates on the
document.

## The arithmetic of the gap

Assume a freelance invoice of $12,000, a 20% net margin, and a monthly operating cost of
$4,000 that must be paid in cash.

| Term | Days of delay vs Net 15 | Opportunity cost at 8% annual | Extra days of runway needed |
|---|---|---|---|
| Net 15 | 0 | $0 | 0 |
| Net 30 | 15 | $39.45 | $1,644 |
| Net 45 | 30 | $78.90 | $3,289 |
| Net 60 | 45 | $118.35 | $4,934 |

The last column is the one that matters for a small business: **every extra 15 days of
payment term costs roughly one extra month of fixed costs**. At a 20% margin, a Net 60
term means your working capital must cover three months of fixed cost for every
invoice in flight.

If you invoice monthly, the pipeline requirement is simple: at Net 30 you are carrying
one month of revenue in receivables. At Net 60 you are carrying two.

### Worked example: 8% annual cost of money

A $12,000 invoice paid on Net 45 instead of Net 15 costs you 30 extra days of
financing. At 8% annual:

```
carrying cost = 12,000 × 0.08 × (30 / 365)
              = 12,000 × 0.08 × 0.0822
              = $78.90
```

That is the finance-only number. The real number is larger because unpaid invoices also
delay the tax payment that funds the work — see
[how to structure invoice payments](/guides/self-employment-tax-guide/)
for the quarterly estimate interaction.

## Why clients ask for longer terms

Longer terms are usually a request for working capital, not a test of your reliability.
The requester has a slow approval cycle: procurement review, purchase order approval, a
controller who processes payments on the 5th of the month.

The productive response is to find out which of those it is.

> "Is the delay in getting the invoice approved, or in your payment run? Those have
> different fixes."

If it is the payment run, align your invoice date with it. If you invoice on the 1st and
they pay on the 5th, you are carrying four wasted days for no reason — moving your
billing to the 25th of the previous month costs you nothing.

If it is the approval cycle, offer a shorter term in exchange for something worth
having: an early-payment discount, a larger scope, or a longer commitment.

## The early-payment discount

A 2% discount for payment within 10 days is standard in B2B work. The math makes it
worth checking your own cost of capital before you offer it.

For a $12,000 invoice:

| Scenario | Cash received | Days of financing saved | Net effect |
|---|---|---|---|
| Net 30, no discount | $12,000 at day 30 | 0 | Baseline |
| 2/10 net 30 | $11,760 at day 10 | 20 days | Financing cost avoided $52.60, discount cost $240 |
| 5/10 net 30 | $11,400 at day 10 | 20 days | Financing cost avoided $52.60, discount cost $600 |

At an 8% cost of capital, 2/10 loses you money: you give up $240 to avoid $52.60 of
financing cost. The discount only makes sense when your cost of capital is higher —
roughly above 12% — or when the freed cash lets you avoid a late fee on your own
supplier.

Run your own version in the
[profit margin calculator](/tools/profit-margin-calculator/) before
you commit to a discount policy.

## Choosing a term: a decision table

| Your situation | Sensible term | Why |
|---|---|---|
| Sole freelancer, no savings buffer | Net 15 | Every 15 days is one more month of costs |
| Established client, 2+ years, on retainer | Net 30 | Long enough to be normal, short enough to survive |
| Enterprise client with procurement | Net 45 | Matches their approval cycle |
| Agency with a payroll team | Net 30 | 15-day gap can strand a payroll run |
| Retainer work billed monthly | Net 15 | You are billing for work already done |
| Fixed-fee project with a milestone | Net 30 | Balance of trust and runway |
| Discountable if paid early | 2/10 net 30 | See the arithmetic above |

The first row is the one most freelancers get wrong. A Net 30 term on $8,000 of monthly
revenue means $8,000 of your own money, and a 20% margin business carries about $6,400
of real cost in that invoice.

## Late payment: what actually happens

Most late invoices are late by accident, not by intent. Someone approved it, a system
sent a reminder into the wrong queue, or the invoice arrived with a bank detail that
failed validation.

Two mechanisms handle this, and you need both:

1. **Due-date reminders.** Send a note before the due date confirming the amount and
   the date. This converts a passive process into an active one, and it is free.
2. **Late-payment terms.** A stated fee for late payment must be in the contract and on
   the invoice. For B2B work, 1.5% per month or the statutory rate in your jurisdiction,
   whichever is lower, is a common structure. For consumer-facing work, late-fee rules
   are often capped or prohibited outright — check your local rules before writing one.

Legal recovery is the last resort and the most expensive one. Small-claims filing fees
and lost time regularly exceed the invoice amount on small balances, and many
jurisdictions will not pursue invoices below a threshold. The
[late-payment guide](/guides/invoice-late-payment-guide/) walks
through an escalation ladder that tries to avoid that path.

## Common mistakes

- **Copying a term without checking the clock start.** "Net 30" alone is ambiguous in
  some contract templates. Write out the full definition.
- **Treating Net 60 as free flexibility.** At a 20% margin it costs a full extra month of
  runway per invoice.
- **Offering 2/10 without checking your cost of capital.** Below about 12% annual, the
  discount costs more than the financing it saves.
- **Not sending the invoice on time.** An invoice dated late shifts the whole clock
  against you, even under Net 30 from invoice date.
- **Chasing late invoices without an escalation ladder.** A single polite email, then
  silence, then a legal letter is the expensive version. Work the ladder in order.

## A simple collection schedule

Write the schedule into your calendar the day you send the invoice:

| Day | Action |
|---|---|
| 0 | Send invoice with due date, amount, and payment instructions |
| Due − 7 | Confirm receipt and amount; no payment expected yet |
| Due + 1 | Short note: "invoice [number], $X, was due yesterday" |
| Due + 8 | Second note with the late fee applied if the contract has one |
| Due + 21 | Escalate: phone call, then formal demand |
| Due + 45 | Formal demand letter; small-claims filing if the balance justifies it |

The gap between Due + 8 and Due + 21 is deliberate. Most late payments clear in that
window once a late fee is visible on the statement.

:::faq
Q: Does a longer payment term reduce the amount I can borrow against an invoice?
A: In the United States, an invoice you have already sent is generally not a receivable
you can borrow against before the work is done or clearly accepted — lenders typically
require payment or an approved contract. If you need working capital before payment,
a short-term facility or an early-payment discount from the client is a more reliable
path. Rules differ by jurisdiction, so confirm with your own lender.
Q: Should the invoice date match the date I finished the work?
A: Not necessarily. Many contracts bill on a monthly cycle or at a milestone, and
invoicing on the 1st for work performed in the previous month is normal. What matters is
that the contract says which date governs. Keep the invoice date and the period covered
in the same line item so there is nothing to dispute.
Q: What if the client asks to split an invoice across two months?
A: That is a payment plan, not a payment term, and you should write it as one: two
invoices with their own dates and due dates, or one invoice with two dated lines. A
single invoice with "50% now, 50% later" leaves the second half without a due date,
which is exactly the ambiguity that produces a late payment.
Q: Is Net 30 from invoice date or from receipt more common?
A: Both appear in real contracts. Net 30 from invoice date is simpler to administer and
favors the service provider; net 30 from receipt favors the buyer. The important thing
is that the document states which one it is, in words, so that neither side has to infer
it.
:::

:::sources
- [IRS — Recordkeeping requirements for business](https://www.irs.gov/businesses/small-businesses-self-employed/recordkeeping)
- [IRS — Deducting business expenses](https://www.irs.gov/businesses/small-businesses-self-employed/deducting-business-expenses)
- [Cornell LII — Uniform Commercial Code § 2-305 (Adequate Assent)](https://www.law.cornell.edu/ucc/2/2-305)
:::
