# Changelog

## 1.1.1 (2026-12-17)

- Group E: naming the AI tool in the deliverable ("a Claude-assisted research workflow"). Remove it unless the client knows and it's part of the work.
- Group F: agency shorthand the client never uses ("information-gain asset", "land-and-expand"), including in tables and captions.
- Report: a before/after scorecard. If paragraphs over 80 words didn't go down, the walls aren't done.

## 1.1.0 (2026-12-16)

More tells, from a real roadmap rewrite and a review of the Zocks product writing style guide.

- Group C: softer reframes ("While X may seem...", "At first glance..."), reframes split across two sentences, rhetorical questions that knock one idea down to set up another, reframe headings, empty openers, filler transitions and engagement bait. Fix rule: delete the rejected half. Contrast stays when it corrects a real fact.
- Group D: more bloated verbs ("marks a", "boasts", "plays a role in", "aims to") and metaphors where a plain word works.
- Group G and walls-of-text.md: table cells packed with semicolon chains get one item per line, in the same cell.
- Checks: counts in a summary must match the body ("five decisions" when the table lists six). Mismatches are flagged, not guessed.
- Checks: an overcorrection pass after the tell scan, so the rewrite doesn't read like an AI trying hard not to sound like one.

## 1.0.0 (2026-12-16)

First public release.

- Fact contract: inventory before editing, checked after, with per-section word counts.
- Locked text: quotes, approved copy, legal wording and comment-anchored text stay word for word. Asks once when approved copy isn't labelled.
- Google Docs comments and pending suggestions are found first and left attached.
- Tell list in seven groups (A to G). A (deliverable structure) and G (walls of text) are original; B to F adapted from Wikipedia's "Signs of AI writing" and open-source humanizer skills.
- Walls of text restructured without deleting; every cut quoted in the report.
- Voice ladder: tone skill, saved profile, samples, opt-in sent messages, plain default.
- Triage that leaves human writing alone.
- Final tell scan by a fresh sub-agent when available; remaining tells always listed.
- Works on Google Docs (in place), local .md/.txt/.html, .docx via a Word skill, and pasted text.
- Undo line in every report. Long docs handled section by section. Table data never touched.
- When a labelled list becomes prose, the labels are dropped too (found by the blind run: labels reused as sentence openers keep the triad).
- Blind test: three cases run by fresh agents with only SKILL.md and references/, all passing. Inputs, outputs, reports and method in tests/blind-run-2026-12-16/.
- tests/check.py: facts (case-insensitive), locked text (exact), regex tell scan, walls, and triage including the run's decision.
- Three worked examples, a README banner and badges.
