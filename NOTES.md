# Mirror Note — build notes

Entry for the make.fun bounty "The Funniest One-Line Note You'd Stick on a
Bathroom Mirror" (slug
`u-silverqueen-the-funniest-one-line-note-you-d-stick-ee903a31`).

## Concept

The mirror is cast as a blunt roommate about to roast the reader's bedhead.
The sticky note is stuck over its "mouth", so the gag works twice: the note
literally silences the reflection's judgment, and the writer swaps the roast
for affection. That physical placement is the whole joke — it only lands on
a bathroom mirror, which is exactly what the bounty asks for.

## The line

> Morning, love: the mirror was about to roast your bedhead, so I stuck this
> note over its mouth. You're still my favorite view.

## Why it works

- Opens like a real sticky note ("Morning, love:") rather than a comedy
  setup, so it reads as something a partner would actually leave.
- The central image is instant and visual: a note covering the mirror's
  mouth before it can speak.
- "Roast your bedhead" names the exact insecurity a morning mirror creates.
- The closing beat flips judgment into a compliment ("my favorite view"),
  giving the note a reason to stay up instead of being peeled off.
- 126 characters: one line, well inside the limit, no wasted words.

## Implementation

`main.py` writes the single line to `/output/entry.txt` using a plain
`open()` call, then chmods the file to 0644 so the grader — running as a
different user — can always read it. The output is deterministic: repeated
runs produce byte-identical content with no trailing newline, verified
locally before submission.
