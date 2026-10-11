---
name: connect
description: Scan the vault for missing links, bridge notes, orphan notes, and cross-domain connections between finance, business, relationships, AI, and mental models. Use when the user asks to find connections or improve how the vault links together.
---

Analyze the vault and find missing connections between notes.

1. **Scan**: read all permanent, literature, and decision notes. Note which topics exist and how they link.

2. **Missing links**: find notes that mention a concept covered elsewhere without linking to it. Example: a "Working Capital" note that mentions "cash conversion cycle" without linking to it.

3. **Cross-domain bridges**: find pairs that should connect across folders. Examples:
   - "Opportunity Cost" (`08-mental-models`) ↔ a personal finance budgeting note
   - "Anchoring" (`08-mental-models`) ↔ "Price Anchoring" (`02-business`) ↔ a negotiation note
   - "Unit Economics" (`01-finance/corporate-finance`) ↔ an AI cost-per-task note (`04-ai-applied`)
   Suggest bridge notes where a gap needs one.

4. **Orphans**: notes with zero or very few links in or out.

5. **Decision links**: decision records (`05-decisions/`) should link to the frameworks they used.

6. **Present**:
   - **Missing links**: "Note A should link to Note B because..."
   - **Bridge notes needed**: "A note on X would connect Y and Z"
   - **Orphans**
   - **Cluster analysis**: well-connected versus sparse areas

7. **Ask** which connections to add. Apply only after approval, then commit with a short message.
