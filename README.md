# Interview Prep Tracker

A simple, git-tracked system for daily interview-prep questions: capture the
question, write your solution, and get a short "ticket" to revisit it later
(spaced repetition).

## Structure

```
questions/           one markdown file per question
  2026-12-17-example-question.md
solutions/            runnable .java files for DSA questions
INDEX.md              auto-sortable table of every question + review status
.claude/commands/     Claude Code slash commands (see below)
```

Every DSA question's markdown has the code inline too, but the matching
file in `solutions/` is the real, compilable version (frontmatter's
`solution:` field links the two) — e.g. `javac solutions/LRUCache.java &&
java -cp solutions LRUCache`.

Each question file looks like:

```markdown
---
date: 2026-12-17
topic: system-design
status: open        # open | solved | reviewing
next_review: 2026-12-20
---

## Question
...

## My solution
...

## Notes for next review
...
```

## Daily workflow (in VS Code, using Claude Code)

Open this folder in VS Code and use the Claude Code extension's terminal
(or the `claude` CLI directly). Two custom commands are set up for you:

- `/add-question` — paste in today's question; Claude creates the file,
  asks you for your attempted solution, and schedules the first review
  (+3 days).
- `/review` — lists every question whose `next_review` date is today or
  earlier, so you can re-solve it from memory and push the date out again.
- `/dsa` (or just ask "give me a DSA question") — picks the next problem
  from `plans/SDE2-DSA-plan.xlsx`, and marks it Done (or In progress, or
  Revise=Yes) in the sheet once you say how it went. `/dsa stats` shows
  progress. The sheet is edited with `scripts/dsa_sheet.py`, which needs the
  local venv: `python3 -m venv .venv && .venv/bin/pip install openpyxl`.

Why do this in VS Code / Claude Code instead of here: this is a real,
git-tracked project folder meant to persist indefinitely — Claude Code in
VS Code (or the terminal) is the right place for ongoing day-to-day use,
since it's wired into your editor and shell. Keep using this chat for
one-off setup or bigger changes to the system itself.

## Manual workflow (no Claude needed)

1. Copy `questions/_template.md` to `questions/YYYY-MM-DD-slug.md`.
2. Fill in the question and your solution.
3. Set `next_review` a few days out.
4. Check `INDEX.md` or `grep -l "next_review: $(date +%Y-%m-%d)" questions/*.md`
   to see what's due.
