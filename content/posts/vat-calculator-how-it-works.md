---
title: How the VAT Calculator Splits Net and Gross Amounts
slug: vat-calculator-how-it-works
kind: tool
category: finance
tools: vat-calculator
summary: How the VAT calculator splits a gross price into net and tax, what the reverse-charge switch really does, and why the preset rate is not the law.
published: 2026-12-14
updated: 2026-12-14
---
The VAT calculator answers two questions in opposite directions: what does a net price become
once tax is added, and what net amount is hiding inside a price that already includes tax. The
second direction is the one people get wrong, because tax is a percentage of the net figure
inside the price, not of the price itself.

There is one more behaviour worth knowing before you use it. The reverse-charge switch does
not just zero the tax line. In extract-from-gross mode it still removes the tax from the
amount first and then zeroes it, so the total it prints is smaller than the number you typed.
That is a deliberate consequence of the order the calculation runs in, and it is covered
below.

## Two directions, one amount field

| Mode | What the amount you type means | What you get out |
|---|---|---|
| Net — add tax on top | The price before tax | Net, tax, gross, tax as a share of gross |
| Gross — extract tax from it | The price the customer actually pays | Net, tax, gross, tax as a share of gross |

The calculator shows four figures: the gross total, the net amount, the tax amount, and the
tax as a percentage of the gross. Below them a breakdown table repeats the amount you entered
and the rate it applied, which is the part worth reading before you copy anything onto an
invoice. Nothing is printed with a currency symbol — the output is bare numbers, because one
calculator serves VAT, GST and sales tax alike.

## The formula

```
mode = net:                          mode = gross:
  net  = amount                        net  = amount ÷ (1 + rate)   // rate > 0
  tax  = net × rate                    tax  = amount − net
                                        // rate = 0 → net = amount, tax = 0

if reverseCharge is on:
  tax = 0

gross = net + tax
shareOfGross = gross ? ( tax ÷ gross × 100 ) : 0
```

The rate is stored as a fraction, so 20 in the rate box means 0.20 in the formula. The
extract-from-gross branch is guarded against a zero rate, so a rate of 0 never divides by
zero and never produces an error.

## Worked example: pulling VAT out of a gross price

Assume a client hands you a price of 1,200.00 that is stated VAT-inclusive, at 20%.

```
net  = 1,200.00 ÷ (1 + 0.20) = 1,000.00
tax  = 1,200.00 − 1,000.00    =   200.00
gross = 1,000.00 + 200.00     = 1,200.00
share = 200.00 ÷ 1,200.00 × 100 =  16.67%
```

The same 1,200.00 is the answer in both directions, but with different inputs. Type 1,000.00
in net mode and the calculator returns the identical 1,000.00 net, 200.00 tax and 1,200.00
gross. The four output figures are the same; the meaning of the input is not.

Notice that the tax is 20% of the net amount but 16.67% of the gross price. That 16.67% is
the figure the tool labels as the tax share of gross, and it is the number to compare
against a shelf price if you are checking whether a retail quote included tax at all.

## The reverse-charge switch, and the trap inside it

Tick the reverse-charge box and the tax line is set to zero, because under that mechanism
the customer accounts for the tax themselves rather than paying it to you.

What the switch does not do is skip the extraction step. Check the two cases with the same
input of 1,200.00 at 20%:

| Mode | Reverse charge | Net | Tax | Gross |
|---|---|---|---|---|
| Net | off | 1,000.00 | 200.00 | 1,200.00 |
| Gross | off | 1,000.00 | 200.00 | 1,200.00 |
| Net | on | 1,000.00 | 0.00 | 1,000.00 |
| Gross | on | 1,000.00 | 0.00 | 1,000.00 |

Read the last row again: with reverse charge on and gross mode selected, the tool first
computes net = 1,000.00 from your 1,200.00 input, then sets the tax to zero, then reports a
gross of 1,000.00. The number you typed is not what comes out.

That is arithmetic, not a fault. It is simply the wrong mode for a reverse-charge invoice.
A reverse-charge invoice is built from a net amount, so select net mode and type the net
figure. Reserve extract-from-gross mode for prices that genuinely include tax and need
splitting.

## Rounding and precision

All four output figures are rounded to two decimals for display, and the rate is shown to
two decimals in the breakdown table (20.00%, not 20%). The internal arithmetic keeps full
floating-point precision, so the displayed tax and the displayed net always add back to the
displayed gross. A 7.25% rate on a gross 1,000.00 gives net 932.40, tax 67.60 and gross
1,000.00, with the tax share of gross at 6.76%.

