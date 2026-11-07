---
tags:
  - status/seed
  - personal-finance
related:
  - "[[cash-flow-analysis]]"
  - "[[budgeting]]"
  - "[[debt-payoff-strategies]]"
  - "[[net-worth]]"
  - "[[expense-classification]]"
domain: personal-finance
sources:
  - "Platzi, Curso de Finanzas Personales con Inteligencia Artificial, module 3 (practical source, secondary; see [[platzi-m3-cash-flow-projection]])"
---

> **TL;DR** — A projected personal cash flow estimates, month by month, the money coming in and going out over the next year, so you can see a deficit before it happens.

---

## Intuition

A diagnosis of your past statements is a photo of where you stand. A projection is the film of the next months: it asks what happens to your cash if the current pattern continues and what known events are coming. The question it answers is simple: will my balance stay positive, and if not, when and by how much?

It matters because most budget shortfalls are predictable. A yearly insurance premium or a December spike is not a surprise, but it becomes one when nobody put it on the calendar.

## Mechanics

| Element | Definition / formula | Why it matters |
|---------|----------------------|----------------|
| Net cash flow (month t) | Income(t) − Expenses(t) | Shows whether the month adds or drains cash |
| Ending balance (month t) | Ending balance(t−1) + Net cash flow(t) | Shows whether you run out of money |
| Savings rate | (Income − Expenses) ÷ Income, summed over the year | The first health signal; it shows how much income stays with you |
| Debt service ratio | Monthly loan installments ÷ Income | Shows how much of your income is already committed to debt. A lending rule of thumb keeps total debt payments under about 36% (unverified) |
| Housing ratio | Housing cost ÷ Income | Shows how heavy the largest fixed cost is. A common rule of thumb is near 30% (unverified, not a measured health threshold) |

Irregular costs (an annual premium, a holiday bonus of spending, a yearly tax) are recorded in the month they are paid, which is cash basis. This is different from an income statement, which spreads costs across the period in which they are earned. The cash view is the right one for survival, because a bill can't be paid with the cost you accrued.

> Worked example (fictional numbers, currency units, assumptions below):
> Assumptions: monthly income 3,000,000 stable for 12 months, starting cash 500,000, June to May. Ordinary monthly expenses total 2,950,000 (housing 1,000,000; food 600,000; transport 300,000; utilities 250,000; loan installment 450,000; other variable 350,000). Annual insurance premium 360,000 paid in September. Extra holiday spending 400,000 in December. No interest, inflation, or income change.
>
> - Ordinary monthly surplus: 3,000,000 − 2,950,000 = 50,000.
> - September: 50,000 − 360,000 = −310,000. December: 50,000 − 400,000 = −350,000.
> - Ending balance: June 550,000; July 600,000; August 650,000; September 340,000; October 390,000; November 440,000; December 90,000; January 140,000; February 190,000; March 240,000; April 290,000; May 340,000.
> - Annual net flow: 12 × 50,000 − 360,000 − 400,000 = −160,000. Savings rate for the year: −160,000 ÷ 36,000,000 = −0.44%.
> - Housing ratio: 1,000,000 ÷ 3,000,000 = 33.3%. Debt service ratio: 450,000 ÷ 3,000,000 = 15.0%.
>
> Result: the balance never goes negative here, but it falls to 90,000 in December. The year ends with 160,000 less than it started (500,000 becomes 340,000), so the plan is still losing money even though no single month looks alarming.

## In Practice

**Corporate** — A company's 12-month cash forecast works the same way. Finance teams track the balance month by month and call the number of months before cash runs out the "runway." A seasonal business can show a healthy annual profit and still run out of cash in its slow months.

**Personal** — Before a planned purchase, such as a car service or a tuition payment, project the cash for the next 12 months with that payment included. If the balance dips below a safe floor, move the payment, split it, or fund it first.

**AI** — An LLM can draft the table from pasted statements, but it can also miss a category or invent a figure. Check the totals against the statements, and read the model's stated assumptions before trusting the output.

## Exercises

**Basic** — Using the worked example, the insurance premium rises to 480,000. What is the ending balance in May? Expected answer: 220,000 (340,000 − 120,000).

**Intermediate** — Instead of paying the premium and holiday spending in one month, set aside 1/12 of each every month. What is the monthly surplus, and what is the ending balance in May? Expected answer: the monthly surplus becomes −13,333.33 (50,000 − 30,000 − 33,333.33), and the ending balance in May is still 340,000. Smoothing changes the timing of the balance but not the year's total.

**Advanced** — Income falls 10% to 2,700,000 for June, July, and August, and expenses stay the same. When does the balance go negative? Expected answer: the balance ends June at 250,000, July at 0, and August at −250,000, so it goes negative in August. The model breaks when income is treated as stable. A projection should include a downside scenario.

## Daily Practice

- **End-of-day balance check** — Compare today's account balance with the projected balance for this point in the month. Track: gap between projected and actual.
- **Next irregular bill** — Name the next irregular payment in the coming 90 days and the month it falls in. Track: irregular bills found that were missing from the projection.
- **AI cross-check** — Ask a chatbot to project next month's cash from a fictional table, then recompute one total by hand. Track: totals checked and errors found.
