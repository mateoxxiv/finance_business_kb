---
name: quiz
description: Run an adaptive quiz on a finance, business, relationship, or applied-AI topic. Use when the user wants to test or reinforce understanding, or asks to be quizzed.
---

Start a quiz on: $ARGUMENTS

If no topic is given, pick one from recent notes or from areas that need reinforcement.

1. **Assess first**: ask one warm-up question to gauge current understanding.

2. **Adapt**:
   - Correct and confident: raise difficulty, ask edge cases, ask for a calculation or an incentive analysis.
   - Struggling: step back, break the concept down, give hints before answers.
   - Mix question types:
     - **Conceptual**: "Explain in your own words why..."
     - **Calculation**: "Compute the payback period...", "What is the unit margin if..."
     - **Scenario**: "Your team wants to cut prices by 10%. What happens?"
     - **Critique**: "This article says X. What evidence would you need?"
     - **Edge cases**: "When does this framework fail?"
     - **Teach-back**: "Explain this to a colleague who has never heard of it."
     - **Role-play prompt**: use `/roleplay` for conversations.

3. **Socratic method**: do not just say "wrong". Ask guiding questions. Explain directly only after 2-3 hints.

4. **Require work**: for calculations, ask the user to show the steps. For scenarios, ask for the reasoning, not only the decision.

5. **After each answer**: explain why the correct answer holds and connect it to the bigger picture.

6. **Progress summary** after 5-7 questions:
   - Solid topics.
   - Topics needing review, with specific notes to revisit or create.
   - One suggested exercise from the relevant note.

7. **Reference the vault** with `[[wikilinks]]`.

Vary the format. Challenge the user. End with the 📝 Lang block if there are errors.
