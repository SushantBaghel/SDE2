---
description: Give the next DSA problem from the SDE2 plan sheet, then mark it in the sheet when solved
argument-hint: [problem name | topic | "stats"]
---

The user wants a DSA problem from their plan sheet `plans/SDE2-DSA-plan.xlsx`: $ARGUMENTS

Always pick from the sheet. Never invent a problem or take one from anywhere else
unless the user names a specific problem that is not in the sheet.

Use the helper script (it needs the repo venv; if `.venv` is missing, run
`python3 -m venv .venv && .venv/bin/pip install openpyxl` first):

- `.venv/bin/python scripts/dsa_sheet.py next` gives the next problem: "In progress"
  first, then "To do" in plan-date order. Add `--topic graphs` for a topic, or
  `--count 2` for the day's pair (the sheet's rule is two a day, easier one first).
- `... find "<name>"` looks up a problem the user named, and also searches the
  "Already done" sheet.
- `... mark "<name>" --status Done --revise No|Yes --note "<text>"` updates the row.
- `... stats` shows progress, how far behind schedule they are, and what is marked for revision.

## 1. Present the problem with everything

Show all of the sheet's fields: problem, level, topic, planned date, companies
(Asked at), list (Striver SDE / NeetCode 150 / Company-asked) and any notes.
Then give the full problem statement written out, 2 or 3 examples with
explanations, constraints, and the LeetCode link
(`https://leetcode.com/problems/<slug>/`).

Do **not** show the solution yet. The sheet's rule is to try for 25 minutes first.
Offer progressive hints if they get stuck. Give the full solution straight away
if they ask for it.

If `questions/` already has a file for this problem (for example LRU Cache, Merge
k Sorted Lists, Kth Largest, Number of Islands or Word Break), say so and use that
file instead of making a new one.

## 2. Solution, when they have attempted it or ask for it

Follow `questions/_template-dsa.md`: brute force, then the optimised approach with
time and space complexity, Java code, the pattern and how to recognise it, common
follow-ups the interviewer asks, and edge cases. Save it as
`questions/YYYY-MM-DD-slug.md` (today's date, `next_review` 3 days out,
`companies` from the sheet) with a runnable `solutions/<Name>.java`, and add a row
to `INDEX.md`, as `/add-question` does.

## 3. Mark it, only after the user confirms

Ask: "Did you solve it on your own?" Then:

- **Yes** (coded it in Java without help): `mark "<name>" --status Done --revise No`
- **Needed the solution or hints, but can now code it**: `mark ... --status Done --revise Yes`
  (Revise=Yes problems are redone on Sundays, per the sheet's rules)
- **Not finished**: `mark ... --status "In progress"`, so it comes up first next time.

Never mark a problem without the user's answer. If the script says the sheet is
open in Excel, ask them to close it and retry. After marking, show the one-line
`stats` summary. Commit the sheet and any new question files only when the user
asks you to.
