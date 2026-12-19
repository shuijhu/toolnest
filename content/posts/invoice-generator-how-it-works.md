---
title: How the Invoice Generator Calculates Tax and Totals
slug: invoice-generator-how-it-works
kind: tool
category: invoicing
tools: invoice-generator
summary: The invoice generator sums quantity x rate, subtracts a flat discount, then taxes what is left. The formula, the rounding rules, and the edge cases.
published: 2026-12-14
updated: 2026-12-14
---
Three numbers decide what a client pays: the subtotal built from your line items, the discount
you take off that subtotal, and the tax charged on what remains. The
[invoice generator](/tools/invoice-generator/) computes exactly that, in one fixed order, and
does nothing else. It does not convert currencies, it does not apply late-payment terms, and
it does not keep a record of your clients.

The fixed order matters more than it sounds. Tax is charged on the discounted subtotal, never
on the gross subtotal, and every figure is rounded only when it is printed, so the arithmetic
underneath keeps full precision. Two consequences follow. A discount larger than your subtotal
produces a total of zero. And a fractional quantity can make the printed total differ from the
sum of the printed lines by one cent.

## The fields, and what happens when you fill them wrong

| Field | Type | Typical value | If you get it wrong |
|---|---|---|---|
| Description | text | "Discovery workshop" | A blank row prints the word "Item" |
| Quantity | number, 2 decimals | 12 | Blank or unparseable becomes 0.00, so the line adds nothing |
| Rate | number, 2 decimals | 95.00 | The rate is the price of one unit, not the line total |
| Currency | select | USD | Changes the symbol only; the numbers never change |
| Tax rate (%) | number, 1 decimal | 20 | Applied to the discounted subtotal, printed beside the tax amount |
| Discount | number, 2 decimals | 200.00 | A flat currency amount, not a percentage |
| Issue date | date | today | Independent of the due date; changing it does not move the due date |
| Due date | date | today + 30 days | Printed as day-month-year, for example 18 Dec 2026 |
| Invoice number | text | INV-2026-12-18 | Default is the year and today's date; edit it if you backdate |
| Notes | text | bank details, payment terms | Printed as a footer; the tool does not interpret it |

Two of those rows catch people out. The discount box is money, so a "10% off" deal has to be
converted by hand into a currency amount. And the date fields are wired to nothing: the due
date is set to 30 days after today when the page opens, but from that moment the two dates
move independently.

## The formula

```
subtotal = Σ ( quantity × rate )          // every row, summed in order
discount = the amount you typed           // flat currency, never a percentage
taxable  = max( 0, subtotal − discount )  // clamped at zero
tax      = taxable × taxRate ÷ 100
total    = taxable + tax
```

There is no rounding inside that chain. The `max(0, …)` clamp is the only branch in it, and
it is the only line that can behave in a way you did not type.

## Worked example: a retainer month

| Line | Quantity | Rate | Amount |
|---|---|---|---|
| Product design and build retainer | 1 | 1,500.00 | 1,500.00 |
| Development hours | 12 | 95.00 | 1,140.00 |
| Discovery workshop | 2 | 640.00 | 1,280.00 |

```
subtotal = 1,500.00 + 1,140.00 + 1,280.00 = 3,920.00
discount = 200.00
taxable  = 3,920.00 − 200.00             = 3,720.00
tax      = 3,720.00 × 20 ÷ 100            = 744.00
total    = 3,720.00 + 744.00              = 4,464.00
```

The printed invoice shows a subtotal of 3,920.00, a discount of 200.00, tax of 744.00 (20%),
and a total due of 4,464.00. Show the tax as its own line rather than folding it into the
total: your client reconciles against their own books, and a single blended figure is the
thing that starts an email thread.

## Rounding and precision

Two different rounding rules apply, and they are not the same rule.

- **Amounts print with two decimals** and thousands separators, so 4,464 and 4,464.00 both
  appear as 4,464.00.
- **The quantity column prints with no decimals.** A line for 1.5 hours at 63.33 prints a
  quantity of 2, because that column is formatted for whole units.

Rounding happens at display time only. The totals are calculated from unrounded values and
then formatted, which is why a printed total can disagree with the printed lines by a cent:

```
1.5 hours × 63.33              = 94.995      → prints 95.00
tax at 20% of 94.995           = 18.999      → prints 19.00
total                          = 113.994     → prints 113.99
printed lines added up         = 95.00 + 19.00 = 114.00
```

