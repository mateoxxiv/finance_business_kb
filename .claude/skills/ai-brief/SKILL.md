---
name: ai-brief
description: Evaluate an AI use case for a business, team, or personal workflow (fit, cost, ROI, risk, data sensitivity, human oversight, adoption). Non-technical applied lens, not engineering. Use when the user asks whether or how to use AI for a task or process.
---

AI use-case brief for: $ARGUMENTS

This is an applied, non-technical evaluation. It is about value, risk, and adoption, not implementation. Follow CLAUDE.md.

1. **Task**: describe the task or process in one sentence. How often does it happen, who does it, and how long does it take today?

2. **Fit**: is the task a good match for AI? Consider:
   - Is the output easy to check (drafting, summarizing, classifying) or hard to check (judgment-heavy, high stakes)?
   - Is the input mostly text, data, or documents?
   - Is tolerance for error high or low?

3. **Economics**:
   - Current cost per task (time x loaded hourly cost).
   - AI cost per task (tool or API fee, plus the human review time that is still needed).
   - Savings per month and the break-even point. Recompute the arithmetic in Bash or Python and show assumptions.
   - Hidden costs: setup, training, error correction, change management.

4. **Risk and data**:
   - Data sensitivity: does the task involve confidential, personal, or regulated data? If yes, flag it before any other step.
   - Failure modes: hallucinated facts, bias, wrong tone, a customer-facing error.
   - Accountability: who is responsible for the output?

5. **Oversight design**: define where a human must review, approve, or stay in the loop, and what a quality check looks like.

6. **Adoption**: who must change behavior, what training they need, and how success will be measured (a metric and a baseline).

7. **Verdict**: go, pilot, or no-go, with a confidence level and the single assumption that would most change the verdict.

8. **Save** (if the user wants) to `04-ai-applied/` as a permanent note on the use-case pattern, or to `06-projects/` for a specific case. Commit with a short message.

Do not recommend specific vendors or make claims about model capabilities without checking current documentation with WebSearch. Note the date of any claim.
