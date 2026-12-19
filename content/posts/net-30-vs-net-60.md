---
title: Net 30 vs Net 60: Cash Flow Against Client Confidence
slug: net-30-vs-net-60
kind: compare
category: invoicing
tools: invoice-generator
summary: Net 60 costs you 30 extra days of financing on every invoice. Here is the cash-flow arithmetic, the decision table, and when to refuse both terms.
published: 2026-12-15
updated: 2026-12-15
---
Net 30 is the default choice, and Net 60 should only be offered when the client buys it with
something: a higher price, more volume, or a deposit up front. The gap between the two is
not a matter of taste. On an $18,000 invoice it is 30 extra days of financing, about $118 of
money that sits in someone else's account, and roughly one extra month of your fixed costs
per invoice in flight.

What follows gives you the arithmetic first, then a decision table you can read in a
client call, then the cases where neither term is the right answer.

## What the two terms actually differ by

| Dimension | Net 30 | Net 60 |
|---|---|---|
| Calendar days from invoice date to due date | 30 | 60 |
| Financing cost of the delay on an $18,000 invoice at 8% annual | $118.36 | $236.71 |
| Average money outstanding on $18,000 billed monthly | $9,000 | $18,000 |
| Months of $6,000 fixed costs that balance covers | 1.5 | 3 |
| First sign of a problem invoice | Day 31 | Day 61 |
| What the client receives | One month of working capital | Two months of working capital |
| What it says about you | You can carry a month of unpaid work | You can carry two |
| Fits a known monthly payment run | Yes | Unnecessary |
| Fits a slow procurement cycle | Tight | Correct |
| Effect on price | Rarely discussed | Often used to win work instead of cutting price |

The fourth row is the one that decides it for a small business. At $6,000 of monthly cash
costs, a Net 30 term leaves you carrying a month and a half of overhead. A Net 60 term
leaves you carrying three. A business with no buffer does not have a payment-term problem
so much as a funding problem wearing a payment-term costume.

## The cash-flow arithmetic

Assumptions for this worked example, stated so you can replace them: monthly billing of
$18,000, fixed cash costs of $6,000 a month, and a cost of money of 8% a year.

```
single invoice, Net 60 instead of Net 30:
  extra days      = 30
  financing cost  = 18,000 × 0.08 × (30 ÷ 365)
                  = 18,000 × 0.08 × 0.0822
                  = $118.36

steady billing, one extra $18,000 invoice outstanding at any time:
  extra outstanding = 18,000 − 9,000 = 9,000
  annual cost       = 9,000 × 0.08 = $720 a year
```

| Measure | Net 30 | Net 60 | Difference |
|---|---|---|---|
| Days to payment on one invoice | 30 | 60 | 30 days |
| Average outstanding on $18,000 monthly billing | $9,000 | $18,000 | $9,000 |
| Fixed costs covered by that balance | 1.5 months | 3 months | 1.5 months |
| Financing cost of one invoice at 8% annual | $118.36 | $236.71 | $118.36 |
| Annual financing cost at $18,000 monthly billing | $592 | $1,184 | $592 |

The last row is the one to put next to a price quote. If a client offers Net 60 in exchange
for a 2% discount on an $18,000 invoice, that discount is $360 a year in lost margin against
$592 in financing cost, before you count the late-payment risk that comes with a longer
window. That trade does not work on these numbers. It works if the discount buys you a
repeat order worth more than the difference.

There is a second cost that never appears in the spreadsheet: a longer term delays the
moment you learn that a client cannot pay. On Net 30 you find out on day 31. On Net 60 you
find out on day 61, a month later, with a month of your time spent on work you will not be
paid for. The IRS guidance on estimated taxes for the self-employed makes the same point
from the other side: the tax bill arrives on the government's schedule, not the client's.

## Decision table: Net 30 or Net 60

