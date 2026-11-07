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
   - **Daily Practice in every chapter or module note**: at least 3 drills that apply the chapter's rule, each on one line as `- **Name** — action. Track: what to count.` Each fits in under 10 minutes, uses a different setting where possible, and has a countable result. At least one is a short reflection. Drills never ask the user to record private details about real people in the vault.
   - **Courses follow the book structure.** A course is a book with modules. Use the same folder layout: `07-resources/<course-slug>/<course-slug>.md` as the hub, and one chapter note per module, named `<short-prefix>-mYY-<topic>.md` (for example `platzi-m3-cash-flow-projection.md`). Each module note uses `templates/chapter-note.md`, with the same sections as a book chapter (Summary, Key Ideas, Rule, Evidence Check, Question to Test, Links). Never create a flat course note in `07-resources/`.
   - **Tools from a module** (prompts, checklists, calculators): save them in `06-projects/`, not in the hub or the module note. Each tool file links back to its module note, and the module note links to the tool in its Links section, so the two stay wired together.
   - **Rigor rule for courses:** a course is a practical source. The module note states which concepts need a theory source, and the Evidence Check says so. Concepts become permanent notes only after a rigorous source is cited.

3. **Identify permanent notes**: list 1-3 atomic concepts from the takeaways under "Permanent Notes Created", as links even if the notes do not exist yet.

4. **Show the note** for review, then **commit** with a short message such as `add literature note on negotiation`.

5. Ask whether to create any of the identified permanent notes now.
