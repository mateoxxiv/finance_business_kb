---
name: review
description: Review an existing vault note for atomicity, clarity, rigor, actionability, and links, and offer improvements. Use when the user asks to review, grade, or improve a note.
---

Review the note at: $ARGUMENTS

If no path is given, ask which note to review.

Evaluate the note on these criteria:

1. **Atomicity**: exactly one concept? If not, suggest the split.
2. **Clarity**: is the TL;DR one accurate sentence? Can someone without background follow the Intuition?
3. **Rigor**: are the numbers recomputed and the assumptions stated? Are sources cited? Are unverified claims marked?
4. **Mechanics**: is the framework explained (why it works), not just stated? Is the worked example complete?
5. **Application**: does "In Practice" connect to real decisions across domains? Is any claim anecdote-based without saying so?
6. **Exercises**: are there basic, intermediate, and advanced exercises with expected answers? Is there a Daily Practice section with at least 3 short, countable drills?
7. **Links**: are there enough `[[wikilinks]]`? Search the vault for notes that should be linked.
8. **Missing concepts**: concepts referenced that deserve their own note.
9. **Status**: seed, growing, or evergreen.

Present:
- **Score**: X/10 with a brief justification
- **Strengths**
- **Improvements**: specific and actionable
- **Missing links**
- **Suggested status**

Ask whether to apply the improvements. Do not edit until approved.
