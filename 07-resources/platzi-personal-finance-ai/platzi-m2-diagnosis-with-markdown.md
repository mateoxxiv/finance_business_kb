---
tags:
  - status/seed
  - literature
  - chapter
type: chapter
book: "[[platzi-personal-finance-ai]]"
part: 0
chapter: 2
domain: personal-finance
sources:
  - "[[platzi-personal-finance-ai]]"
author: "Platzi (instructor not stated)"
date_read: "2026-11-02"
---

## Summary

Module 2 shows how to run a personal financial diagnosis with an AI chatbot using one month of documents: a bank statement, a card statement, loan statements, and a payslip, plus a Markdown file that defines the analysis. The model returns a few actionable metrics (net monthly income, consumer spending, savings rate, debt load, card use) and alerts such as a balance that fell during the month. The module argues that small recurring expenses, which feel harmless, add up over a year, and it says a 12- or 24-month history shows patterns that one month cannot.

## Key Ideas

- One month of documents is enough for a first diagnosis. A longer history comes later.
- The payslip matters because it shows the gap between gross salary and the net amount that reaches your account.
- The Markdown file is the guide the model follows. It is the structure, not the data.
- The output should be specific indicators, not general prose: net income, consumer spending, savings rate, debt load, and card utilization.
- Alerts make the numbers concrete. The course's example: a balance that fell from 1,650,000 to 1,284,000 in one month means spending exceeded income.
- Small recurring expenses ("ant expenses") add up. The course's example: a daily coffee of 8,000 is 240,000 a month and 2,880,000 a year.
- Keep statements private: do not share them with other people.

## Rule

**Rule (module wording, paraphrased):** Make the spending pattern visible in numbers before judging it, and check the small recurring charges first.

## Evidence Check

- The arithmetic in the examples is right: 1,650,000 − 1,284,000 = 366,000 drop; 8,000 × 30 = 240,000 per month; 240,000 × 12 = 2,880,000 per year.
- The claim that a model "analyzes patterns the human eye misses" is **unverified**. A model can also miscount or invent a category. The module doesn't mention checking the output against the statements.
- "Models are safe for personal financial data" is a **strong claim**. Whether a provider stores or trains on uploads depends on its privacy settings and terms. Check them before uploading.
- The module does not give a source for the idea that 12- or 24-month histories show seasonal patterns. The idea is plausible, and the course promises it for a later class.

## Question to Test

Choose one small recurring charge you have. Multiply it by 12. Would you still call it small, and what would you give up to keep it?

## Daily Practice

- **Recurring charge × 12** — Pick one recurring charge and multiply it by 12. Track: annual cost found, and whether you kept, cut, or renegotiated it.
- **Improve the prompt file** — Add or refine one instruction in your diagnosis Markdown file, such as a category, a metric, or an alert rule. Track: instructions added.
- **Check the AI** — Pick one figure the chatbot reported and verify it against the statement. Track: figures checked and errors found.

## Tools

- [[personal-finance-analyzer-prompt]] — the English rewrite of the Markdown-guided analysis prompt, saved in `06-projects/`

## Links

- [[platzi-personal-finance-ai]] — the course this module belongs to
- [[platzi-m1-financial-diagnosis]] — the module before this one
- [[expense-classification]] — concept note for separating consumption from asset-building spending (not written yet)
- [[cash-flow-analysis]] — concept note for the diagnosis (not written yet)
