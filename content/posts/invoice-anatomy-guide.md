---
title: Invoice Anatomy: The Fields Buyers Check First
slug: invoice-anatomy-guide
kind: guide
category: invoicing
tools: invoice-generator
summary: The 13 fields buyers check on every invoice, why a missing purchase-order number blocks payment, and how sequential numbering proves a record is complete.
published: 2026-11-29
updated: 2026-12-18
---
An invoice is a machine that answers eight questions in a fixed order: who you are, who you are
billing, under whose authority, which document this is, how much, and how to pay. Get those
right and a 13-field invoice is routine work. Get the first two wrong and it never reaches a
payment system at all.

The three fields that block payment most often are the client billing address, the purchase
order number, and the invoice number. Each one costs one round trip through the payables team,
and each one is avoidable with a template.

## The eight checks a buyer makes, in order

| Check | What the buyer looks for | If it fails | Typical outcome |
|---|---|---|---|
| 1. Supplier identity | Legal name, address, tax ID | No supplier record match | Returned for correction |
| 2. Authority | PO or cost-centre number | Nothing to authorise | Routed to the requester |
| 3. Document identity | Unique invoice number, issue date | Duplicate check fails | Held as a possible duplicate |
| 4. Timing | Due date consistent with the terms | Conflicts with the contract | Finance queries the contract |
| 5. Arithmetic | Subtotal, discount and tax as separate lines | Total does not tie to the lines | Returned for correction |
| 6. Money | Currency stated once, amount in figures and words | Currency ambiguous | Payment rejected at the bank |
| 7. Compliance | Tax ID, VAT number, invoice type | Regulatory check fails | Blocked by the tax system |
| 8. Payment | Account name matches the payer, clear instructions | Payment run cannot match | Returned |

Checks 1 to 3 are identity. Checks 4 to 7 are arithmetic and compliance. Check 8 is delivery.
Most invoices that stall fail in the first group, which is why the field order on the page
matters as much as the field list.

## The thirteen fields

| Field | What goes in it | Why the buyer needs it | Trap if wrong |
|---|---|---|---|
| 1. Legal name | Registered entity name, plus trading name if different | Creates the supplier record | Trading name only, so no match |
| 2. Your address | Address as registered, with the postcode | Confirms which entity is billing | Missing country on cross-border invoices |
| 3. Your tax ID | EIN, VAT number or company number | Tax compliance and set-up | Number that belongs to a different entity |
| 4. Client billing address | Address from the contract or the purchase order | Routes to the right AP team | Using the delivery site, not the billing site |
| 5. PO or cost centre | Buyer reference string, exactly as issued | Authorises the spend | Omitting it when the buyer issued one |
| 6. Invoice number | Unique and sequential within the series | Prevents duplicate payment | Reusing a number after a correction |
| 7. Issue date | Date the invoice was issued | Starts the payment clock | Date typed from a later week |
| 8. Due date and terms | Net 30, 45 or 60 with the calendar date | Tells AP when to pay | "On receipt" with no date |
| 9. Line items | Description, quantity, unit, unit price | Confirms delivery matches the PO | One lump-sum line named "services" |
| 10. Currency | Stated once, repeated per line if mixed | Stops the wrong-currency payment | Amount with no currency symbol |
| 11. Subtotal, discount, tax | Three separate lines | Lets AP verify the arithmetic | Tax hidden inside the total |
| 12. Total amount due | Figures, and words for large values | The number that goes on the payment file | Total disagrees with the lines |
| 13. Payment instructions | Account name, IBAN or routing detail, human contact | Gets the money sent correctly | Account name differs from the payer |

Field 5 deserves emphasis. A purchase order number is not paperwork for the buyer's benefit. It
is the key that ties your invoice to an approved commitment, and buyers who run purchase-order
control will not release a payment without it.

## A complete invoice, worked through

Inputs for invoice INV-2026-0147: three line items, a 10% discount for a launch customer, and
a 20% tax rate.

```
line 1  discovery workshop      8 h x $150.00 = $1,200.00
line 2  interface design       24 h x $135.00 = $3,240.00
line 3  front-end build        40 h x $120.00 = $4,800.00
subtotal                        = 1,200.00 + 3,240.00 + 4,800.00 = $9,240.00
discount (launch customer, 10%) = 9,240.00 x 0.10                  = $  924.00
taxable base                    = 9,240.00 - 924.00                = $8,316.00
tax at 20%                      = 8,316.00 x 0.20                  = $1,663.20
total due                       = 8,316.00 + 1,663.20              = $9,979.20
```

Result: an invoice for $9,979.20, issued 2026-12-20, due 2027-01-19 under Net 30 terms. Every
total is visible as its own line, so an AP clerk can check the arithmetic without contacting
you. The 20% rate used here belongs to this one invoice; the rate that applies to your invoices
comes from the tax rules of your jurisdiction and has to be checked against the authoritative
source, not carried over from a template.

