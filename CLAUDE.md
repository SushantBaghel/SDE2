# Interview prep repo

The user is a Java backend developer preparing for SDE2 interviews at product companies.

## DSA questions come from the plan sheet

`plans/SDE2-DSA-plan.xlsx` is the user's DSA plan and the single source of truth
for DSA practice (the Plan tab first, then the Additions tab). Whenever the user asks for a DSA, coding or LeetCode question
in any wording ("give me a DSA question", "next question", "a graph problem",
"today's problems"), follow `.claude/commands/dsa.md`: pick the problem from the
sheet, present it with all its details, and update its row only after the user
confirms how it went. Read and write the sheet only through
`scripts/dsa_sheet.py`, so its tables, dropdowns and formulas stay intact.

The copy in `plans/` is the one to edit. A copy in ~/Downloads is out of date.
