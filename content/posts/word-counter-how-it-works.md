---
title: How the Word Counter Counts Words, Characters and Time
slug: word-counter-how-it-works
kind: tool
category: productivity
tools: word-counter
summary: An 83-word draft reads in 23 seconds and covers 479 characters with spaces. Here is the arithmetic behind every counter in the word counter tool.
published: 2026-12-18
updated: 2026-12-18
---
The [word counter](/tools/word-counter/) counts words by splitting on whitespace, counts characters straight off the string, and divides by fixed rates to reach a reading time. One 83-word draft came out as 479 characters with spaces, 394 without, 8 sentences and a reading time of 23 seconds. Every one of those numbers comes from a rule simple enough to reproduce by hand.

## What actually runs

```
trimmed  = text.trim()
wordList = trimmed ? trimmed.split(/\s+/) : []
words    = wordList.length
chars    = text.length
noSpace  = text.replace(/\s/g, '').length
sentences = trimmed ? (trimmed.match(/[^.!?…\n]+[.!?…]+/g) || [trimmed]).length : 0
paras    = trimmed.split(/\n\s*\n/).filter(p => p.trim()).length
readMin  = words / 225
speakMin = words / 130
```

Three of those lines decide most of the surprises. Words come from whitespace, not from a word-boundary rule. Characters are read from the raw string, so line breaks count. And the reading time is a division by a fixed 225 words per minute, with no adjustment for difficulty, audience or language.

A long document is often a sign that a decision has not been made yet. The [meeting fatigue guide](/guides/meeting-fatigue-guide/) explains what a heavy agenda costs the people in the room.

## What each figure means

| Figure | Rule | Sample on the draft below |
|---|---|---|
| Words | Split on any run of whitespace | 83 |
| Characters with spaces | Length of the raw string, newlines included | 479 |
| Characters without spaces | Every non-whitespace character | 394 |
| Sentences | Runs of text closed by `.` `!` `?` or `…` | 8 |
| Paragraphs | Blocks separated by a blank line | 4 |
| Unique words | Lowercased, punctuation-stripped duplicates removed | 68 |
| Average word length | Mean characters per cleaned word | 4.6 |
| Longest word | Longest cleaned token | participant's |
| Reading time | Words ÷ 225, then rounded to a second | 23 sec |
| Speaking time | Words ÷ 130, then rounded to a second | 39 sec |

Cleaning is what makes the unique count and the average length slightly different from the raw split. Each token is lowercased and stripped of everything except letters, digits, apostrophes and hyphens, so "Planner," and "planner" collapse into one entry, while "30-minute" survives as a single word.

## Worked example 1: an 83-word draft

The sample text is four blocks: a heading, and three paragraphs.

```text
Timezone Meeting Planner Guide

A good meeting starts with a slot that works for every attendee. Start by listing each participant's working hours in their own time zone.

The planner then tests all 24 hours of the base day against every window. Don't split the difference: a 30-minute slot in New York is 90 minutes in Shanghai. Did the overlap survive? No, it was zero.

Offsets alone are not enough. The well-known daylight saving trap adds another hour of drift twice a year.
```

Counting the whitespace-separated tokens gives 83 words. The raw string is 479 characters, and removing the 85 whitespace characters leaves 394. The sentence regex finds 8 sentences, and splitting on blank lines gives 4 paragraphs. The cleaned tokens contain 68 distinct entries, averaging 4.6 characters each, and the longest is `participant's` at 12 characters.

The reading time follows from 83 ÷ 225 = 0.3689 minutes. That is 22.1 seconds, and the tool rounds up to 23 seconds. Speaking time is 83 ÷ 130 = 0.6385 minutes, or 38.3 seconds, which rounds up to 39 seconds. The gap between the two is the point: the same draft costs about 16 seconds more to say than to read.

The keyword table applies a fixed 80-word stop list, drops tokens of two characters or fewer, and shows the top 12 by count, with ties broken alphabetically.

| Word | Count | Density |
|---|---|---|
| every | 2 | 2.4% |
| hours | 2 | 2.4% |
| meeting | 2 | 2.4% |
| planner | 2 | 2.4% |
| slot | 2 | 2.4% |
| attendee | 1 | 1.2% |

Density is count ÷ 83, so 2 ÷ 83 = 2.41%, which prints as 2.4%. Sixteen stop words such as "the", "with" and "their" never reach the table, and so do "24" and "90", because a token must be at least three characters long to qualify.

