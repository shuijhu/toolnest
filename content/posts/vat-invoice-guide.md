---
title: What a VAT Invoice Must Show, and How to Number It
slug: vat-invoice-guide
kind: guide
category: invoicing
tools: vat-calculator
summary: A VAT invoice needs a unique number, a stated tax rate and amount, and a clear inclusive-or-exclusive price. Here is the numbering scheme and arithmetic.
published: 2026-12-17
updated: 2026-12-18
---
A valid VAT invoice needs four things above all else: a number that is never reused, the tax
rate and tax amount stated separately from the net price, an explicit statement of whether
the price includes VAT, and an issue date. Miss any one of them and the tax you charged can
be treated as not chargeable to the customer.

The mandatory field list is set by the jurisdiction you are registered in, not by a global
standard. What follows is the structure every VAT regime shares, the numbering scheme that
survives a fiscal year, and the arithmetic of the three ways to state the same sale.

## The five blocks every VAT invoice carries

| Block | Fields it carries | What it prevents |
|---|---|---|
| Seller | Legal name, address, tax registration number | A dispute about who is liable for the tax |
| Buyer | Legal name, address, tax registration number if registered | An undeductible invoice for your customer |
| Invoice identity | Unique number, issue date, due date | Two documents sharing one number |
| Tax | Net amount per line, rate, tax amount, total tax, gross total | A tax authority recalculating your return |
| References | Purchase order, contract number, period the work covers | A dispute about which line item is being paid |

Two details in that table cause most of the trouble. First, the buyer's registration number
is what lets you apply the reverse charge, so omitting it turns a valid B2B invoice into a
question. Second, the invoice number is the audit trail. If the series has a gap, you need an
explanation ready for the auditor.

## Worked example: the same €1,200 sale, stated three ways

Inputs: a design service supplied on 3 March, net price €1,200, VAT rate 20%. The 20% is an
example rate, not a rule: check the rate that applies where you are registered.

```
tax    = net × rate
       = 1,200 × 0.20
       = €240.00

gross  = net + tax
       = 1,200 + 240
       = €1,440.00

tax already inside a gross price:
net   = gross ÷ (1 + rate)
      = 1,440 ÷ 1.20
      = €1,200.00
```

| Layout | Net line | Tax line | Amount due |
|---|---|---|---|
| VAT exclusive | €1,200.00 | €240.00 at 20% | €1,440.00 |
| VAT inclusive, split out | €1,200.00 | €240.00 at 20% | €1,440.00 |
| VAT inclusive, one line | not shown | €240.00 included in €1,440.00 | €1,440.00 |

The first two layouts always carry the same two numbers, €1,200 and €240. The third hides
the net behind the gross, and it is the one that causes disputes, because a buyer who reads
"€1,440" on your quote expects €1,440 on the invoice. If your price is quoted inclusive,
say so on the quote in the same words you use on the invoice.

The extraction arithmetic matters more often than people expect. A shelf price of €120 at
20% contains €100 of net value and €20 of tax, not €24, because tax is a percentage of the
net amount and not of the gross. The [VAT calculator](/tools/vat-calculator/) runs both
directions and handles the reverse-charge mode.

## Numbering a series that survives the fiscal year

One unbroken sequence for every output document, never reused, never restarted inside a
year. Here is a scheme that works and the arithmetic that keeps it honest.

| Document | Number format | Series used | First number |
|---|---|---|---|
| FY2025 invoice | INV-2025-0001 … INV-2025-0147 | 147 invoices | 0001 |
| FY2025 credit note | INV-2025-CN-0001 … | separate series | 0001 |
| FY2026 invoice | INV-2026-0148 … | continues the count | 0148 |

```
invoices raised in FY2025      = 147
first FY2026 invoice number    = 147 + 1 = 148
```

Two rules make this hold. If the year sits inside the number, the full number stays unique
even if the counter restarts, but continuing the count is safer because an export that drops
the year prefix then has no duplicate. If the year does not sit inside the number, the
counter must never restart at all, not even after a change of accounting system.

Gaps are the other trap. Do not issue a number to a draft and then discard it. If an invoice
is voided, keep the document in the file marked as void, or follow the local rule for
cancelled invoices, and never let the sequence break. A client asking for "the invoice
before this one" is a sign your series has an unexplained hole.

## Reverse charge

Under the reverse charge mechanism, a business registered for VAT in one EU country supplies
a business registered in another. The supplier still accounts for the VAT, and the customer
claims it, so the customer pays the net amount only.

