# AGENTS.md: PROJECT_NAME

Read this file before you change anything. Humans follow `README.md`. Project details: `docs/PROJECT.md`.

## Authority (highest first)

1. `docs/specs/design.md` — what gets built
2. `docs/specs/DECISIONS.md` — owner decisions; do not reopen them
3. current plan in `docs/plans/` — build only tasks written **in full**
4. `docs/mockups/` — layout and wording
5. `docs/PROJECT.md` — stack, checks, git, extra rules

Plan vs design disagree: **stop and ask**.

## Task

1. One task at a time, in queue order. Read the whole task, Interfaces, Global Constraints, and Review Focus.
2. Branch from up-to-date `MAIN_BRANCH`: `<type>/phaseN-task-NN-short-name`. Normal tasks use `feat/…`. Rules: `docs/PROJECT.md`.
3. Test first. Write the listed tests, run them, confirm they fail for the right reason. Then code until they pass. Never skip, weaken, or delete a test.
4. Use the exact names, paths, signatures, URLs, JSON, error codes, and copy the plan gives.
5. Run CHECK_COMMANDS. All must pass.
6. Commit `<type>(scope): description`. Then **stop** and report: files changed, test output, deviations, anything unverified. Do not push.
7. Do not start the next task until review ends with `No findings.` and this task is merged.

## Review (required before every merge)

1. A **new** chat runs `docs/prompts/phase.md` §4. It reports. It does not change code.
2. The builder runs the checklist in `README.md`.
3. The implementing chat fixes findings with §3. Repeat until a review says exactly: `No findings.`
4. Push only after that. PR shows every review round, test output, and green checks. Merge with **Create a merge commit**.

Own-task plan changes go in the same PR under **Plan changes**. Design, shared pieces, or someone else’s task need the owner’s OK first.

Reviewing agent: be strict. `file:line`, what’s wrong, what’s expected. No praise. No code changes.

## Always

- Never commit or print secrets.
- Never open a public issue for a vulnerability. Follow `SECURITY.md`.
- Never push to production, force-push `MAIN_BRANCH`, or rewrite merged history.
- Add only dependencies the plan names.
- Commit migrations with the model change. Never edit a migration already on `MAIN_BRANCH`.
- Use the project UI kit. Match mockup wording.
- Add only what the task asks for.
- Owner only: deploy.
