"""Mechanical checks for de-ai test cases.

Run: python3 tests/check.py
Each case in tests/cases/*.json has: before, after (or null for triage cases),
must (strings that must survive), locked (strings that must survive word for word).

Checks:
  facts   every "must" string is in the output (case-insensitive)
  locked  every locked string is in the output exactly (case-sensitive)
  tells   pattern scan for tells (outside locked text), before vs after
  walls   paragraphs over 80 words, sentences over 35 words
  triage  for triage cases, the input should score low enough to be left alone

The tell scan only catches patterns a regex can see. It is a floor, not a
substitute for reading the result.
"""
import glob
import json
import re
import sys

PITCH = r"\b(leverag\w*|robust|seamless\w*|unlock\w*|empower\w*|elevat\w*|holistic|comprehensive|actionable insights?|strategic alignment|game-?changer|transformative|landscape|delve\w*|crucial|pivotal|well-positioned)\b"
PATTERNS = {
    "em dash": r"\u2014",
    "pitch word": PITCH,
    "not X, it's Y": r"\b(isn't|is not|not) (just|about|only)\b[^.]*\.\s*it's\b|\bisn't (a|an) [^.]*\.\s*It's\b",
    "serves/stands as": r"\b(serves?|stands?|functions?) as\b",
    "title-block line": r"^\s*Prepared for\b|\|\s*Updated\b",
    "bold lead-in bullet": r"^\s*[-*] \*\*[^*]+:\*\*",
    "bold closer": r"^\*\*Next steps?:?\*\*",
    "template heading": r"^#+\s*(Overview|Key takeaways|Why it matters|Next steps|Summary)\s*$",
    "talks about the doc": r"\bThis (outline|document|doc|report) (proposes|outlines|covers)\b|\bBelow you'll find\b",
    "chat leftover": r"\b(I hope this helps|Let me know if you'd like|Great question|Certainly!|Absolutely!)\b",
    "sequence as prose": r"\bFirst,.*\bSecond,",
    "three-way setup": r"\bin three ways\b",
}


def strip_locked(text, locked):
    for s in locked:
        text = text.replace(s, " ")
    return text


def tells(text, locked):
    text = strip_locked(text, locked)
    found = []
    for name, pat in PATTERNS.items():
        for m in re.finditer(pat, text, flags=re.I | re.M | re.S if name == "sequence as prose" else re.I | re.M):
            found.append((name, m.group(0)[:40].replace("\n", " ")))
    return found


def words(s):
    return re.findall(r"[A-Za-z0-9][A-Za-z0-9.%'/-]*", s)


def walls(text):
    hits = []
    for para in re.split(r"\n\s*\n", text):
        if para.lstrip().startswith(("#", "-", "*", "|")) or re.match(r"^\s*\d+\.", para):
            continue
        n = len(words(para))
        if n > 80:
            hits.append(f"paragraph of {n} words")
        for sent in re.split(r"(?<=[.!?])\s+", para):
            k = len(words(sent))
            if k > 35:
                hits.append(f"sentence of {k} words")
    return hits


def main():
    failed = 0
    for path in sorted(glob.glob("tests/cases/*.json")):
        c = json.load(open(path))
        print(f"\n== {c['id']} ({c['mode']})")
        tb = tells(c["before"], c["locked"])
        wb = walls(c["before"])
        print(f"  before: {len(tb)} tells, {len(wb)} walls")
        if c["mode"] == "triage":
            ok = len(tb) < 3 and not wb
            print(f"  triage: {'PASS (scores low enough to leave alone)' if ok else 'FAIL (would rewrite)'}")
            if "blind_decision" in c:
                ran_ok = c["blind_decision"] == "leave" and c.get("blind_output_unchanged", False)
                print(f"  run:    {'PASS' if ran_ok else 'FAIL'} (decision: {c['blind_decision']}, text unchanged: {c.get('blind_output_unchanged')})")
                ok = ok and ran_ok
            failed += not ok
            continue
        out = c["after"]
        norm = lambda s: re.sub(r"\s+", " ", s).lower()
        missing = [s for s in c["must"] if norm(s) not in norm(out)]  # facts: case-insensitive
        # locked text below stays an exact, case-sensitive match
        lost = [s for s in c["locked"] if s not in out]
        ta = tells(out, c["locked"])
        wa = walls(out)
        locked_tells = [t for t in tells(" ".join(c["locked"]), []) if c["locked"]]
        wb_count, wa_count = len(words(c["before"])), len(words(out))
        print(f"  after:  {len(ta)} tells, {len(wa)} walls")
        print(f"  facts:  {'PASS' if not missing else 'FAIL missing ' + str(missing)} ({len(c['must'])} checked)")
        print(f"  locked: {'PASS' if not lost else 'FAIL ' + str(lost)} ({len(c['locked'])} checked)")
        print(f"  words:  {wb_count} -> {wa_count}")
        for t in ta:
            print(f"  left:   {t[0]}: {t[1]!r}")
        for t in locked_tells:
            print(f"  kept on purpose (locked): {t[0]}: {t[1]!r}")
        failed += bool(missing or lost or ta or wa)
    print("\nRESULT:", "all passed" if not failed else f"{failed} case(s) failed")
    sys.exit(1 if failed else 0)


if __name__ == "__main__":
    main()
