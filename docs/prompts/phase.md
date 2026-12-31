# Agent prompts (any phase)

Copy a block into a **new** chat. One chat per task. One task at a time.

Replace `N`, the branch name, the plan path, and the spec path.

Build only tasks written **in full** in the plan.

Git names: `docs/PROJECT.md`.

---

## 1. First chat of a phase: orientation

```
Read AGENTS.md, README.md, docs/PROJECT.md, docs/specs/design.md, docs/specs/DECISIONS.md, the current plan in docs/plans/, and docs/mockups/ if it exists. Don't write any code yet.

Reply with:
1. In 5 lines, what this phase delivers.
2. For each task written in full: one line on what it produces, and which earlier tasks it depends on.
3. Anything in the plan that is unclear, contradictory, or that you think is wrong. Quote the line.
```

Send any questions from step 3 to the owner before starting the first task.

---

## 2. Task prompt (every task)

```
Implement Task N of docs/plans/<phase-plan>.md.

Follow AGENTS.md exactly. In particular:
- Read the whole of Task N, its Interfaces block, and the plan's Global Constraints and Review Focus before you start.
  Read the spec sections the task refers to.
- Create branch <type>/phaseN-task-NN-<short-name> from an up-to-date MAIN_BRANCH (docs/PROJECT.md). Use feat for a normal task.
- Test first: write the tests listed in the task, run them, and show me they fail for the right reason. Then write the code until they pass. Never skip, weaken or delete a test.
  Where the plan shows a test as "...", write its full body with explicit asserts for what its comment says.
- Use the exact names, paths, signatures, URLs, JSON shapes, error codes and wording from the plan.
- Look at the mockups named in the task for any UI work. Add components with the project's UI CLI.
- Add only the dependencies the plan names.
- Run the full checks for every part you touched (docs/PROJECT.md).
- Commit with a Conventional Commit (docs/PROJECT.md): <type>(scope): description. If the plan names a message, keep that text and add the type prefix. Don't push.

When done, stop and report:
1. Files changed
2. Test output (passed/failed counts for the full suite)
3. Every deviation from the plan, and why
4. Anything you couldn't verify, and how I can check it by hand
```

---

## 3. Fix prompt (after review, in the implementing chat)

```
Code review findings for Task N (from the review agent and from me). Fix each one.
If you think a finding is wrong, don't skip it silently: say why, and I'll decide.
Re-run the full checks, add a commit (don't rewrite pushed history),
and report again in the same format, plus a line per finding: fixed / disputed (why).
Use a fix commit: fix(<scope>): <what you fixed>
- <finding 1: file:line, what's wrong, what's expected>
- <finding 2>
```

---

## 4. Code review prompt (required before every merge)

Run this in a **new** chat, never the one that wrote the code. Repeat after every round of fixes until it reports no findings.

```
Review the diff of branch <type>/phaseN-task-NN-<short-name> against MAIN_BRANCH as a strict senior reviewer.
Read AGENTS.md, docs/PROJECT.md, Task N of docs/plans/<phase-plan>.md, and the spec sections it refers to. Check, and report as a list with file:line:
- tests the plan lists that are missing, skipped or weaker than specified
- names, fields, URLs, JSON fields, error codes or signatures that differ from the plan or the spec
- any query that could return another tenant's / user's data, or that trusts an id from the request that must come from the session
- endpoints without auth, module, or permission checks
- uniqueness or limits enforced only in application code where the plan asks for a database constraint, and races that answer 500
- anything that bypasses the project's required write path (e.g. stock only through the ledger)
- secrets, tokens or file paths that could be logged or committed
- UI that doesn't follow the mockups' layout and wording, or hand-written look-alikes of the UI kit
- anything added that the task didn't ask for
- missing tests for the plan's Review Focus items that belong to this task
- branch name, commit messages, or PR title that break docs/PROJECT.md
- bugs: wrong logic, unhandled errors, race conditions, broken edge cases
For each finding give: file:line, severity (blocker / should-fix / nit), what's wrong, what's expected.
If there are no findings, reply exactly: "No findings."
Don't change code. Only report.
```

Drop any review bullet that does not apply to this project (edit this file once per repo).