The printed total is 113.99 and the printed lines add to 114.00. If you bill fractional
hours, round the line amount yourself before you enter it, so the document reconciles on its
face. If you bill whole hours or fixed units, this never comes up.

## Edge cases

| Input | What the tool shows | Why |
|---|---|---|
| Blank quantity | Amount 0.00 | A blank field parses as zero, not as an error |
| Blank description | "Item" | A placeholder keeps the table row intact |
| Quantity 0 | Amount 0.00, row still listed | The row is kept even when it contributes nothing |
| One line at −100.00 | Amount −100.00, subtotal −100.00, taxable 0.00, tax 0.00, total 0.00 | The clamp stops the taxable amount going negative |
| Discount 500.00 on a 300.00 subtotal | Subtotal 300.00, Discount 500.00, Tax 0.00, Total 0.00 | Taxable clamps to 0, but the discount line still prints 500.00 |
| Discount −50.00 on a 100.00 subtotal | Taxable 150.00, tax 30.00, total 180.00 | A negative discount enlarges the taxable amount |
| One line at 1,000,000.00 | Subtotal 1,000,000.00, tax 200,000.00, total 1,200,000.00 | There is no upper limit in the code |

The third row of that table is the one that reaches a client. A discount typed by mistake in
place of a decimal point does not produce an error; it produces an invoice whose printed
lines do not add up to the printed total. Read the preview before you print, every time.

## What this tool does not cover

- **Currency conversion.** The currency select swaps the symbol between $, €, £, ¥, C$ and
  A$. The underlying numbers are exactly what you typed. For a multi-currency invoice, convert
  the rate yourself first, and keep the original currency on the line description.
- **Late-payment terms or fees.** There is no due-date tracking, no reminder schedule and no
  interest calculation. Payment terms belong in the notes field, and the collection schedule
  belongs in your calendar — the escalation ladder in
  [chasing late invoices](/guides/invoice-late-payment-guide/) shows the timings.
- **PDF file generation.** "Print / Save as PDF" opens your browser's own print dialog and
  the browser produces the file. Nothing is uploaded and nothing is stored, so save the PDF
  to disk yourself.
- **Client records.** No account, no database, no history. The IRS recordkeeping guidance
  expects you to be able to show what you billed and what you received, so the copy you print
  and send is the only copy that exists. The line-item detail that satisfies the IRS
  guidance on business expenses comes from this page, not from the tool.
- **Tax classification.** One flat rate is applied to the whole invoice. The tool cannot tell
  you whether a supply is standard-rated, reduced-rated, zero-rated, reverse-charged or
  outside the scope of tax. Your Europe VAT rules for businesses set out the obligations, so
  check the rate and the wording for your own jurisdiction before you send.
- **Margin and rate sanity checks.** The tool will happily print a total of 0.00. Use the
  [profit margin calculator](/tools/profit-margin-calculator/) to check that the rate on a
  line is the rate you meant to quote.

:::faq
Q: Is the discount a percentage or an amount?
A: An amount in the invoice's own currency. A 10% discount on a 3,920.00 subtotal means typing
392.00. There is no percentage field for the discount, and the tool will not convert one for
you.
Q: Why is the printed total a cent lower than my printed lines add up to?
A: Totals are computed from unrounded values and rounded only when they are printed. The
94.995 example above produces a printed subtotal of 95.00, a printed tax of 19.00 and a
printed total of 113.99. Round your line amounts before entering them if the document has to
reconcile on its face.
Q: Does the tool convert dollars into euros?
A: No. The currency selector changes the symbol only. Enter the numbers in the currency you
are invoicing in.
Q: Can I save the invoice as a PDF?
A: Press "Print / Save as PDF" and choose "Save as PDF" as the destination in your browser's
print dialog. The file comes from the browser, not from the tool, and you should save it
yourself.
Q: What happens if the due date is earlier than the issue date?
A: Nothing is blocked or flagged. The two date fields are independent, and the tool does not
check the order of them. You are responsible for setting the term that your contract agreed.
:::

:::sources
- [IRS — Recordkeeping requirements for business](https://www.irs.gov/businesses/small-businesses-self-employed/recordkeeping)
- [IRS — Deducting business expenses](https://www.irs.gov/businesses/small-businesses-self-employed/deducting-business-expenses)
- [Your Europe — VAT rules for businesses](https://europa.eu/youreurope/business/taxation/vat/vat-rules/index_en.htm)
:::
