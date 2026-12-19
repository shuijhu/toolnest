---
title: How the Unit Converter Turns One Unit Into Another
slug: unit-converter-how-it-works
kind: tool
category: quickmath
tools: unit-converter
summary: Every conversion is one multiply and one divide, except temperature. 1 GiB is exactly 1,073,741,824 bytes, while 100 degrees C becomes 212.00 F.
published: 2026-12-18
updated: 2026-12-18
---
Every conversion on the [unit converter](/tools/unit-converter/) page is one multiplication and one division, with a single exception. 1 GiB becomes 1,073,741,824 bytes because 1073741824 divided by 1 is exact, while 100 °C becomes 212.00 °F because temperature is not a ratio at all. The page keeps full precision internally and rounds only when it prints.

## What actually runs

```
value  = parseFloat(inputBox.value)          // 0 when the box is empty or unreadable
if category == "temp":
    c = from == "F" ? (value - 32) * 5 / 9
        : from == "K" ? value - 273.15
        : value
    result = to == "F" ? c * 9 / 5 + 32
            : to == "K" ? c + 273.15
            : c
else:
    result = value * factor(from) / factor(to)
base = the same formula, with the category's base unit as the target
```

Each unit carries exactly one constant: how many base units fit inside it. A foot is 0.3048 m, a pound is 0.45359237 kg, a US gallon is 3.785411784 l. Because the source constant multiplies and the target constant divides, the two cancel and the result is exact to the last bit of the double.

## The unit families

| Family | Base unit | Units offered | Constant behind one unit |
|---|---|---|---|
| Length | metre | mm, cm, m, km, in, ft, yd, mi | 1 ft = 0.3048 m |
| Weight | kilogram | mg, g, kg, t, oz, lb, st | 1 lb = 0.45359237 kg |
| Volume | litre | ml, l, m³, tsp, tbsp, fl oz, cup, pt, qt, gal (US) | 1 US gal = 3.785411784 l |
| Speed | metre per second | m/s, km/h, mph, kn | 1 km/h = 0.2777777778 m/s |
| Data | byte | bit, B, KB, MB, GB, TB, KiB, MiB, GiB | 1 KiB = 1024 B, 1 KB = 1000 B |
| Time | second | ms, s, min, h, day, week | 1 week = 604800 s |
| Temperature | celsius | °C, °F, K | none: the relation has an offset |

The data family deliberately mixes decimal prefixes (1000) with binary ones (1024), which is why 1 GB converts to 1,000.00 MB and 1 GiB converts to 1,024.00 MiB. The volume family is US measure throughout: the labels say so, and an imperial gallon of 4.54609 l is not in the list.

## The inputs

| Input | Typical value | What it drives | If you get it wrong |
|---|---|---|---|
| Value | 12 | The number that gets converted | Parsed with parseFloat, so "12 in" reads as 12 and "twelve" reads as 0 |
| Category | Length | Selects the factor table and the base unit | Changing it resets both unit boxes, so check them again |
| From | in | The source unit and its constant | Picking the same unit twice returns the value unchanged |
| To | ft | The target unit and its constant | Nothing changes until you press Swap |
| Swap button | — | Exchanges the From and To boxes | Purely a convenience; the arithmetic is identical either way |

## Worked example 1: 1 metre to feet

Inputs: Category Length, Value 1, From m, To ft.

```
factor(m)  = 1
factor(ft) = 0.3048
1 * 1 / 0.3048 = 3.2808398950131235
```

The page prints **3.28 foot**, and the base row prints **1.00 m**. The same factors make the metric and imperial versions of a family agree exactly where they should. 12 in converts to 1.00 ft because 12 × 0.0254 = 0.3048. 1 mi converts to 5,280.00 ft because 1609.344 ÷ 0.3048 = 5280. That is the same exact-factor convention the CSS specification uses, where 1in is defined as 96px and 1cm as 96/2.54px, so a CSS pixel is one 96th of an inch (MDN, CSS media queries).

## Worked example 2: temperature, and the row that collapses to zero

Inputs: Category Temperature, Value 100, From °C, To °F.

```
c = 100
100 * 9 / 5 + 32 = 180 + 32 = 212.00
```

