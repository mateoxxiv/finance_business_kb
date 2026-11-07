---
tags:
  - status/seed
  - literature
  - chapter
type: chapter
book: "[[platzi-personal-finance-ai]]"
part: 0
chapter: 3
domain: personal-finance
sources:
  - "[[platzi-personal-finance-ai]]"
author: "Platzi (instructor not stated)"
date_read: "2026-11-02"
---

## Summary

Module 3 extends the diagnosis into the next 12 months. It builds a projected income statement (P&L) and a month-by-month cash flow in the same chat, with the loan installment as a fixed expense, and adds health indicators below the P&L. The output is a Google Sheets file. The module's argument is that a projection shows a deficit before it happens, which a past-looking diagnosis cannot do.

## Key Ideas

- A projection is the film of the next months, built from the photo of the diagnosis.
- Each month needs a clear cash balance, and the balance is what shows a deficit.
- Loan installments are fixed expenses in every month of the projection.
- Indicators (savings rate, debt load, housing share, card use, month-end cash) turn a table into warning signals.
- The LLM needs a Drive connection to create the Sheets file. Without it, nothing is created.
- Check the model's reasoning and assumptions before trusting the output.

## Rule

**Rule (module wording, paraphrased):** Project 12 months of cash with explicit assumptions, and read the indicators every month.

## Evidence Check

- The projection method is standard cash-flow forecasting, but the course gives no source for it.
- The indicator thresholds in the course are generic. Health ranges such as those in [[projected-personal-cash-flow]] are commonly cited rules of thumb and are **unverified** for any one country.
- The example deficit in the course is a single unsourced figure. Treat it as illustrative.

## Question to Test

If your projection shows a deficit in month 7, what would you change first: spending, income, or the timing of the payments? What would you need to know before choosing?

## Daily Practice

- **Calendar the irregulars** — Add one known irregular payment (insurance, tax, tuition, holidays) to your 12-month projection. Track: irregular items on the calendar.
- **Plan vs. actual** — Compare today's real spending with the projected budget for this point in the month. Track: days over and under plan.
- **What-if** — Change one assumption in the projection (income −10%, or one expense +20%) and note the lowest balance and its month. Track: scenarios run and lowest month found.

## Tools

- [[personal-finance-projection-prompt]] — the English rewrite of the module prompt, saved in `06-projects/`

## Links

- [[platzi-personal-finance-ai]] — the course this module belongs to
- [[projected-personal-cash-flow]] — concept note for the projection method
- [[cash-flow-analysis]] — the diagnosis that comes before this module (not written yet)
