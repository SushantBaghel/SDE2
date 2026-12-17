---
description: Show interview-prep questions due for review today (or earlier)
---

Look through every file in `questions/` (skip `_template.md`) and read each
one's frontmatter.

1. List every question whose `next_review` date is today or earlier, showing:
   the question text, its topic, and a link to the file.
2. For each one, ask the user to try answering it from memory first, then
   open the file together to compare against their past solution/notes.
3. After they review a question, update that file: bump `next_review`
   forward (roughly double the previous gap — 3 days -> 7 -> 14 -> 30, etc.),
   add anything new to `## Notes for next review`, and set `status: reviewing`
   or `status: solved` based on how it went.
4. Update the matching row in `INDEX.md` to match.

If nothing is due today, say so plainly and don't invent work to do.
