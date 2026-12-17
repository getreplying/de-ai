<p align="center">
  <img src="assets/logo.svg" alt="The de-ai mascot: a smiling page taking off a robot mask" width="200">
</p>

<h1 align="center">de-ai</h1>

<p align="center">
  <b>AI drafts it. You sign it.</b><br>
  An agent skill that makes AI-drafted client docs read like you wrote them, without losing a single fact.
</p>

<p align="center">
  <img src="https://img.shields.io/badge/version-1.0.0-2F7D6D" alt="Version 1.0.0">
  <img src="https://img.shields.io/badge/license-MIT-2B2B2B" alt="MIT license">
  <img src="https://img.shields.io/badge/agent%20skill-SKILL.md-E07A5F" alt="Agent skill">
  <img src="https://img.shields.io/badge/blind%20test-3%2F3%20passed-2EA44F" alt="Blind test: 3 of 3 passed">
  <img src="https://img.shields.io/badge/language-English-5B4F45" alt="English">
</p>

<p align="center">
  <a href="#quick-start"><b>Quick start</b></a> ·
  <a href="#see-it-work"><b>See it work</b></a> ·
  <a href="#what-it-catches"><b>What it catches</b></a> ·
  <a href="#proof"><b>Proof</b></a> ·
  <a href="#how-it-works"><b>How it works</b></a> ·
  <a href="#credits"><b>Credits</b></a>
</p>

---

Most humanizer skills rewrite sentences. de-ai does one narrower job: the roadmaps, briefs, outlines, reports and recaps you send clients, plus the note that goes with them. Those docs give themselves away by their shape as much as their wording, and losing one number or one approved line costs more than any awkward phrase.

<table>
  <tr>
    <td width="25%" valign="top"><b>Keep</b><br>Lists every number, date, name, link, flag and client question before editing, then checks each one is still there.</td>
    <td width="25%" valign="top"><b>Strip</b><br>Removes the tells clients notice: "Prepared for" lines, three bold bullets, template headings, pitch words, staged lines.</td>
    <td width="25%" valign="top"><b>Sound like you</b><br>Writes in your voice from your tone skill, a saved profile or a few samples. Leaves text that already sounds like you alone.</td>
    <td width="25%" valign="top"><b>Make it scannable</b><br>Breaks up walls of text by moving and splitting, not deleting. Every cut is quoted back so you can restore it.</td>
  </tr>
</table>

## Quick start

**Claude Code**

```bash
git clone https://github.com/getreplying/de-ai.git
cp -r de-ai ~/.claude/skills/de-ai        # personal
# or: cp -r de-ai .claude/skills/de-ai    # one project
```

**Claude apps:** zip the `de-ai` folder and add it as a custom skill.

Then:

```
unclaude this https://docs.google.com/document/d/...
de-AI this doc: ./proposal.md
this is a wall of text, fix it: <paste>
```

Optional: save a voice profile once (template in [`references/voice.md`](references/voice.md)) so it never has to ask for samples.

## See it work

