---
name: case
description: Turn a business, finance, or people situation into a structured case analysis with numbers, scenarios, stakeholder incentives, and a recommendation with confidence. Use when the user describes a situation and asks for analysis, a case study, or how to think through a problem.
---

Analyze this case: $ARGUMENTS

Use this to practice applying the vault's frameworks to realistic situations. Keep names generic or fictional if the case is from a real situation the user describes; do not store private personal details in the vault.

1. **Situation**: restate the case in 3-4 sentences. What happened, who is involved, what is at stake.

2. **Problem statement**: one sentence on the real decision or problem, separated from its symptoms. Example: "Sales fell 15%" is a symptom; "our price is above the value customers perceive" may be the problem.

3. **Stakeholders and incentives**: who cares about what, and what each party gains or loses. Incentives explain most behavior.

4. **Frameworks**: choose 2-3 relevant frameworks from the vault (`08-mental-models/`, `02-business/`, `01-finance/`, `03-relationships/`). Explain why each one fits.

5. **Numbers**: build the simple model. Assumptions table first. Recompute in Bash or Python. Show base case plus a downside and an upside.

6. **Options**: 2-4 options, each with its main trade-off.

7. **Recommendation**: one option, the reason, what it gives up, confidence level (high / medium / low), and the evidence that would change the answer.

8. **Blind spots**: what information is missing, and what the analysis might be ignoring (second-order effects, people's reactions, timing).

9. **Socratic check**: end with one question that tests the user's own reasoning before revealing a full answer, if the user is studying the case.

10. **Save** (only if the user wants): write to `06-projects/case-<slug>.md` and commit with a short message.