| Your situation | Choose Net 30 | Choose Net 60 |
|---|---|---|
| First invoice to a new client | Yes | No — trust has not been earned yet |
| Client pays on a fixed monthly run on the 5th | Yes | No — the extra 30 days are free money you gave away |
| Enterprise buyer with a purchase-order cycle longer than a month | No | Yes |
| You hold less than two months of costs in reserve | Yes | No |
| The client is a public body or a large enterprise that publishes supplier terms | No | Yes |
| You are bidding against a supplier quoting Net 60 | Yes, and offer a discount | No — matching the term without adjusting price |
| Recurring retainer billed monthly with auto-pay | Yes | No — billing one month behind on a retainer is pure risk |
| One-off project worth under $2,000 | Yes | No — the financing cost is a rounding error against the effort |
| Project worth $15,000+ with a documented approval cycle | No | Yes, ideally with a deposit |
| The work is finished and delivered in full before you invoice | Either | Either — the delay is on the balance sheet, not the delivery |

Read the last row carefully. If the work is already delivered, the client is holding your
finished output for 60 days. That is a working-capital loan from you to them, and it is
harder to defend than the same term on work that is still in progress.

## When neither is right

There are five answers that beat both terms, and they are worth more than arguing about 30
against 60.

1. **Milestone billing.** Split a project into 30% on signature, 40% at the first delivery
   and 30% on acceptance. The average wait drops by weeks and you are not financing the
   client's entire project.
2. **A deposit up front.** For a fixed-fee project that starts with your labour, a 30%
   deposit pays your first month while the client takes 60 days to process the invoice.
3. **Net 15 with a 2/10 discount.** If the client can automate payment, a shorter term plus
   a small discount for paying inside 10 days often beats a longer term at full price. Run
   the numbers in the [percentage calculator](/tools/percentage-calculator/) before you
   offer it.
4. **Monthly billing for monthly work.** If you deliver every month, bill every month. It
   removes the "end of project" cliff, and it is the arrangement that keeps a small
   business solvent.
5. **A standing order or direct debit.** The term stops being the point when the payment
   date is fixed by both sides.

There is also a case for refusing both: if the client will not pay on any published schedule
until you chase them, the term is not the problem. Say that plainly, ask for the payment
run dates, and put the answer in writing.

## Writing the term so it holds

Whatever you agree, the document has to say which clock is running. "Net 30" on its own is
ambiguous enough that some templates read it from the invoice date and some read it from
the date the client received the invoice, and eight days of email follow the difference.
Write "payment due 30 calendar days from the invoice date" and print both dates. The
[invoice generator](/tools/invoice-generator/) puts the issue date and the due date on the
page so you can check them before you send.

Payment terms are part of the contract, not a courtesy. UCC § 2-305 on the formation of a
contract with conflicting terms is the rule to know about when both sides send their own
terms — a late-payment clause in your contract and a different one in the client's purchase
order can end up in a dispute you did not plan for. Agree the term, the fee structure and
the clock in writing before the work starts. The IRS recordkeeping guidance is the reason to
keep that agreement with the invoices: the document that supports what you billed is the
document you need when payment is late. The
[payment terms guide](/guides/invoice-payment-terms-guide/) works through the definitions,
and the [late payment guide](/guides/invoice-late-payment-guide/) covers what to do once a
date passes.

:::faq
Q: Does Net 60 make me look more established to a client?
A: It signals that you can finance their project, which some clients read as scale and some
read as desperation for work. If the client needs 60 days, say so openly and price for it
rather than absorbing the cost quietly.
Q: Which term should I use for a first invoice to a new client?
A: Net 30. The extra 30 days buys nothing on an invoice where the relationship is not yet
established and the risk of a slow payer is at its highest.
Q: Can I charge more for Net 60?
A: Often the cleanest trade. If a client wants 60 days, price the 30 extra days of financing
into the quote rather than letting it come out of your margin.
Q: What if the client asks for Net 45 or Net 60 but pays on time anyway?
A: Keep the published term. Terms that drift upward with every request end up at Net 90 in
a year, and every one of those days is funded by you.
Q: Is Net 60 ever better than a deposit?
A: When the client's procurement process genuinely cannot be shortened, because a deposit
does not get you paid faster — it gets you paid sooner while you wait. Where a deposit is
acceptable, it beats any term.
:::

:::sources
- [IRS — Estimated taxes for self-employed](https://www.irs.gov/businesses/small-businesses-self-employed/estimated-taxes)
- [IRS — Recordkeeping requirements for business](https://www.irs.gov/businesses/small-businesses-self-employed/recordkeeping)
- [Cornell LII — Uniform Commercial Code § 2-305 (Adequate Assent)](https://www.law.cornell.edu/ucc/2/2-305)
:::
