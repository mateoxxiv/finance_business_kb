---
name: literature
description: Create a literature note summarizing a book, article, report, course, paper, or video. Use when the user shares a URL, title, or topic and wants it captured in the vault.
---

Create a literature note from: $ARGUMENTS

The argument can be a URL, a title, or a topic to search for. Follow CLAUDE.md.

1. **Fetch the source**:
   - URL: use WebFetch.
   - Title: use WebSearch to find it, then fetch.
   - Topic: search for the best recent authoritative source (primary report, peer-reviewed work, or a well-regarded book).

2. **Create the note** from `templates/literature-note.md`:
   - Fill in source URL, type, author, and date.
   - Write the summary in your own words.
   - Extract 3-5 key takeaways.
   - In "My Thoughts", judge the evidence: is the claim backed by data, or anecdotal? Flag anecdote-driven advice clearly.
   - For books and courses, fill the Chapter Map and All Topics at a Glance sections.
   - Save in `07-resources/`. For books and courses, save the hub note in its own subfolder, `07-resources/<book-slug>/<book-slug>.md`.
   - For books and courses, add one chapter note per chapter as it is read, from `templates/chapter-note.md`, in the same subfolder. Name it `<short-prefix>-pX-chYY-<topic>.md` (for example `carnegie-p1-ch01-dont-criticize.md`). Link it from the hub's Chapter / Section Map and All Topics at a Glance. Never put chapter content in the hub.

3. **Identify permanent notes**: list 1-3 atomic concepts from the takeaways under "Permanent Notes Created", as links even if the notes do not exist yet.

4. **Show the note** for review, then **commit** with a short message such as `add literature note on negotiation`.

5. Ask whether to create any of the identified permanent notes now.
