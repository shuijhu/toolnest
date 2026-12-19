---
title: How the JSON Formatter Parses and Validates Your Data
slug: json-formatter-how-it-works
kind: tool
category: devops
tools: json-formatter
summary: What the browser parser does when it rejects your JSON: the exact error text, the line and column, and the statistics counted while re-serialising.
published: 2026-12-16
updated: 2026-12-16
---
The [JSON formatter](/tools/json-formatter/) is not a re-implementation of JSON. It is your
browser's own parser and serialiser with a small tree-walker bolted on, which is precisely why
its verdict matches what your server will do with the same bytes. Everything happens inside the
page: the payload is never uploaded, and a response containing customer data or a token can be
pasted into it safely.

## What actually runs

Four short operations produce everything you see:

```
rawInput()                          // strips a leading BOM (U+FEFF) from the textarea
data = JSON.parse(rawInput())       // validity + values, or throws
st   = stats(data)                  // walk: keys, objects, arrays, max depth
JSON.stringify(data, null, 2)       // Format  -> two-space indent
JSON.stringify(data)                // Minify  -> no whitespace at all
```

Two details are worth knowing. `rawInput()` removes a byte order mark, which Windows editors
add when they save UTF-8 files; without that step a perfectly valid document fails to parse.
And there are exactly two output modes — the indent width is fixed at two spaces and cannot be
changed, and "Minify" strips every space that is not inside a string.

The parser is strict on purpose. RFC 8259 defines JSON as a grammar with no room for comments,
single quotes or trailing commas, so the two error families you will hit most often are a trailing
comma before a closing brace or bracket, and a property name in single quotes.

## The four statistics

| Tile | What it counts | Sample value | What trips people up |
|---|---|---|---|
| Valid JSON | Parse result | Yes | It says nothing about whether the fields are the ones your API expects |
| Keys | Total object properties | 7 | Counted after parsing, so duplicate names are already collapsed |
| Max depth | Deepest level reached | 4 | The root counts as level 1 and leaf values count too, so `{"a":1}` reports 2, not 1 |
| Size | Characters of your input | 176 | It is the input length, not the length of the result |

## Worked example: the built-in sample

Press "Load sample" and the page parses this document:

```
{
  "name": "ToolNest",
  "free": true,
  "tools": [
    { "slug": "invoice-generator", "category": "invoicing" },
    { "slug": "vat-calculator", "category": "finance" }
  ]
}
```

The status line reads "Valid JSON — 3 object(s), 1 array(s), 7 key(s)." and the tiles show
Valid JSON: Yes, Keys: 7, Max depth: 4, Size: 176. The depth of 4 comes from the path
root (1) → `tools` array (2) → tool object (3) → the string value (4).

"Format" returns the same document with two-space indentation, which is 208 characters.
"Minify" returns one line of 140 characters. Minifying the sample removes 36 characters, or
20.5% of what you pasted — feed both numbers to the
[percentage calculator](/tools/percentage-calculator/) if that ratio is part of a report, and use
the [unit converter](/tools/unit-converter/) if you need the character count in bytes.

## What a parse error looks like

The message text comes from the JavaScript engine, and the page adds a line and column of its
own when the engine only reports a character offset:

| Input | Message shown |
|---|---|
| `{"a":1,}` | Expected double-quoted property name in JSON at position 7 (line 1 column 8) |
| `{"a":1 "b":2}` | Expected ',' or '}' after property value in JSON at position 7 (line 1 column 8) |
| `{'a':1}` | Expected property name or '}' in JSON at position 1 (line 1 column 2) |
| `{"a":01}` | Unexpected number in JSON at position 6 (line 1 column 7) |
| `{"a":1}` followed by `{"b":2}` | Unexpected non-whitespace character after JSON at position 8 (line 2 column 1) |
| `nope` | Unexpected token 'o', "nope" is not valid JSON |

Modern engines already append "(line 1 column 8)" to the message, so the page's own helper
steps aside. Where it does not, the helper converts the offset with two lines of arithmetic:

```
upto = rawInput().slice(0, offset)
line = upto.split("\n").length          // number of newlines before the offset, plus 1
col  = offset - upto.lastIndexOf("\n")   // character position on that line, counting from 1
```

Both numbers refer to the text as you see it in the box, because the offset is measured on the
same string the browser parsed. Note the last row: some errors carry no position at all, and for
those the message alone is your clue.

## Worked example: the edge cases