The reverse direction is exact too: 212 °F is (212 − 32) × 5 ÷ 9 = 180 × 5 ÷ 9 = 100.00 °C. The scales meet at −40 °C, where −40 × 9 ÷ 5 + 32 = −40.00 °F, and 0 K is 0 − 273.15 = −273.15 °C.

The edge case to watch is the base row, which uses the same two-decimal rule as the result. One US teaspoon is 0.00492892159375 l, so the base row prints **0.00 litre** while the result line prints **4.93 millilitre**. The number is right and the scale hides it. The same thing happens to 1 oz, whose base row shows 0.03 kg, and to 1 GB, which converts to 0.00 terabyte because 1e9 ÷ 1e12 = 0.001.

## Rounding and precision

Every figure is formatted with exactly two decimals and a thousands separator, using the same formatting rule as the currency tools on this site. Rounding happens once, at display time; the stored double is never rounded, so no error accumulates between the base, the result and the base-unit row. Values below 0.005 collapse to 0.00, so 1e-9 prints as 0.00, while very large numbers print in full, since 1e308 becomes a 309-digit number rather than exponential notation. That is the opposite of the [JSON formatter](/tools/json-formatter/), where `JSON.stringify()` switches to exponential form at 1e21 and below 1e-6 (MDN, JSON.stringify()). Anything that is not a finite number prints as an em dash instead of a number.

## Nonsense input

- "12 in" is read as 12, because parseFloat stops at the first character it cannot use.
- "twelve" and an empty box both give 0, and every result becomes 0.00. There is no error message.
- "1,000" is read as 1, because the comma ends the number. Type 1000.
- "1e3" is read as 1000, since exponent notation is valid in parseFloat.
- "-5" is accepted and printed with its sign, which is normal for temperature and meaningless for length.

## What this tool does not cover

- No significant figures. One rounding rule covers every magnitude, so 1 GB reading as 0.00 TB is a display artifact rather than a claim about your data. Convert into the base unit when precision matters.
- No area, energy, pressure, power, fuel economy or frequency units, and no square or cubic forms beyond m³.
- No imperial volume and no metric cooking measures outside the US ones listed.
- No currency and no calendar time zones; for money use the [invoice generator](/tools/invoice-generator/), and for ratios use the [percentage calculator](/tools/percentage-calculator/). The [invoice payment terms guide](/guides/invoice-payment-terms-guide/) covers how unit prices are written onto a bill.
- No unit suffixes in the value box, so "5 kg" means 5 of whatever the From unit is.
- No irregular units. A leap second is legal in RFC 3339 as 23:59:60, and no fixed factor can convert it to a second, so the model itself cannot express it.

:::faq
Q: Why does 1 foot convert to 0.30 metres?
A: The exact value is 0.3048 m, and the page prints two decimals, so it shows 0.30. Use the From box set to ft and the To box set to in to see 12.00 in, or check the base row for a different unit.

Q: Is 1 KB 1000 bytes or 1024 bytes?
A: Both labels exist on purpose: KB is 1000 bytes and KiB is 1024 bytes. 1 GiB converts to 1,073,741,824 bytes, and 1 GB converts to 1,000.00 MB.

Q: Does the converter lose precision for very large numbers?
A: The arithmetic keeps full double precision and the display rounds to two decimals, so 1 GiB prints exactly. Values beyond the double range print as an em dash rather than as an approximation.

Q: What happens if I type a unit name into the value box?
A: parseFloat ignores it. "5 kg" becomes 5, and "kg" is dropped, so the number is converted as if you had typed 5 alone.

Q: How do I convert a contractor day rate into hours?
A: Convert the day rate into an hourly rate first, then use the hourly figure for the payable hours. The cost side of that choice is covered in the [employee versus contractor comparison](/compare/employee-vs-contractor/).
:::

:::sources
- [MDN — CSS media queries](https://developer.mozilla.org/en-US/docs/Web/CSS/@media)
- [MDN — JSON.stringify()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/JSON/stringify)
- [RFC 3339 — Date and Time on the Internet](https://www.rfc-editor.org/rfc/rfc3339.html)
:::
