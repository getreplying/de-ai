# Writing the result back

Same file, same link. Never make a copy to avoid an in-place edit.

## Google Docs (needs a Google Docs connector)

If the session has a Google Workspace skill, follow it too. The essentials:

1. **Read twice.** A plain-text read (Drive) to understand the content, and the structured read (Docs) for positions and the current revision ID. Note that revision ID for the undo line in the report.
2. **Find comments and suggestions before editing.** Read the doc with comments included (Docs read with comments, or the Drive text read with comments) and look for pending suggestions (suggested insertions and deletions in the structured read). Map each one to the text it's attached to. That text is locked: don't rewrite, split or move it, because rewriting it can detach or delete the comment. If you can't read comments with the tools you have, say so and ask whether the doc has open comments before rewriting anything.
3. **Phrase swaps:** `replaceAllText` with exact matches that occur once. Start the match in non-bold text so bold doesn't spread into the new words.
4. **Rewrites, splits, deletions, new lists:** one `batchUpdate` with `writeControl.requiredRevisionId` from a fresh read. Order requests from the highest index to the lowest so earlier edits don't shift later positions.
5. **New lists:** `createParagraphBullets` with a numbered preset for sequences and a bulleted preset for everything else.
6. **Spacing:** `updateParagraphStyle` with space above or below paragraphs and list items. Nothing crammed.
7. **Clean up styling:** after inserting text, reset bold and links on the new range, then reapply only the bold and links that should stay.
8. **If a batch is rejected** for a stale revision, read again and rebuild it. Never drop the revision guard.
9. **Look at it:** export the doc to PDF and check the changed pages for spacing, list indents and stray formatting.

If there's no Docs connector, say so. Offer the rewrite as text for the user to paste, and say the doc itself wasn't changed.

## Local files

- **.md, .txt, .html:** edit in place with exact string replacements. Keep the file's existing heading and list syntax.
- **.docx:** use a Word/docx skill if one is installed, as tracked changes when possible so the user can accept or reject each one. If none is, return the rewrite as text and say the file wasn't changed.
- Don't touch code blocks, front matter, link targets or tables of data.
- If the file is in a git repo, suggest committing before editing so `git diff` shows every change and `git checkout` undoes them.

## Tables (any format)

Leave cell data alone: numbers, names, dates, links. Wording in text cells and headers can be fixed. Never split, merge or reorder rows or columns.

## Pasted text

Return the rewritten text in full, followed by the report. Nothing is saved anywhere.
