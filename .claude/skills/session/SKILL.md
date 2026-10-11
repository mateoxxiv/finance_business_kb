---
name: session
description: Run a focused guided study session on a topic (finance, business, relationships, applied AI, or a mental model). Use when the user wants to study, learn, or go deep on a topic in one flow.
---

Start a focused study session on: $ARGUMENTS

If no topic is given, read `07-resources/` and `08-mental-models/` for gaps, then suggest the next logical topic.

The vault is DEEP-FIRST: intuition, then a framework, then a worked example with real numbers, then application, then exercises. Follow CLAUDE.md.

1. **Introduction** (short):
   - What the topic is and why it matters for business, money, or working with people.
   - Prerequisites. Check whether those notes exist and warn about gaps.
   - Outline the session.

2. **Concept explanation**:
   - Build from first principles. Explain the framework, the mechanism, and the intuition.
   - Work at least one numerical example step by step. Recompute it with Bash/Python if it matters.
   - Connect to notes the user already has.
   - Name the trade-off or the condition under which the framework fails.

3. **Reference existing notes**:
   - List related vault notes and what each covers.
   - Identify gaps that future notes should fill.
   - Do NOT create notes during the session. Use `/note` afterwards.

4. **Application exercise**:
   - Give a realistic scenario (corporate, personal, professional, or AI) and ask the user to apply the framework.
   - Give hints before answers.

5. **Knowledge check** (5-7 questions, adaptive):
   - Warm-up first. Increase difficulty based on answers.
   - Mix types: conceptual, calculation, scenario, "what would happen if", critique of a claim.
   - Socratic method. Do not give answers; guide with hints.

6. **Wrap up**:
   - Summarize what was learned and the remaining gaps.
   - Update `07-resources/study-roadmap.md` if it exists.
   - Commit any approved files with a short message.
   - Suggest the next topic.

7. **Resources**: always end with one foundational resource (textbook or classic book), one practical resource (article, course, or template), and one advanced resource (primary report, research paper, or case study).
