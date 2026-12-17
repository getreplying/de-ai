# Changelog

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
