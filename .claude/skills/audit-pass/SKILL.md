---
name: audit-pass
description: Run the weekly AI pass of the Payema Tech site audit on Outreach tracker leads and write the results to Notion for the manual check-in. Use when the user says "/audit-pass", "run the AI audit pass", or "audit the leads" at the start of the week.
argument-hint: [business names to audit instead of the default 5]
---

# AI audit pass

Rules live in `projects/payema-tech/audit-checklist.md` (Pass 1, "Picking the 3 findings", sentence bank). Don't restate them; read those sections.
Tracker: Outreach tracker, data source `collection://444d92df-b629-81ae-87f2-000b33ca5631` (workspace `notion-payema`). Check-in view: `view://446d92df-b629-81e4-9557-000c9c78b380`.

Keep AI usage small: one script run per lead, no browsing, never read raw PageSpeed JSON.

## 1. Pick the leads
- With names as the argument, use those rows.
- Otherwise query the data source: Stage = `1. Lead`, Audit empty, ordered by Added ascending.
  - **Site leads:** Website not empty, the 4 oldest.
  - **No-site leads:** Website empty, the 4 oldest.
- None found: say so and stop.

## 2. Run the checks (site leads)
- `python3 .claude/skills/audit-pass/audit_pass.py <Website>` prints `{check: [result, value]}`.
- Key: `PAGE_SPEED_INSIGHT_API_KEY` in the repo-root `.env` (or `PSI_KEY` in the env); the script reads it. Key missing: say so once. The script falls back to local Lighthouse, marked `(local)`. Local scores are for sorting only and are never quoted in a finding.
- Check 1 says "near the FAIL line": run the script twice more and use the median score.
- `home` CHECK (site down or blocked): write that as the only result, Audit = `AI done`, no findings.

## 3. Draft the findings
- Follow "Picking the 3 findings" using only the AI results. CHECK and NOTE are never findings.
- Write each one in PT from the sentence bank, quoting the measured value.
- Fewer than 3 FAILs: write what there is. The check-in adds findings from the manual checks.
- Draft Site state: Weak if any FAIL ranks at levels 1–3, otherwise OK.

## 4. Write to Notion (per lead)
- **Page body:** append `## Audit AI pass <YYYY-MM-DD>` and a table with columns check, result, value. Then a list of CHECK items to resolve in the check-in, plus the 1c page weight note for the call. Then append `## Manual check-in (Pass 2)`: one to-do per Pass 2 row of `audit-checklist.md` (2a–2f, 9, 10a–10e, 12, resolve CHECKs, confirm findings, set Audit/Stage + time taken), with lead-specific hints in brackets. Andres ticks = PASS, unticked = FAIL with the reason in brackets.
- **Properties:** Findings = the numbered PT findings; Site state = draft; Audit = `AI done`.
- **No-site leads:** Audit = `Manual only`, Site state = `None`. Nothing else.
- **Never change Stage**, Findings on rows that already have an Audit value, or anything on rows outside the selection.

## 5. Report
One line per lead: business, number of FAIL/CHECK results, the draft findings. Then point to the Check-in view and the manual check-in in `audit-checklist.md` (Pass 2).