The [invoice generator](/tools/invoice-generator/) computes the same chain from the line items,
discount and tax rate, so the subtotal, tax and total always agree with each other. The
[percentage calculator](/tools/percentage-calculator/) gives you the discount and tax amounts
as line items in the same format, so the arithmetic on the page can be re-derived by the buyer.

## Numbering and the sequential control

The invoice number is the control that ties the document to the record. A workable scheme has
three parts: a prefix for the series, the year, and a running sequence. INV-2026-0147 tells a
reader which series it belongs to, which tax year it falls in, and that it is the 147th
document in that series.

The sequence must be dense. If number 0119 was issued by mistake and cancelled, the register
still records 0119, marked cancelled. If 0119 simply disappears, the series has a hole in it and
every later number becomes suspect.

Worked reconciliation for one year:

```
numbers issued in series INV-2026-0001 .. INV-2026-0147 = 147
less numbers cancelled before issue                       =   1  (0119)
live invoices                                             = 146
sum of live invoice totals                                = $386,412.00
payments received                                         = $341,930.00
receivables still open                                    = $ 44,482.00
check: 341,930.00 + 44,482.00 = $386,412.00                = balanced
```

Result: the register proves that every invoice issued was either paid or is still owed, with
no unexplained number in between. Open receivables of $44,482 are 11.5% of the $386,412
billed, which is the figure to watch month by month.

Never edit a sent invoice in place. Issue a credit note and a replacement, both linked to the
original number, so the trail stays dense and the arithmetic stays verifiable. The
[invoice payment terms guide](/guides/invoice-payment-terms-guide/) covers the due date that
belongs in field 8, and the [VAT invoice guide](/guides/vat-invoice-guide/) covers the tax
numbering rules when your jurisdiction requires a separate VAT series.

## Common mistakes

- **Sending a scanned or flattened PDF.** Text cannot be copied, searched or matched to a PO.
  Send a text-based PDF or an original document.
- **Omitting the PO number** because the client did not mention it. Ask at kickoff and put the
  reference in your template.
- **Rewriting a sent invoice.** Change nothing after issue; use a credit note and a reissue.
- **Changing bank details without telling anyone in writing.** Accounts payable teams verify
  changes by voice to a number they already hold, so a silent change to a PDF can freeze the
  payment. Tell the buyer before the change, not with the invoice.
- **Putting tax inside the total.** A buyer who cannot separate tax cannot process it, and may
  deduct the whole amount from their own costs.

## The tax fields, and where they come from

Field 3 is not optional in most jurisdictions. US buyers request Form W-9 from suppliers, and
the legal name and taxpayer identification number on it are the same values buyers check when
they set up a supplier record. If you invoice in the United States without an employer
identification number, you need one from the IRS before the first invoice goes out.

VAT works similarly in Europe. GOV.UK's VAT overview sets out the registration threshold and
the obligation to show a VAT number on invoices, and Your Europe's VAT rules for businesses
covers what an invoice must contain. The [VAT calculator](/tools/vat-calculator/) produces the
tax amount for a given rate so it can sit on its own line as field 11 requires. Registration
thresholds, rates and required fields differ by country, so check your own position against
the official source for your jurisdiction, or ask an adviser.

:::faq
Q: How many fields does a compliant invoice need?
A: Thirteen in the structure above, and three of them (billing address, PO number, invoice
number) are the ones that most often cause a return.
Q: Should the total be written out in words?
A: For most invoices no, but it costs nothing on larger ones and some buyer systems still check
it. Keep the two forms identical, because a mismatch is read as an error.
Q: What is the safest numbering scheme for a small business?
A: PREFIX-YEAR-SEQUENCE, for example INV-2026-0147, with the register kept in a spreadsheet or
tool that cannot reuse a number.
Q: How do I invoice a client that has no purchase order system?
A: Ask for a written confirmation of the engagement and put its reference in the PO field,
marked as a client reference. An empty field is an open question to the payables team.
Q: How long should I keep issued invoices and the register?
A: Long enough to cover your tax filing and any limitation period for the jurisdictions you
invoice in, which the IRS recordkeeping guidance sets out for US filers and which differs
elsewhere. Check the retention rule for your own filing position.
:::

:::sources
- [IRS — Form W-9, Request for Taxpayer Identification Number](https://www.irs.gov/forms-pubs/about-form-w-9)
- [IRS — Apply for an Employer Identification Number (EIN)](https://www.irs.gov/businesses/small-businesses-self-employed/apply-for-an-employer-identification-number-ein-online)
- [GOV.UK — VAT (tax overview)](https://www.gov.uk/browse/tax/vat)
- [Your Europe — VAT rules for businesses](https://europa.eu/youreurope/business/taxation/vat/vat-rules/index_en.htm)
:::
