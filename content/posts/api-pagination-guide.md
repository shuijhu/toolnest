---
title: "Offset vs Cursor Pagination: Which One for Live Data"
slug: api-pagination-guide
kind: guide
category: devops
tools: json-formatter
summary: Offset pagination duplicates and skips rows the moment your data changes mid-scroll. Here is the arithmetic of the failure, and the cursor fix.
published: 2026-12-12
updated: 2026-12-18
---
Offset pagination breaks the moment your data changes while a client is walking through it: rows
appear twice and rows disappear. Cursor pagination removes that failure mode but takes away the
page-number button. Use offset for stable, append-only lists; use cursors for anything a user
scrolls through while your database is still taking writes.

## What offset pagination actually does

A request like `GET /invoices?limit=10&offset=20` becomes a query the server runs from scratch:

```sql
SELECT * FROM invoices ORDER BY created_at DESC, id DESC LIMIT 10 OFFSET 20;
```

The server keeps no memory of the previous request. It re-reads the table, and the rows it finds
at positions 21 to 30 now may not be the rows the client saw at positions 21 to 30 a minute ago.
Nothing in the protocol tells the client that the window moved, so the client cannot tell the
difference between "I already showed you this" and "this is new". That is the entire bug.

## The worked example: three inserts, three duplicates, three missing invoices

Setup: an invoice list ordered newest first, ids 20 down to 1, twenty rows in total. The client
pages with `limit=10`.

| Step | What happens | Rows the client receives |
|---|---|---|
| 1 | Request `limit=10&offset=0` | ids 20 to 11 |
| 2 | Three invoices are created: ids 21, 22, 23 | the list is now 23 rows long |
| 3 | Request `limit=10&offset=10` | ids 13 to 4 |
| 4 | Request `limit=10&offset=20` | ids 3, 2, 1 |

Read the result carefully. The client pulled 23 row slots and ended up with 20 distinct
invoices: ids 11, 12 and 13 were shown twice, and the three invoices that arrived mid-walk
(21, 22, 23) were never shown at all. Thirteen percent of the rows the client received were
repeats; the [percentage calculator](/tools/percentage-calculator/) will show you what that rate
costs once a client walks a few thousand rows.

Deletes break the opposite way. Suppose page one returned ids 20 to 11, and two of those
invoices are then voided and deleted. The next request, `limit=10&offset=10`, now runs against
an 18-row list and returns ids 8 down to 1, eight rows instead of ten. Ids 10 and 9 are never
returned to anyone. Two rows silently vanished from the user's view, and nothing was deleted
from them.

## What a cursor changes

The cursor carries the sort key of the last row the client received, and the next query resumes
strictly after it:

```sql
SELECT * FROM invoices
WHERE (created_at, id) < ('2026-01-04 12:00:00', 183)
ORDER BY created_at DESC, id DESC
LIMIT 50;
```

Rows inserted above the cursor never enter the window. Rows deleted above the cursor are simply
absent. There is no shift to absorb, so no duplicates and no skips. The `id` in the comparison
is the tiebreaker: without a unique second column, two rows sharing a `created_at` value have an
undefined order between them and one of them can still be skipped.

| | Offset | Cursor |
|---|---|---|
| Jump to page 7 | One request, any page | Needs a lookup of the key at that position |
| New rows during the walk | Shift the window; duplicates and skips | Never enter the window |
| Deleted rows | Rows still unseen can be skipped | No visible effect |
| Database cost | Scans and discards the skipped prefix | Index seek; cost independent of depth |
| Bookmark | A page number the client can type | A token the client stores, but not a page number |
| Client code | Trivial | Must echo the cursor back unchanged |
| Sort or filter change mid-walk | Same URL, different rows | Cursor is bound to the sort; changing it invalidates the cursor |

Make the cursor opaque. Encode the sort key and the tiebreaker, sign it so it cannot be
tampered with, and let the client treat it as a token it never reads. A client that can craft
its own cursor can request any window of your table and skip your access checks.

## Snapshot consistency is a separate problem

A cursor fixes the window, not the data. If a row is edited between two requests, the second page
can carry a newer version than the first. If you need one consistent snapshot, hand out a
snapshot identifier with the first page (a database snapshot, a materialised view version, or an
application-level version column) and require it on later requests. RFC 9110 gives you the
status code for the mismatch: 409 Conflict means "the request could not be completed due to a
conflict with the current state of the target resource", and the same RFC notes that the server
should send content explaining the conflict. For a read-only list, 412 Precondition Failed fits
too: it lets the client place a precondition on the current state of the resource.

