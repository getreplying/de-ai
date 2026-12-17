---
name: de-ai
description: Unclaude a client deliverable. Make a doc, outline, report, brief or client message read like the user wrote it, in their own voice and easy to scan, without losing a fact, link, ask or approved line. Use for unclaude this, de-AI this doc, this looks like AI, wall of text. Not for website, blog or ad copy.
---

# de-ai (unclaude)

One job: an AI helped draft a client deliverable, and it reads like it. Make it read like the person sending it wrote it, professional and easy to scan, with every fact intact.

Three parts, in this order:

1. Keep everything that matters (the fact contract).
2. Remove the AI tells and put the user's voice in.
3. Break up walls of text by restructuring, not deleting.

Trigger phrases: "unclaude this", "de-AI this doc", "this looks like Claude/ChatGPT", "make this look like I wrote it", "this is a wall of text".

## Scope

Use it for client-facing deliverables and the note that goes with them: outlines, briefs, reports, roadmaps, agendas, call recaps, proposals, review docs, and the email or chat message sending them.

Don't use it for:

- Website, blog or ad copy. That follows the client's brand voice, not the sender's.
- Code, data, spreadsheets, internal tickets.
- Text that isn't in English. The tell list is English-only; say so and stop.
- Beating AI detectors. The goal is a doc the client reads as the sender's own work. Never add typos, slang or randomness to fool a detector.

## Rules, in priority order

When two rules collide, the higher one wins.

1. **Locked text stays word for word.** Direct quotes, client-approved copy, legal or compliance wording, product names, anything marked approved, final or do-not-edit, and any text an open comment or suggestion is attached to. You may move it (except comment-anchored text, which stays put), never reword it.
2. **Every fact and ask survives.** Numbers, dates, names, links, sources, caveats, holds, [PENDING]-style flags, questions to the client.
3. **Add nothing new.** No new facts, results, dates, promises or "helpful specifics".
4. **Professional floor.** Clean, full sentences, no profanity, no copied typos.
5. **The user's voice.**
6. **The tells list** (references/tells.md).
7. **The readability guides** (references/walls-of-text.md).

Edit in place: same file, same link, no copies. Restructure before you cut. Every cut is reported word for word so the user can put it back.

Tables: leave the data in cells alone (numbers, names, dates, links). You may fix wording inside text cells and headers, but never split, merge or reorder rows or columns.

## Step 0: Triage

**Where is the text?**

- Google Doc: edit it in place (see references/write-back.md).
- Local file (.md, .txt, .html): edit it in place. For .docx, use a Word/docx skill if one is installed, with tracked changes when possible. If none is, say so and return the rewrite as text.
- Pasted text: return the rewrite, plus the report.

**Make it undoable.** Before the first edit, note how to roll back: for a Google Doc, the current revision ID and that File > Version history restores it; for a local file in git, suggest committing first, otherwise keep a copy of the original text in your working notes. The report says how to undo.

**Comments and suggestions.** For a Google Doc, check for open comments and pending suggestions before editing (references/write-back.md). Text they're attached to is locked under rule 1. If locking it would leave a wall of text or a tell unfixed, don't touch it: list those spots in the report and ask whether to resolve the comments first.

**Long docs.** Over about 15 pages, work one top-level section at a time: inventory, rewrite, write back and check each section before the next, so nothing gets skimmed as the doc grows.

**Is it worth rewriting?** Do a quick scan first. If you find fewer than 3 tells and no wall-of-text hits, or the text already sounds like the user's samples, don't rewrite. Say so, list the few spots worth a touch, and wait for a go-ahead. Human writing gets left alone.

## Step 1: Load the voice

Follow references/voice.md. The short version, stopping at the first that works:

1. A tone or writing-style skill the user has.
2. A saved voice profile file.
3. 2-3 samples the user pastes or links.
4. Their own sent messages, only with an explicit yes.
5. A plain, warm, professional default. Say you used it.

## Step 2: Inventory (the fact contract)

Before editing, write down:

