---
name: vault-audit
description: "Strict, read-only audit of vault notes against the permanent-note, decision-record, and literature-note templates and CLAUDE.md rules. Reports FAIL and WARN per file and line; never edits. Argument: all (default), a folder such as 01-finance or 05-decisions, or a note path."
---

Audit the vault notes in scope: $ARGUMENTS

If no scope is given, use `all`.

This skill is **read-only**. Do NOT edit any note. The checks are mechanical and live in `.claude/skills/vault-audit/audit.py`, so run the script rather than re-checking by hand.

## 1. Run the checker

From the vault root, run:

```bash
python .claude/skills/vault-audit/audit.py $ARGUMENTS
```

If no argument was given, run it with no argument (it defaults to `all`). The exit code is 1 when there is at least one FAIL.

If `python` is not found on Windows, try `py` instead.

## 2. Scope

- **Permanent notes**: `01-finance/`, `02-business/`, `03-relationships/`, `04-ai-applied/`, `08-mental-models/`
- **Decision records**: `05-decisions/` (files directly in the folder)
- **Literature notes**: `07-resources/`, except `study-roadmap.md`
- Not checked: `00-inbox/`, `06-projects/`, `templates/`, `models/`

Links are resolved against the whole vault, so a note in scope can link to anything.

## 3. Rules the checker enforces

**Permanent notes** (from `templates/permanent-note.md` and CLAUDE.md):
- Location: `01-finance` must use `personal-finance` or `corporate-finance`; `03-relationships` must use `professional` or `personal`; `02-business`, `04-ai-applied`, and `08-mental-models` sit directly in their folder.
- Frontmatter has exactly `tags`, `related`, `domain`, `sources`. No extra keys.
- Exactly one `status/seed|growing|evergreen` tag. The domain value is also a tag.
- `domain` is in the allowed list. `related` has at least 2 `[[wikilinks]]`. `sources` is not empty.
- Exactly one `> **TL;DR** —` line, and it is one sentence.
- No H1. H2 sections are exactly Intuition, Mechanics, In Practice, Exercises, in that order.
- Mechanics contains the table header and a "Worked example".
- In Practice has 2 to 4 bold-labeled paragraphs (a line starting with `**Label**`).
- Exercises has Basic, Intermediate, Advanced, once each, in order, and each one has an "Expected answer:".
- Daily Practice comes last and has at least 3 drills formatted `- **Name** — action. Track: count`. A missing section is a WARN (older notes); fewer than 3 drills is a FAIL. Chapter notes follow the same rule, with Daily Practice placed before Links.
- Notes are code-free by default: any code block is a WARN. A Python snippet over 20 lines is a FAIL. The note is at most 70 lines (warning at 60).
- Filename is lowercase kebab-case.
- No template leftovers, no `Forward link`, every `[[link]]` resolves.
- Warnings: no incoming links (orphan), related link not reciprocal, plain-text `see X`.

**Decision records** (from `templates/decision-record.md`):
- Located directly in `05-decisions/`.
- Frontmatter has exactly `tags`, `domain`, `decided`, `review_by`, `reversibility`.
- Tags include `decision` and exactly one `status/open|reviewed`.
- `decided` and `review_by` are real YYYY-MM-DD dates. `reversibility` is `one-way` or `two-way`.
- Sections are Question, Options, Criteria, Assumptions, Decision, What Would Change My Mind, then a Review section.
- Options has the table header.

**Literature notes** (from `templates/literature-note.md`):
- Frontmatter has exactly `tags`, `type`, `domain`, `sources`, `author`, `date_read`.
- Tags include `literature` and one status tag.
- `type` is book, article, report, course, paper, or video. `sources` has a URL. `date_read` is a real past date in YYYY-MM-DD.
- Sections are Summary, Key Takeaways, My Thoughts, Permanent Notes Created, Gaps. Book and course notes also need Chapter / Section Map and All Topics at a Glance. Other types must not have them.
- Summary is 2 to 4 sentences. Key Takeaways has 3 to 5 numbered items.
- Permanent Notes Created has at least one link.
- Course notes include a "Role in the vault" caveat.

**Chapter notes** (from `templates/chapter-note.md`, `type: chapter`, in a book's subfolder of `07-resources/`):
- Frontmatter has exactly the literature keys plus `book`, `part`, `chapter`.
- Tags include `literature`, `chapter`, and one status tag. `book` is a `[[link]]` to the hub note. `part` and `chapter` are whole numbers.
- `sources` has a URL or a `[[link]]`. `date_read` is a real past date.
- Sections are Summary, Key Ideas, Rule, Evidence Check, Question to Test, Links (an optional Quotes section is allowed). Summary is 2 to 4 sentences. Links has at least one link. At most 70 lines.
- Warning: the hub's Chapter / Section Map does not link to the chapter note.

## 4. Report

Present the script output as-is, grouped by file. Then add:

- **Summary line**: notes scanned, clean notes, total FAIL and WARN.
- **Top problems**: the three rules that fail most often, with the count for each.
- **Next step**: ask which findings to fix. Fix only what the user approves, then re-run the script on the changed files to confirm.

If the checker itself fails to run (for example a Python error), report the traceback and stop. Do not fall back to a manual review and present it as the audit result.
