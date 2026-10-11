---
name: roadmap
description: Generate or update the learning roadmap for the finance, business, relationships, and applied-AI vault based on its current state. Use when the user asks what to study next, for a plan, or for coverage gaps.
---

Generate or update the study roadmap.

Optional focus: $ARGUMENTS

1. **Audit the vault**: count notes per area, check status tags (seed, growing, evergreen), and identify gaps.

2. **Assess progress** per area:
   - 01-finance: personal finance, corporate finance
   - 02-business: strategy, pricing, operations, sales, management
   - 03-relationships: professional, personal
   - 04-ai-applied: use cases, cost and ROI, risk and governance, adoption
   - 08-mental-models: cross-domain frameworks
   - 05-decisions: number of records, how many reviewed

3. **Generate the roadmap** with:
   - What is covered (note counts and quality)
   - What is in progress
   - What is missing
   - **Recommended next steps**: ordered by prerequisites (e.g. accounting statements before valuation, mental models before negotiation tactics)
   - Estimated scope per topic

4. **Save** as `07-resources/study-roadmap.md`. Show it for review, then commit with a short message.

5. **Suggest** the next topic and offer to start `/session` on it.