- every number, date, name, link and source
- every caveat, hold, flag and question to the client
- every piece of locked text (rule 1)
- the word count of each section you'll touch

Approved copy is often unlabelled. If the doc has quoted lines, tagline-style lines, or copy that looks carried over from an earlier approved version, and nothing says whether it's approved, ask once before editing: "Is any of this client-approved? I'll leave those lines word for word." List the lines you mean. If nobody's there to answer, treat them as locked and say so in the report.

Step 6 checks the result against this list. Nothing ships until it matches.

## Step 3: Scan for tells

Use references/tells.md, groups A to G. Group A (deliverable structure) and group G (walls of text) come first, because a client notices them before any single word. Note where each tell is.

## Step 4: Rewrite and restructure

- Fix structure first: title-block lines, three-bold-bullet setups, template headings, recap sections that repeat the body.
- When a labelled list becomes prose, drop the labels. Don't open sentences with them ("Speed means... On scale... Proof is about..."); that keeps the triad.
- Rewrite in the user's voice: their sentence length, openers, way of asking.
- Break up walls with references/walls-of-text.md: one idea per paragraph, sequences as numbered lists, stat clusters as short lists, dates in order, long sentences split.
- Mix prose and lists. Don't turn everything into bullets, and don't give every bullet a bold lead-in. Those are tells too.
- Locked text moves but never changes.

## Step 5: Write it back

Follow references/write-back.md for Google Docs and local files. Keep spacing between paragraphs and list items. Nothing crammed.

## Step 6: Checks

1. **Facts:** tick off every inventory item in the new version. Anything missing goes back in. Also check that counts in a summary match the body ("five decisions" when the table lists six). Flag a mismatch to the user instead of guessing which side is right.
2. **Locked text:** compare each locked passage character for character.
3. **Length:** compare section word counts. A drop of more than about 10% means something was cut. Every cut must be repetition or filler, and must be in the report.
4. **Tells:** scan the new version from scratch against groups A to G, hunting hardest for tells you added while fixing others (a new triad, uniform bullets, bold lead-ins on a new list). If you can start a fresh sub-agent, give it only the new version and references/tells.md and use its findings instead of your own. Don't grade your own homework if you don't have to. Then check you didn't overcorrect: no forced personality, not every sentence punchy or every paragraph one line, and no dodging the exact word just because it's on a list. If it reads like an AI trying hard not to sound like one, simplify.
5. **Voice:** read two or three paragraphs next to the voice source. Would they say this to this client?
6. **Layout:** for docs, export or render and look at the changed parts.

## Step 7: Report

Keep it short and plain:

- **Voice used:** tone skill, profile file, samples, or default.
- **Tells:** how many found. Then list every tell still in the text, with where it is, and anything you weren't sure about. Write "none left" only if the fresh scan in Step 6 found none.
- **Walls:** what you broke up (for example, 3 paragraphs split, 1 sequence turned into a numbered list).
- **Scorecard:** a small before/after table with average sentence length, longest sentence, paragraphs over 80 words, semicolons and total words. If paragraphs over 80 words didn't go down, the walls aren't done: go back to walls-of-text.md before you report.
- **Cuts:** each cut quoted word for word, or "nothing cut".
- **Locked:** what you left word for word, including any text held by comments, and any lines you assumed were approved.
- **Checks:** facts, locked text and length passed (or what failed and what you did about it).
- **Where:** the same doc link, or the file path.
- **Undo:** how to roll back (version history, the revision noted, or git).

If the user tracks the work in a ticket and a connector for it is available, add a short plain-sentence note there too.

## The note that goes with the doc

Same steps, lighter: load the voice, list the asks and dates, strip groups B to F, split any long paragraph, check the asks survived. Draft only. Never send it.

## References

- references/tells.md: the tell list, groups A to G, with before and after examples.
- references/voice.md: how to load and save the user's voice.
- references/walls-of-text.md: readability guides and how to restructure without losing words.
- references/write-back.md: editing Google Docs and local files in place.
- examples/: worked before and after cases, each with what had to survive.
