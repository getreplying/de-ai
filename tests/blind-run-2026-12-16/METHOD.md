# Blind run, 2026-12-16

## Setup

Each case was run by a separate, fresh agent that had never seen this project. Each agent got only:

- `SKILL.md` and the `references/` folder (no `examples/`, no `tests/`, so there were no answers to copy)
- one input text
- the conditions: no tone skill, no voice samples, nobody available to answer questions, no sub-agents

The agents weren't told which input was AI-drafted and which was human-written. Each wrote its output and its report. The outputs were then copied into `tests/cases/*.json` and checked with `python3 tests/check.py`.

## Results

| Case | What it tests | Decision | Facts | Locked text | Tells (regex) | Walls |
|---|---|---|---|---|---|---|
| 01 roadmap summary | full rewrite | rewrite | 13 of 13 | n/a | 12 to 0 | 2 to 0 |
| 02 recap email | human text left alone | leave, unchanged | n/a | n/a | 0 | 0 |
| 03 content outline | approved copy with a tell in it | rewrite | 6 of 6 | 1 of 1, exact | 8 to 0, 1 kept on purpose | 0 |

## What the first run caught

Case 01 was run twice. In run 1 (`01-output-run1.md`), every check passed, but reading it showed a problem the regex can't see: the three bold bullets became prose that still opened with the same labels ("Foundation means... On visibility... Authority is about..."). That's the same triad in disguise. The run's own report listed it as uncertain, as the skill asks.

The rule was added to `SKILL.md` and `references/tells.md` (drop labels when a labelled list becomes prose), and case 01 was rerun blind. Run 2 (`01-output-run2.md`) dropped the labels. Run 2 is the output in `tests/cases/`.

## What the checker caught about itself

Run 2 first failed the fact check on "zero citations", because the output had "Zero citations" at the start of a bullet. The fact was there; the check was case-sensitive. Fact matching is now case-insensitive. Locked text is still matched exactly, character for character.

## Limits

- The final tell scan in each run was done by the same agent, because sub-agents weren't available to it. Each report says so.
- The regex tell scan is a floor. It can't judge things like the disguised triad above, which is why the outputs are also read by a person.
- Three cases is a small sample. Add your own cases to `tests/cases/` and run the checks.