If you need the tax to the cent for a filing, take the figure the tool prints rather than
recomputing it from the rounded net.

## The presets load a number, not a rule

The country dropdown carries thirteen rate presets, from Germany at 19% to Sweden at 25%,
plus a 7.25% United States sales-tax figure, Canada at 5%, Australia at 10%, India at 18%
and China at 13%. Selecting one writes that number into the rate field. That is all it
does — it does not change your obligations, and it does not know where your customer is.

Two details catch people out. First, the dropdown starts on "Custom rate" while the rate
field starts on 20, so the label and the number can disagree before you touch anything.
Second, if you type a rate that is not exactly one of the preset values — 19.5, for example
— the dropdown switches to "Custom rate". If you type a rate that happens to match a
preset, such as 20, the dropdown keeps whatever country was selected. After any change,
read the rate field rather than the dropdown label.

Rates change, reduced rates apply to specific goods, and the rate that applies depends on
where the supply is treated as taking place. GOV.UK's VAT overview sets out the UK
framework, and Your Europe's VAT rules for businesses covers the EU position. Your Europe's
rate table lists the rates by member state. Treat every number in the preset list as a
starting point and check the rate that applies to your own supply.

## Edge cases

| Input | Result |
|---|---|
| Amount 0.00, rate 20% | Net 0.00, tax 0.00, gross 0.00, share 0.00% |
| Rate 0%, gross mode | Net equals the amount, tax 0.00, gross equals the amount |
| Rate 0%, net mode | Tax 0.00, gross equals the net |
| Blank amount | Treated as 0.00 and every output follows |
| Rate typed as "20.0" | Not a preset key, so the dropdown switches to "Custom rate" |

## What this tool does not cover

- **Place of supply.** It does not decide whether your customer is in your country, in
  another member state, or outside the EU. That determination drives which rate applies and
  whether reverse charge is even permitted, and it is a legal question, not a calculation.
- **One Stop Shop and OSS reporting.** There is no threshold logic, no destination-country
  lookup and no return filing. OSS rules vary by country and by service type, so check your
  local rules rather than inferring them from a rate.
- **Multi-country reverse charge.** The reverse-charge switch sets the tax to zero wherever
  you tick it. It does not verify your customer's VAT number, their country, or whether the
  supply qualifies.
- **Exempt and zero-rated supplies.** A 0% rate and an exempt supply print identically here.
  Only the first is a tax rate; the second means no tax and no right to recover input tax.
  The [VAT invoice guide](/guides/vat-invoice-guide/) covers what has to appear on the
  document for each case.
- **Currency.** No conversion happens. Convert first, then split.
- **Filing.** Nothing is reported or filed anywhere.

To put the result onto a document, take the net and tax figures and build the invoice with
the [invoice generator](/tools/invoice-generator/), which applies tax to a discounted
subtotal and prints the tax as its own line. For the percentage behind the share figure,
the [percentage calculator](/tools/percentage-calculator/) will show the same relationship
between a base and a percentage of it.

:::faq
Q: Why does extracting VAT from a gross price give a smaller tax figure than 20% of it?
A: Because VAT is charged on the net amount inside the price. A gross 1,200.00 at 20%
contains 1,000.00 of net value, and the tax inside it is 200.00 — which is 16.67% of the
gross figure, not 20%.
Q: I ticked reverse charge and the total changed. What happened?
A: In extract-from-gross mode the tool removes the tax from the amount first and then sets
the tax to zero, so a 1,200.00 input returns a gross of 1,000.00. Switch to net mode and
enter the net amount instead, which is how a reverse-charge invoice is built.
Q: Which rate should I use for my invoice?
A: The rate that applies to your supply in your jurisdiction, which depends on what you are
selling and where the customer is treated as being. The dropdown only loads a number.
Check GOV.UK or Your Europe for the position that applies to you.
Q: Is a 0% rate the same as an exempt supply?
A: No. A 0% rate is a tax rate with no tax charged. An exempt supply is outside the scope of
tax entirely and carries different reporting and recovery consequences. The calculator shows
both as a zero tax line.
Q: Does the output include a currency symbol?
A: No. The figures are plain numbers, so the same result applies to VAT, GST and sales tax.
Label them yourself on the invoice.
:::

:::sources
- [GOV.UK — VAT (tax overview)](https://www.gov.uk/browse/tax/vat)
- [Your Europe — VAT rules for businesses](https://europa.eu/youreurope/business/taxation/vat/vat-rules/index_en.htm)
- [Your Europe — VAT rates across the EU](https://europa.eu/youreurope/business/taxation/vat/index_en.htm)
:::