Three cheaper signals also work: a version token echoed in every response, a `has_more` flag that
flips to false earlier than expected, or a page that comes back empty while `has_more` was true.
The [on-call rotation guide](/guides/on-call-rotation-guide/) covers who gets paged when one of
these shows up in production.

## Choosing a page size

| Page size | Requests to walk 10,000 rows | Payload at roughly 200 bytes a row | Rows lost if the client dies mid-walk |
|---|---|---|---|
| 25 | 400 | about 5 KB | 25 |
| 50 | 200 | about 10 KB | 50 |
| 100 | 100 | about 20 KB | 100 |
| 200 | 50 | about 40 KB | 200 |

Pick the largest page whose response still fits inside your latency budget, and cap it on the
server. A page limit of 100 with a documented maximum is better than a limit of 1000 that
somebody requests once. Requests beyond the cap get a 400 Bad Request, which RFC 9110 defines as
a request the server cannot process "due to something that is perceived to be a client error".

Rate limits sit alongside this. RFC 6585 adds 429 Too Many Requests for the case where "the
user has sent too many requests in a given amount of time", with the response expected to explain
the condition and allowed to carry a `Retry-After` header. Deep pagination is a classic way to
earn that status code, so cap the page size before you rate-limit the client.

## Designing the response envelope

```json
{
  "items": [
    { "id": 183, "number": "INV-0183", "created_at": "2026-01-04T12:00:00Z" }
  ],
  "next_cursor": "eyJjcmVhdGVkX2F0IjoiMjAyNi0wMS0wNFQxMjowMDowMFoiLCJpZCI6MTgzfQ",
  "has_more": true,
  "page_size": 50,
  "list_version": "2026-01-04T12:00:00Z"
}
```

Rules that keep clients simple:

- Always return `next_cursor`, set to null on the last page, so the client has one code path
  instead of two.
- Never let the client build a cursor. It receives a token and returns it unchanged.
- Keep the shape of `items` stable, so adding a field does not break anybody's client.
- Do not run a live `COUNT(*)` on every page. Return the total once, or return `has_more`.
- If a snapshot matters, put the snapshot identifier in the response and in the cursor, and
  refuse a stale combination.

The [JSON formatter](/tools/json-formatter/) checks that an envelope like this parses before you
ship it, and tells you how many keys every response is carrying.

### Common mistakes

- **Ordering by a mutable column.** `updated_at` moves rows between pages, so the same invoice
  shows up twice or not at all.
- **Forgetting the tiebreaker.** Sort by a unique pair, never by a timestamp alone.
- **Unbounded offsets.** A client asking for offset 1,000,000 makes the database walk a million
  rows to throw them away.
- **Cursors that outlive the data.** After a rebuild or a sort change, an old cursor can point at
  a key that no longer exists, and the list silently ends early.
- **Retrying a 429 as fast as possible.** Honour `Retry-After` and back off instead.

:::faq
Q: Should I move to cursors if my data almost never changes?
A: If the list is append-only and nobody deletes rows, offset pagination is fine and simpler.
The moment deletions or re-sorting are possible, the shift problem is live, so switch to cursors
for that endpoint.
Q: Can I keep page numbers with cursor pagination?
A: You can, at a cost: to jump to page 7 you look up the sort key of the 7th page with one
query that uses an offset internally, then hand the client a cursor from that point. Only the
jump request pays the scan.
Q: How do cursors handle deletes?
A: A deleted row simply is not returned. Keep the cursor of the last row the client actually
received, not of a row you think it received, so the next page resumes from a key that still
exists.
Q: Do I need a total count in the response?
A: Not on every page. A live count over a table that is taking writes is both slow and wrong by
the time it reaches the client. Return `has_more` instead, and offer a separate count endpoint
if a UI needs the number.
:::

:::sources
- [RFC 9110 — HTTP Semantics](https://www.rfc-editor.org/rfc/rfc9110.html)
- [RFC 6585 — Additional HTTP Status Codes](https://www.rfc-editor.org/rfc/rfc6585.html)
- [RFC 8259 — The JavaScript Object Notation (JSON) Data Interchange Format](https://www.rfc-editor.org/rfc/rfc8259.html)
:::
