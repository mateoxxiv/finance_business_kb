---
name: status
description: Generate a dashboard of the vault's current state: note counts by area, status tags, links, decisions, and stale seeds. Use when the user asks for an overview, status, or health check of the vault.
---

Generate a comprehensive overview of the vault's current state.

1. **Count notes** by folder and subfolder. Separate permanent, literature, decision, and project notes.

2. **Status distribution**: count `status/seed`, `status/growing`, and `status/evergreen`.

3. **Orphans**: notes with no incoming links and notes with no outgoing links.

4. **Decisions**: total records, open ones, and any past their `review_by` date.

5. **Models**: how many files are in `models/`, and which notes link to them.

6. **Recent activity**: most recently changed notes, from git history.

7. **Health metrics**:
   - Average links per note
   - Folders with zero notes (gaps)
   - Seed notes older than 2 weeks

8. **Dashboard**:
   ```
   Vault Status — [date]
   ========================
   Total notes: X (Y seed | Z growing | W evergreen)
   Decisions: A open | B past review date
   ...
   ```

9. **Recommend** three concrete next actions, for example "Promote 'Unit Economics' from seed to growing: it needs a recomputed worked example."