From the [blind test](#proof). A fresh agent with only this skill, no voice samples and nobody to ask:

<table>
  <tr><th width="50%">Before</th><th width="50%">After</th></tr>
  <tr>
    <td valign="top">
      <b>Executive Summary</b><br><br>
      Acme Rewards is well-positioned to unlock significant growth in a rapidly evolving search landscape. While the brand performs strongly on branded queries, being described accurately in 41 out of 41 AI answers, it faces a pivotal discovery gap: it holds no top-10 ranking across the 22 commercial terms we track, appears in just 6.1% of non-branded AI answers against a 19.4% competitor average, and earns zero citations from comparison pages. This isn't just a content problem. It's an authority problem. The roadmap addresses this in three ways:<br><br>
      • <b>Foundation:</b> Stabilize the March site move and fix tracking.<br>
      • <b>Visibility:</b> Rebuild the pricing pages and industry hubs.<br>
      • <b>Authority:</b> Earn citations from comparison and review sites.<br><br>
      <b>Next step:</b> Dana to approve the comparison policy by July 15.
    </td>
    <td valign="top">
      <b>Where things stand</b><br><br>
      As of July 2, 2026, Acme Rewards is in a good position to grow in search. The brand does well when people search for it by name: AI answers described it accurately in 41 out of 41 cases.<br><br>
      The gap is in discovery, when people search without the brand name:<br><br>
      • No top-10 ranking across the 22 commercial terms we track.<br>
      • Acme Rewards appears in 6.1% of non-branded AI answers, against a 19.4% competitor average.<br>
      • Zero citations from comparison pages.<br><br>
      Better content will help, but it won't close this gap on its own. The bigger problem is authority.<br><br>
      <b>What we'll work on in Q3</b><br><br>
      The roadmap covers three pieces of work. We'll stabilize the March site move and fix tracking, and rebuild the pricing pages and industry hubs.<br><br>
      To close the authority gap, we'll also work on earning citations from comparison and review sites.<br><br>
      We need Dana Lee to approve the comparison policy by July 15.
    </td>
  </tr>
</table>

13 of 13 facts kept. 12 tells and 2 walls of text down to 0. Every cut listed in the [report](tests/blind-run-2026-12-16/01-report-run2.md), along with the two lines it wasn't sure about.

## Works with

| Where the text is | What happens |
|---|---|
| Google Doc | Edited in place, same link. Open comments and pending suggestions are found first and the text they're attached to is left alone. Needs a Google Docs connector. |
| `.md` `.txt` `.html` | Edited in place. Suggests a git commit first so `git diff` shows every change. |
| `.docx` | Through a Word skill if one is installed, as tracked changes when possible. Otherwise returns the text. |
| Pasted text | Returns the rewrite and the report. |

## What it catches

| Group | Tells | Example |
|---|---|---|
| A. Deliverable structure | Title-block lines, setup plus three bold bullets, clone sections, template headings, recap tables, bold closers, "This outline proposes..." | **Foundation:** ... **Visibility:** ... **Authority:** ... |
| B. Rhythm by rule | Em dashes, forced triads, same-shape bullets, stacked qualifiers, packed stats, hiding passive voice | "thorough, actionable, and prioritized" |
| C. Staging | "Not just X, it's Y", punchy closers, run-ups, arguing with nobody | "This isn't just a content problem." |
| D. Inflation | Pitch words, "serves as", inflated significance, vague -ing tails | "well-positioned to unlock" |
| E. Chat leftovers | "I hope this helps", knowledge-limit hedges, curly quotes, stiff one-liners | "Needs your review." |
| F. Wrong reader | Explaining the client's own business, or mechanics they didn't ask about | |
| G. Walls of text | Long paragraphs and sentences, stat clusters, sequences as prose, dates in a pile | One 87-word paragraph with 5 numbers |

Full list with before and after examples: [`references/tells.md`](references/tells.md). Groups A and G are original to this skill.

## What it won't touch

- **Locked text.** Quotes, client-approved copy, legal wording and comment-anchored text can move but are never reworded, even when they contain a tell. If approved copy isn't labelled, it asks once.
- **Facts.** Nothing is cut that carries a number, date, name, link, caveat or ask. Nothing new is added.
- **Table data.** Wording in cells can change; numbers, names, dates and links can't.
- **Human writing.** A quick triage leaves text alone when it already sounds like you.
- **Things it's not for.** Website, blog and ad copy (that's the client's brand voice), code, spreadsheets, non-English text. It doesn't try to beat AI detectors and won't add typos or randomness. Messages stay drafts.

## Proof

A [blind run](tests/blind-run-2026-12-16/METHOD.md): each case went to a fresh agent with only `SKILL.md` and `references/`. No examples, no tests, no hint which input was human-written.

| Case | Tests | Result |
|---|---|---|
| Roadmap summary | Full rewrite | 13 of 13 facts kept, tells 12 to 0, walls 2 to 0 |
| Recap email | Human text left alone | Decided to leave it, text unchanged |
| Content outline | Approved copy that contains a tell | 6 of 6 facts, approved line exact, tells 8 to 0 with 1 kept on purpose |

The first run of the roadmap passed every check but still read wrong to a person: the bold labels survived as sentence openers ("Foundation means... On visibility..."). The run's own report flagged it as uncertain. That became a rule, and the rerun dropped the labels. Both runs and all reports are in [`tests/blind-run-2026-12-16/`](tests/blind-run-2026-12-16/).

Run the checks yourself:

```bash
python3 tests/check.py
```

The checker fails when a fact is dropped, approved copy changes by even one letter, or a tell is added. Its tell scan only sees what a regex can see, so it's a floor, not a replacement for reading the result.

## How it works

1. **Triage.** Where's the text, can it be undone, are there open comments, and is it worth rewriting at all?
2. **Voice.** Your tone skill, a saved profile, samples, your sent messages (only if you say yes), or a plain default it tells you about.
3. **Inventory.** Every fact, ask and locked line, plus word counts per section.
4. **Scan.** Groups A to G, structure first.
5. **Rewrite and restructure.** In your voice. Moves and splits before it cuts.
6. **Check.** Facts, locked text, length, a fresh tell scan (by a separate agent when one's available), voice, layout.
7. **Report.** Voice used, tells found and still there, walls broken up, every cut quoted, what was locked, how to undo.

## Files

```
de-ai/
├── SKILL.md                  workflow and priority rules
├── references/
│   ├── tells.md              groups A to G with examples
│   ├── voice.md              loading and saving your voice
│   ├── walls-of-text.md      restructuring without losing words
│   └── write-back.md         Google Docs and local files
├── examples/                 worked cases with what had to survive
├── tests/
│   ├── check.py              mechanical checks
│   ├── cases/                blind-run outputs
│   └── blind-run-2026-12-16/ inputs, outputs, reports, method
├── assets/                  logo and social preview
├── CHANGELOG.md
└── LICENSE
```

## Credits

Groups B to F are adapted from Wikipedia's [Signs of AI writing](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing) (WikiProject AI Cleanup) and draw on [blader/humanizer](https://github.com/blader/humanizer), [richtabor/agent-skills](https://github.com/richtabor/agent-skills) and [jpeggdev/humanize-writing](https://github.com/jpeggdev/humanize-writing). If you need a general-purpose humanizer for any text, start there.

The deliverable structure and wall-of-text groups, the fact contract, locked text, comment safety and triage are original to de-ai.

## Contributing

New cases are the most useful contribution. Add a JSON file to `tests/cases/` with `before`, `after`, the facts that must survive and any locked text, run it blind if you can, and open a pull request with the report.

## License

MIT. See [LICENSE](LICENSE).
