# Loading the user's voice

Removing tells makes text neutral. Only a real voice makes it sound like a specific person. Go down this list and stop at the first that works. Ask at most one question.

## 1. A tone or writing-style skill

If the user named one, or an installed skill says it holds their voice (names like `<name>-tone`, `my-writing-style`, `voice`), load it and follow it. Done.

## 2. A saved voice profile

If the user has a voice profile file (they'll tell you where, or it's next to this skill as `voice-profile.md`), read it. Done.

## 3. Samples they give

Ask once: "Do you have a tone skill, or 2-3 things you've written to clients (an email, a doc) I can match?" Use what they paste or link.

## 4. Their own sent messages (opt-in only)

Only if the user says yes to this specific step, and only if an email or chat connector is available: read 2-3 messages they sent to clients. Read only their own words, never replies from others. Don't quote those messages anywhere. Use them only to build the profile.

## 5. Plain default

If nothing is available, write in a plain, warm, professional voice. Say so in the report and offer to save a profile next time.

## Build the profile

Note, from the source:

- typical sentence length, and how much it varies
- how they open and close (greeting, sign-off, favorite run-ins)
- words and phrases they use, and ones they never use
- punctuation habits (dashes, exclamation points, parentheses)
- how direct they are when asking for something
- how formal they get with clients compared with teammates

## Save it once

After building a profile from samples (steps 3 or 4), offer to save it as `voice-profile.md` so the next run skips the question. Store only the profile notes, never the original messages. Template:

```
# Voice profile: <name>

Sentences: <short / mixed / long>, <notes>
Openers: <examples>
Closers: <examples>
Uses: <words and phrases>
Never uses: <words and phrases>
Punctuation: <dashes? exclamation points? parentheses?>
Asks: <how direct, example>
With clients: <how much more formal than with teammates>
```

## Voice vs the tells list

The voice wins over a tell only where the samples clearly show the habit. If they really do use dashes or "Here's what I'm thinking" with clients, keep it at their rate. The priority rules in SKILL.md (locked text, facts, nothing new, professional floor) always win over voice.
