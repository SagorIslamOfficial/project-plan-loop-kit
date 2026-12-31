# Task queue: PROJECT_NAME

Take the first row that is not done and whose **Start when** is true. Open its prompt. Don't wait for a message unless the owner paused the queue.

Paused: no

| Order | Task | Prompt | Start when |
|---|---|---|---|
| 1 | Task 1: … | phase.md §2 | now |
| 2 | Task 2: … | … | Task 1 merged |

## How each task goes

1. Start the first open row whose Start when is true.
2. Build as the prompt says. Plan tweaks for **this** task go in the same branch, before review, under Plan changes. Ask the owner for design / shared / other people's work.
3. Self-review **before push**: **new** chat, `phase.md` §4. You also run the checklist in `README.md`. Fix every finding (nits too). Repeat with a **new** review chat until `No findings.`
4. Push. PR with the template. Comment each round.
5. If anything changes after the final `No findings.`, review again in a **new** chat before you push again.
6. Checks green → **Create a merge commit** → pull `MAIN_BRANCH` → next row.

One task at a time. Don't start the next until the open PR is merged.

## When stuck

- Plan vs design disagree: question on the PR, continue with the parts it doesn't touch. Don't pick one.
- A test you didn't write fails on `MAIN_BRANCH`: say so on the PR. Don't change that test.
- Never print secrets.
