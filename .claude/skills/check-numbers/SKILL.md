---
name: check-numbers
description: Audit the calculations, formulas, statistics, and factual claims in vault notes by recomputing them and checking sources. Use when the user asks to verify, audit, or fact-check numbers or formulas in a note or folder.
---

Audit the numbers, formulas, and factual claims in: $ARGUMENTS

The scope can be a note path, a folder (e.g. `01-finance/corporate-finance`), or `all`. If no scope is given, ask.

**Diagnosis only. Do NOT edit any note until the user approves the fixes.**

The standard is evidence, not plausibility. A figure passes only when it has been recomputed or traced to a source.

## 1. Find notes in scope

- Keep notes with calculations, formulas, statistics, or factual claims about companies, markets, regulations, or research findings.
- Skip purely conceptual notes that contain no figures.
- Tell the user how many notes are in scope before starting.

## 2. Verify

- **Recompute** every worked example with Bash and Python (or a spreadsheet). Check the arithmetic, units, and rounding.
- **Check formulas** against the standard definition (e.g. NPV, compound interest, payback, contribution margin, amortization, EBITDA). Test edge cases: zero rate, one period, negative cash flow.
- **Check consistency**: percentages sum correctly; probabilities stay in [0, 1]; the signs of cash flows make sense; units match on both sides.
- **Check time-sensitivity**: statistics and regulations change. Flag any figure without a date.
- **Check claims** against primary sources (annual reports, official statistics, peer-reviewed studies, regulators). Use WebSearch and WebFetch. Mark any claim that cannot be traced as unverified.
- **Check causal language**: "X causes Y" needs experimental or strong quasi-experimental evidence. Correlational findings should be described as such.
- **Cross-note consistency**: notation and figures must agree across notes on the same topic.

## 3. Confidence labels

- **Verified error**: shown by recomputation or a quoted primary source. Give the evidence.
- **Likely error**: strong reasoning, not confirmed. Say what would confirm it.
- **Unverifiable**: needs a source the user must check. Say which one.

A note is **clean** only if every figure and formula passed. Do not report style preferences as errors.

## 4. Report

Group findings by severity, most serious first. Link each as `[file.md:line](path:line)`:
1. Wrong formula or wrong result
2. Figure or claim contradicted by a source
3. Missing assumption, unit, or date
4. Small slips (rounding, notation, stale comments)

End with a one-line clean summary, the values you verified and how, and the unverifiable items.

## 5. Fix on approval

Show proposed corrections before editing. After editing, rerun the same checks on the corrected versions. Commit with the message `fix figures found in audit: <scope>`.
