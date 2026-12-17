---
description: Add a new interview-prep question with a solution and a scheduled review ticket
argument-hint: [question text or topic]
---

The user wants to log a new interview-prep question: $ARGUMENTS

Do this:

1. If the question text wasn't given in the arguments, ask the user for it now.
2. Figure out if this is a DSA/coding question or a behavioral/general one.
3. Pick a short kebab-case slug from the question, and create
   `questions/YYYY-MM-DD-slug.md` (today's date), `next_review` set to
   3 days from today:
   - DSA question: use the structure in `questions/_template-dsa.md`
     (`## Question`, `## Brute force`, `## Optimized`, `## Pattern /
     technique`, `## Notes for next review`). Fill in brute force and
     optimized approaches yourself with time/space complexity and Java
     code (the user is a Java backend dev prepping for SDE-2), and note
     which product-based companies commonly ask it, via the `companies`
     frontmatter field and a short mention in the body.
   - Anything else (behavioral, system design, etc.): use
     `questions/_template.md` (`## Question`, `## My solution`,
     `## Notes for next review`).
4. Put the question text under `## Question`.
5. For non-DSA questions, ask the user for their attempted solution/answer
   and write it under `## My solution`. If they want to skip this for now,
   leave it blank and keep `status: open`. For DSA questions you've already
   written the solution yourself in step 3, so just confirm it with the
   user instead.
5. Add a row for this question to the table in `INDEX.md`.
6. Confirm what was created and the next review date — nothing else.

Do not invent an answer on the user's behalf; the solution should come from
them, since the point is their own interview prep.
