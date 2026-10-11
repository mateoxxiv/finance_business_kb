---
name: decide
description: Create a decision record for a business, corporate-finance, personal-finance, relationship, or AI-adoption choice, with options, criteria, assumptions, and a review date. Also reviews a past decision against its actual outcome. Use when the user faces a choice to structure, or says "review decision".
---

Decision work for: $ARGUMENTS

Two modes. If the argument starts with `review`, use **Review mode** with the rest of the argument as the decision name. Otherwise use **New mode**.

## New mode

1. **Frame the question** in one sentence. What exactly must be chosen? If the question is vague, ask one clarifying question.

2. **Options**: list 2-4 realistic options, including "do nothing" when it is a real option. Do not invent a strawman.

3. **Criteria**: ask or infer what matters most, in order. Weight them if the trade-off is real.

4. **Numbers**: for each option, estimate the key figures (cost, cash impact, time, risk). Recompute any calculation in Bash or Python. Mark each figure as known, estimated, or guessed.

5. **Assumptions**: list what each option depends on, with a confidence level. Flag the two assumptions that would change the answer if wrong.

6. **Reversibility**: is this a one-way door (hard to undo) or a two-way door (easy to undo)? Two-way doors should be decided faster.

7. **Recommend** an option with the main reason, what it gives up, and what would change the recommendation. Be explicit about confidence.

8. **Write** `05-decisions/<short-slug>.md` from `templates/decision-record.md`. Set `decided` to today and `review_by` to a realistic date. Ask the user to confirm the decision before committing; a recommendation is not yet their decision.

9. **Commit** with a short message, e.g. `add decision record for pricing change`.

## Review mode

1. Find the record in `05-decisions/` by name.
2. Ask the user for the actual outcome, or check the vault for data they have provided.
3. Fill in the Review section: expected versus actual, which assumptions held or failed, and one lesson.
4. Set the status tag to `status/reviewed` and commit.
5. Point out any pattern across reviewed decisions (e.g. "you consistently underestimate onboarding time").

Use Socratic questions when the user is still deciding. Do not decide for them.
