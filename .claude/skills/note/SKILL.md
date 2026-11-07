---
name: note
description: Create an atomic permanent note on a finance, business, relationship, AI-applied, or mental-model topic. Use when the user asks to write, create, or add a note on a concept.
---

Create an atomic permanent note on the topic: $ARGUMENTS

Follow CLAUDE.md for language, note rules, and template.

1. **Research**: Search the vault (Glob and Grep) for related notes to avoid duplication and find links. If a literature note in `07-resources/` covers the topic, derive from it instead of writing from general knowledge.

2. **Scope check**: The topic must be one concept. If it is too broad, say so and suggest a split. Example: "Pricing" splits into "Price Elasticity", "Value-Based Pricing", and "Price Anchoring".

3. **Write the note** using `templates/permanent-note.md`:
   - No H1 title. The filename is the title.
   - Frontmatter holds tags, related, domain, and sources. Nothing inline.
   - TL;DR, Intuition (no formulas yet), Mechanics (with one worked example and stated assumptions), In Practice (2-3 bold-labeled applications), Exercises (basic, intermediate, advanced, with expected answers), Daily Practice (see below).
   - **Daily Practice**: at least 3 drills, each on one line as `- **Name** — action. Track: what to count.` Each drill fits in a normal day (under 10 minutes), uses a different setting where possible (work, personal, money, AI), and has a countable result. At least one is a short reflection or review. Drills never ask the user to record private details about real people in the vault.
   - Recompute every number in the worked example before writing it down.
   - Place it in the right folder: `01-finance/personal-finance`, `01-finance/corporate-finance`, `02-business`, `03-relationships/professional` or `personal`, `04-ai-applied`, or `08-mental-models`.
   - Tag `status/seed`.

4. **No models by default**: do not create spreadsheets or code. Use `/model` for that.

5. **Commit**: after writing, commit automatically with a very short message, e.g. `add note on price elasticity`, following the git rules in CLAUDE.md.

6. **Recommend**: suggest 2-3 follow-up notes and one resource each for the foundational, practical, and advanced levels.

End with the 📝 Lang block if the user made errors (see CLAUDE.md).
