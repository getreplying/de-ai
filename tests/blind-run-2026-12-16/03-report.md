DECISION: rewrite

# de-ai report: doc-c

**Voice used:** plain, warm, professional default. No tone skill, no saved voice profile and no samples were available, and nobody was around to answer the one voice question, so I didn't ask it. Next time, share a tone skill or 2-3 client emails/docs and I can save them as `voice-profile.md` so you don't get asked again.

**Triage:** pasted text, so the rewrite is returned as text (the output file) and nothing else was changed. The quick scan found well over 3 tells, so it was worth rewriting.

## Tells

Found 8 in the original, all in the Overview section:

1. Template heading: "Overview" (group A).
2. Talking about the doc: "This outline proposes..." (group A).
3. Inflation: "comprehensive" (group D).
4. Inflation: "designed to serve as" (group D).
5. Inflated significance: "the definitive resource" (group D).
6. Setup plus three bold bullets: "It's built to stand out in three ways:" (group A).
7. Bold lead-in on every bullet: "Fresher data:", "Primary sources:", "Unique angles:" (group A).
8. Forced triad of selling points, all bullets the same shape (group B).

Still in the text:

- "Recognition isn't a perk. It's how good people decide to stay." This is a "not X, it's Y" line (group C), but it's client-approved and marked do-not-edit, so it stays word for word.
- Not sure: "Why recognition matters" looks like a template heading ("Why it matters", group A). I left it because it reads as the proposed section title for the page itself, not a heading of this outline. Change it only if it isn't the planned page heading.

Fresh scan of the new version (done by me; no sub-agent was available, so this is self-checked): no other tells found. No em dashes, no new triads, no bold lead-ins, no new list added.

## Walls

No walls of text in the original. The three-bullet sales setup was turned into two short paragraphs (one about the page and its data, one about the sections competitors skip). Section 1 was left as is.

## Cuts

These words are gone. The facts they carried are all still there.

- "This outline proposes a comprehensive statistics page designed to serve as the definitive resource on employee recognition." Reworded to "We're proposing a statistics page on employee recognition, meant to be the go-to source on the topic." Dropped: "This outline proposes", "comprehensive", "designed to serve as", "the definitive resource" (now "the go-to source").
- "It's built to stand out in three ways:" (cut as setup filler).
- The bullet labels "**Fresher data:**", "**Primary sources:**" and "**Unique angles:**" (their content kept as sentences).
- The heading "Overview" (replaced with "What we're proposing").

## Locked

- Left word for word, including its label: Client-approved intro (do not edit): "Recognition isn't a perk. It's how good people decide to stay."
- No other quoted, tagline-style or carried-over lines, so no other lines were assumed approved.
- The whole of Section 1 is unchanged character for character, including "[PENDING client review]".

## Checks

- **Facts:** passed. Inventory: statistics page on employee recognition; every stat from 2024 or later; each stat links to the original study; sections on safety and healthcare that competitors skip; 21 stats total, 4 in Section 1; nurse retention stat flagged [PENDING client review]; the client-approved intro. All are in the new version. Nothing new was added.
- **Locked text:** passed. Section 1 diffed identical to the original.
- **Length:** Overview went from 57 to 49 words (down 14%). The whole drop is the cuts listed above (doc-talk, inflation, the setup line and bullet labels). Section 1 is unchanged.
- **Layout:** blank lines kept between paragraphs and list items. Markdown file, nothing to render.

**Where:** returned as text in the output file. The input wasn't changed.

**Undo:** nothing was overwritten. The original text is still at the input file.
