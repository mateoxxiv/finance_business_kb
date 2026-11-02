**Source:** Platzi, *Curso de Finanzas Personales con Inteligencia Artificial*, module 5 (net worth). This is my own English rewrite of the course prompt, saved as a working tool. It runs in the same chat or Google Sheets file as your projected income statement. Module note: [[platzi-m5-net-worth]]. Concept note: [[net-worth]].

**Status:** tool, not a permanent note. Revise it after testing with real figures.

**What I left out on purpose:** the lesson's example figures and any personal asset or debt amounts. Enter your own values in your own chat, not here.

---

## What it does

Calculates net worth (assets minus liabilities) for one date, separates total net worth from liquid net worth, and repeats the snapshot each month so you can see the trend.

---

## Prompt

Calculate my net worth in the same file where I keep my projected income statement and cash flow. Use the figures below. If a figure is missing, mark it missing and do not estimate it.

**Assets (value today):**
- Home or property
- Vehicles
- Cash and bank accounts (use the balance on the latest statement)
- Investments
- Pension and severance savings
- Businesses or partnership stakes
- Other valuable assets (equipment, items I could sell)
- Money other people owe me (include it, and flag it as doubtful if I expect no repayment)

**Liabilities (amount owed today):**
- Mortgages
- Vehicle loans
- Credit card balances (use the latest statement balance)
- Personal or other loans, including money borrowed from family

**Calculate:**
1. Total assets, total liabilities, and net worth (assets minus liabilities).
2. Liquid net worth: liquid assets (cash, bank accounts, investments that can be sold quickly) minus liabilities. Exclude property, vehicles, and pension or severance savings that I can't access now. State the list you excluded.
3. Debt-to-assets ratio: total liabilities ÷ total assets.
4. Net worth change since the last snapshot, in amount and percentage, if I provide a previous date.

Show each figure with its date and state every assumption. Do not invent values.

---

## After the first output

- Build the snapshot monthly on the same date each month, for example the last day, so the comparisons are fair.
- Explain the gap between total and liquid net worth before you decide anything. A positive total with a negative liquid number is common when most wealth sits in property or pensions.
- If the result is negative, use it as a baseline. The aim is the trend, not the single number.
- Check the totals against the statements; the model can misread a figure.
