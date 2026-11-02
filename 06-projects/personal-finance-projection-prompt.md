**Source:** Platzi, *Curso de Finanzas Personales con Inteligencia Artificial*, module 3 (12-month projection). This is my own English rewrite of the course prompt, saved as a working tool. It runs in the same chat where you already uploaded your statements and built the diagnosis. Module note: [[platzi-m3-cash-flow-projection]]. Concept note: [[projected-personal-cash-flow]].

**Status:** tool, not a permanent note. Revise it after testing with real statements.

**Requires:** your LLM must be connected to Google Drive, or the Google Sheets file won't be created.

**What I left out on purpose:** the course prompt also asks the model to calculate net worth from personal asset and debt figures. Those figures are private, so they stay out of the vault. Run that part in your own chat.

---

## What it does

Takes the diagnosis from your statements and projects a 12-month income statement (P&L) with cash flow by month, one column per month. It includes the monthly loan installment as a fixed expense, and it adds health indicators below the P&L. The output is a Google Sheets file in your Drive.

---

## Prompt

Using the assumptions from the statements I uploaded earlier, build a 12-month projected income statement (P&L). Put the months in columns and list income and each of my expense categories as rows, so the cash flow is shown month by month.

Keep it simple:
1. Define the income and expense inputs clearly, then calculate cash flow for each month.
2. Include the monthly loan installment as a fixed expense.
3. Add the key financial indicators below the P&L, month by month.

For the indicators, use common personal finance best practices and state the value that signals good financial health for each one. Give the healthy range or threshold, not only the figure.

Deliver the result as a Google Sheets file in my Drive.

Rules:
- Use only the amounts from my statements. Mark any value you assumed as an assumption, and list every assumption on a separate sheet.
- Show each irregular cost (insurance, taxes, yearly fees, holiday spending) in the month it is paid, not spread across the year, unless I ask otherwise.
- If a figure is missing from the statements, mark it missing. Do not estimate it.
- Never invent transactions or categories that are not in the documents.

---

## After the first output

- Check the totals against the statements. The model can miss a category or misread a figure.
- Read the assumptions sheet before you trust any month.
- Test the downside: lower the income by 10% for three months and see when the balance goes negative.
- Add known events such as bonuses, insurance premiums, and tuition in their exact months.