Your Europe’s guide to VAT rules for businesses sets out the conditions, and the arithmetic
on the invoice does not change: net €1,200, tax payable €0.00, amount due €1,200. What
changes is what the invoice has to say. Show "Reverse charge", show the rate that would
otherwise have applied, show €0.00 as the tax payable, and print the customer’s
registration number. A reverse-charge invoice that omits the customer’s number is the
commonest way to lose the reverse charge.

## Invoice, receipt, credit note

| Document | When you issue it | What it must carry | Tax effect |
|---|---|---|---|
| Invoice | You supplied goods or services and are owed money | The five blocks above | Output VAT becomes due |
| Receipt | You took payment for goods or services | Less detail: amount, date, method | Evidence of payment only |
| Credit note | You reduce an earlier invoice | Its own number, date, the original invoice number, the reason, the amount credited | Input VAT reversed |

A receipt does not replace an invoice. For B2B work, the buyer needs an invoice to process
payment and to claim input VAT, so a payment link and a receipt leave them without one. A
credit note must never be a negative line on the original invoice: it needs its own unique
number and must cite the invoice it corrects.

## Common mistakes

- **Reusing a number.** A recycled number breaks the audit trail for every document after
  it. If a series has a hole, explain it in writing before an auditor finds it.
- **Quoting inclusive and invoicing exclusive.** A €1,440 quote that becomes a €1,440
  invoice plus €240 of tax is a price increase the buyer did not agree to.
- **Applying the rate of your own country to every sale.** Your Europe’s VAT rates page
  makes clear that rates differ across the EU, and for cross-border supplies the rate
  follows the rules that apply where the customer is established.
- **Sending only a receipt to a business customer.** The customer cannot reclaim input VAT
  on a receipt, and will ask you for the invoice anyway.
- **Rounding every line.** Round the tax on each line and you can end up with a total that
  disagrees with the sum of the lines by a cent. Round the total and back-calculate.

## Keeping the records

The GOV.UK VAT overview explains that a registered business must keep records of its sales
and purchases and file returns on the scheduled cycle. The IRS guidance on recordkeeping
for small businesses makes the same point for income tax: keep the documents that let a
third party reconstruct the transaction.

Apply that to the numbering scheme. The number, the date, the net amount, the tax amount
and the rate are the five fields that turn a piece of paper into evidence. If all five are
present, a later dispute about the amount is an arithmetic question instead of a memory
contest. The [invoice generator](/tools/invoice-generator/) prints the issue date, the due
date and the tax breakdown on one page so those five fields are always on the document.

The [payment terms guide](/guides/invoice-payment-terms-guide/) covers the due date that
belongs on the same page, and the
[Net 30 versus Net 60 comparison](/compare/net-30-vs-net-60/) covers what that due date
costs in cash.

:::faq
Q: Can I restart the invoice number at the start of a fiscal year?
A: Only if the year is part of the number, so that INV-2026-0001 cannot collide with
INV-2025-0001. If your numbers carry no year, the counter must never restart, even after a
change of accounting system.
Q: What is the smallest change I should record as a separate document?
A: Any change to a document that has already been sent to a customer. A credit note with
its own number and a reference to the original invoice is the safe route; a revised PDF
with the same number is not.
Q: Does a credit note need its own numbering series?
A: Most regimes allow a separate credit-note series as long as each credit note carries a
unique number and cites the invoice it corrects, but some require a shared series. Check
the rule in your jurisdiction before you pick the format.
Q: What rate do I print on a reverse-charge invoice?
A: The rate that would have applied, with the tax payable shown as €0.00, the words
"Reverse charge" beside it, and the customer’s VAT registration number printed on the
invoice.
Q: Do I need a full invoice for a €25 sale?
A: Set your own policy, for example a full invoice above €50 and a receipt below it, then
check the statutory threshold with your tax authority, because the local limit differs by
jurisdiction.
:::

:::sources
- [GOV.UK — VAT (tax overview)](https://www.gov.uk/browse/tax/vat)
- [Your Europe — VAT rules for businesses](https://europa.eu/youreurope/business/taxation/vat/vat-rules/index_en.htm)
- [Your Europe — VAT rates across the EU](https://europa.eu/youreurope/business/taxation/vat/index_en.htm)
- [IRS — Recordkeeping requirements for business](https://www.irs.gov/businesses/small-businesses-self-employed/recordkeeping)
:::