| Input | Result | Why it matters |
|---|---|---|
| `{"a":1,"a":2}` | Parses. 1 key, value 2 | RFC 8259 says names within an object should be unique, and that when they are not, the behaviour of software that receives the object is unpredictable — many implementations report the last pair only. Formatting silently deletes your first pair |
| `{"a":1.50}` | `{"a":1.5}` | The number is reprinted in its shortest form |
| `{"a":9007199254740993}` | `{"a":9007199254740992}` | Beyond 2^53-1 a double cannot hold the exact integer, so it is rounded on the way in |
| `{"a":1e400}` | `{"a":null}` | Not an error: a number too large for a double becomes null |
| `{"b":1,"2":2,"a":3,"1":4}` | `{"1":4,"2":2,"b":1,"a":3}` | Integer-like names are reordered to the front in ascending order, because the parser builds a JavaScript object |
| 200 levels of nesting | Parses, Max depth 200 | Depth is reported, not limited |
| 1,057,781 characters (20,000 objects) | Parses, formats and minifies in well under a second in a local test | The whole document lives in memory at once; the pretty output for that file was 2,057,782 characters |

## Rounding and precision

The page never rounds a number itself. It hands the parsed values to `JSON.stringify`, which
prints every number as the shortest decimal string that reads back as the same double. That rule
produces the small surprises: `1.50` becomes `1.5`, `-0` becomes `0`, `1e20` is written out in
full as 100000000000000000000, and `1e21` switches to exponential form as `1e+21`. Below
`1e-6` the same switch happens, so `1e-6` prints as 0.000001 and `1e-7` as 1e-7.

Money sent as a JSON number is the case to watch. `2450.75` survives the round trip, but a value
such as `0.1 + 0.2` is not representable in binary and the formatter will print the 17-digit
value the machine actually holds rather than the `0.3` you typed. Send currency as integer minor
units or as a string. The integer ceiling is 9007199254740991; past that the digits are rounded
before you ever see them.

Indentation is applied by the serialiser, not by the parser, which never stores whitespace in the
first place. So a formatted document and a minified document describe exactly the same values,
and reformatting a file that already came from this page is a no-op.

## What this tool does not cover

- **No schema validation.** It tells you the text is JSON, not that the fields match your
  contract. A missing required key is still "Valid JSON".
- **No JSON5 or JSONC.** Comments are not stripped, they are errors: `{"a":1 // x` reports
  "Expected ',' or '}' after property value in JSON at position 7 (line 1 column 8)".
- **No streaming.** The document is parsed into memory in one piece, so a very large file will be
  slow and can exhaust the tab.
- **No diffing, no `$ref` resolution, no base64 or URL decoding**, and no check of the `Content-Type`
  your server will send.
- **It cannot see the transport.** Bytes, encoding, chunking and the exact payload your API
  receives are outside its reach; for the envelope side of an API, see the
  [pagination guide](/guides/api-pagination-guide/).
- **It does not preserve key order for integer-like names**, and it cannot warn you that a
  duplicate key was dropped.

:::faq
Q: Is my JSON sent to a server?
A: No. Parsing, formatting and validation all happen in the browser, and nothing is uploaded,
stored or logged. That is what makes it reasonable to paste a webhook payload that contains
customer details.
Q: The page says the JSON is valid, but my API still returns 400. Why?
A: Valid JSON is only one of three checks. The other two are the schema (does the payload carry
the fields, types and enums the endpoint expects?) and the framing (is it sent as
`application/json`, and is it the body rather than a query string?). A third possibility is
numeric: a large integer that the browser reads exactly but your server's float parser rounds.
Q: What is the most common JSON error?
A: A trailing comma before a closing brace or bracket, usually left behind after adding or
removing a field. Single quotes around names and unescaped newlines inside strings come next.
Q: Why did my 1.50 become 1.5, and my 0.1 stay 0.1?
A: Numbers are reprinted in their shortest exact form, so trailing zeros disappear. `0.1` stays
`0.1` because that is the shortest string that reads back as the same double.
Q: Can it handle a 50 MB export?
A: It will try, but everything is held in memory and the page will get slow or the tab may be
killed. For exports that size, work with a streaming parser on the command line instead; here,
minifying is the cheaper operation because it does not build the indented string.
:::

:::sources
- [RFC 8259 — The JavaScript Object Notation (JSON) Data Interchange Format](https://www.rfc-editor.org/rfc/rfc8259.html)
- [MDN — JSON.stringify()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/JSON/stringify)
:::
