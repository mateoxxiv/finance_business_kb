---
name: model
description: Build a spreadsheet or small Python calculator for a finance or business model (budget, cash flow, unit economics, loan amortization, pricing scenarios, NPV). Use only when the user explicitly asks for a model, spreadsheet, or calculator.
---

Build a model for: $ARGUMENTS

This is the only path that creates spreadsheets or code files. Do not create them otherwise.

1. **Check context**: search the vault for the related note. The model should illustrate the note, not replace it.

2. **Assumptions first**: list every input in a table at the top of the model, with units, sources, and a short note on why each value was chosen. Nothing hardcoded in formulas.

3. **Build**:
   - Default format: `.xlsx` via the xlsx skill, with live formulas, so the user can change assumptions. Use Python only if the user asks for code or the calculation is heavy.
   - Save in `models/`.
   - Include a scenario switch or sensitivity table (base, downside, upside) for the key drivers.
   - Handle edge cases: zero, negative values, a rate of 0%, a single period.

4. **Verify**: recompute the base case independently in Python or by hand and compare it with the model output. Report any mismatch.

5. **Explain**: walk through the structure, the key assumptions, and which inputs move the answer most.

6. **Link** the model from the related note, if one exists.

7. **Commit** with a short message such as `add unit economics model`. Show the file for review first if the user asked to review before committing.