## Worked example 2: the edges

The sentence counter only counts a run of text if that run ends with a terminator, and the fallback is the whole trimmed string. That produces four results worth knowing.

- "Hello world" has no terminator, so the fallback applies and the count is 1.
- "Hello world. Goodbye" has one terminator, so the trailing fragment is dropped and the count is 1.
- "Is it ready? Yes! It is... fine" gives 3, because the ellipsis is one terminator and " fine" is dropped.
- "Wait. Dr. Smith arrived at 9 a.m. sharp." gives 5, because every full stop in "Dr." and "a.m." closes a run. Abbreviations inflate the count.

The reading-time threshold behaves the same way. At 224 words the division gives 59.7 seconds, which rounds up to 60 sec, while 225 words crosses 1 minute and prints 1 min. At 300 words the tool shows 1.3 min for reading and 2.3 min for speaking, because the minute value is rounded to one decimal. An empty box shows 0 words, 0 characters, 0 sentences, 0 paragraphs, an average of 0.0 chars and 0 sec, and the longest word falls back to an em dash.

## Rounding and precision

Counts of words, characters, sentences and paragraphs are whole numbers, so nothing is rounded there. Three figures are rounded deliberately. The average word length uses one decimal place, so 4.55 characters prints as 4.6. Keyword density uses one decimal place too, which turns 1/83 = 1.2048% into 1.2%. Reading and speaking time round to a whole second below one minute and to a tenth of a minute above it, so no estimate ever reads as 0 min.

Character counts are not rounded at all, because the tool reads the string length directly. That length is measured in UTF-16 code units, the same convention the web platform uses, so a single emoji such as one raised hand counts as 2 characters even though a reader sees one glyph. Curly quotes and accented letters count as one character each. Escaping is outside the count: `JSON.stringify()` turns the same control characters into six-character escapes, so the encoded payload is longer than the figure on screen.

## What this tool does not cover

- No language detection and no syllable count. The reading time divides by 225 words per minute in English, and technical or translated text needs its own rate.
- No handling of Markdown, HTML or JSON syntax. A heading marker, a tag and a brace all count as characters, so a pasted code block inflates every figure. A JSON payload still needs the [JSON formatter](/tools/json-formatter/), since RFC 8259 requires control characters and backslashes to be escaped inside JSON strings.
- No stemming or plural merging, so "plan", "plans" and "planning" are three separate keywords.
- No plagiarism check, no readability score and no per-paragraph breakdown.
- The length checkers at the bottom measure the whole pasted text, not a selected part of it. The meta description and alt text rows both show the character count without spaces, so a long draft makes all three rows red.
- The character budget is a display limit, not a rule of the search engines. The email world uses a similar idea, where RFC 5322 recommends lines of no more than 78 characters and caps a line at 998.

:::faq

Q: Why does my count differ from Microsoft Word?
A: The tool counts words by whitespace, so "don't" is one token and a hyphenated pair like "30-minute" is also one. Word counts word boundaries, which splits contractions differently and treats a hyphenated pair as two.

Q: Does the character count include spaces and line breaks?
A: Yes for the characters-with-spaces tile, since it reads the raw string. The characters-without-spaces tile removes every whitespace character, including tabs and line breaks.

Q: How many words per minute does it assume?
A: 225 for reading and 130 for speaking. The sample draft of 83 words reads in 23 seconds and speaks in 39 seconds, a gap of 16 seconds.

Q: Why is the meta description row showing 394 when the limit is 155?
A: The checker measures the whole text you pasted, without spaces, against the 155 character budget for a meta description. Paste only the description to test it.

Q: Can I check a JSON payload before sending it?
A: The word counter gives you a quick size check, but it counts braces and quotes as characters. For structure and escaping rules, use the [JSON formatter](/tools/json-formatter/), since RFC 8259 requires control characters and backslashes to be escaped in JSON strings.
:::

:::sources
- [RFC 8259 — The JavaScript Object Notation (JSON) Data Interchange Format](https://www.rfc-editor.org/rfc/rfc8259.html)
- [RFC 5322 — Internet Message Format (email headers)](https://www.rfc-editor.org/rfc/rfc5322.html)
- [MDN — JSON.stringify()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/JSON/stringify)
:::
