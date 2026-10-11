---
name: news
description: Search for recent developments in business, finance, and AI-in-business and summarize them as a dated digest. Use when the user asks for news, updates, or what is new in these areas.
---

Search for recent news and developments.

Optional focus area: $ARGUMENTS

1. **Search** with WebSearch. If a focus area is given, narrow to it. Otherwise cover:
   - Company and sector news relevant to strategy, pricing, or operations
   - Regulation and policy affecting business or personal finance
   - Research and reports (central banks, official statistics, consultancies, academic work)
   - AI adoption in business: new tools, case studies, cost and risk developments

2. **Filter** for relevance to the vault's domains. Drop hype and anything without a primary source.

3. **Summarize** each item:
   - **Headline**: what happened, with the date
   - **Why it matters**: which concept or framework it illustrates
   - **Source**: URL
   - **Vault relevance**: which folder it belongs in

4. **Be strict about claims**: no forecasts, no investment or purchase recommendations. Separate reported facts from commentary.

5. **Suggest literature notes** for the 2-3 most important items and ask whether to create them with `/literature`.

6. **Flag learning gaps** when an item uses a concept the vault does not yet cover.
