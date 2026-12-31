# project-plan-loop-kit

Copy this kit into any repo. Fill the blanks. Keep the loop.

Owner and builder both start here. Agents follow `AGENTS.md`.

## Files

| File | Job |
|---|---|
| `README.md` | this guide |
| `AGENTS.md` | law for every agent |
| `CONTRIBUTING.md` | GitHub Contributing tab |
| `docs/PROJECT.md` | names, stack, setup, git, checks |
| `docs/specs/DESIGN-TEMPLATE.md` | copy to `design.md` |
| `docs/specs/DECISIONS.md` | owner decisions |
| `docs/plans/PLAN-TEMPLATE.md` | copy to `phase-N.md` |
| `docs/prompts/phase.md` | prompts to paste |
| `docs/prompts/queue.md` | what to do next |
| `docs/handover-template.md` | end of a phase |
| `.github/pull_request_template.md` | every PR |
| `scripts/fill-placeholders.py` | fill names once |
| `SECURITY.md` / `CHANGELOG.md` / `LICENSE` | public repo files |

## Owner: new project (once)

1. Create the repo. Default branch = `MAIN_BRANCH` (usually `main`).
2. Copy this kit into the repo root. Keep paths.
3. From the repo root, edit the six values and run:

```bash
python scripts/fill-placeholders.py --project-name "My App" --repo-slug "OWNER/my-app" --main-branch main --local-url "http://localhost:3000" --owner-github "YOUR_GITHUB" --owner-contact "you@example.com"
```

Windows: use `py` instead of `python`. Then fill CHECK_COMMANDS and the setup blanks in `docs/PROJECT.md` by hand.

4. Fill the rest of `docs/PROJECT.md`: stack, extra rules, CI on/off, who may merge.
5. GitHub: allow merge commits; turn off squash and rebase; default button **Create a merge commit**; do not enable Require linear history. Protect `MAIN_BRANCH` with a required PR. Create labels: `bug`, `triage`, `plan-change`. Confirm `.github/CODEOWNERS` has your username.
6. Copy `docs/specs/DESIGN-TEMPLATE.md` → `docs/specs/design.md`. Fill every section, including data if the product has records.
7. Put mockups in `docs/mockups/` if the product has UI.
8. Copy `docs/plans/PLAN-TEMPLATE.md` → `docs/plans/phase-0.md`. Write **Task 1 in full**. Later tasks may stay Outline until you assign them.
9. Fill `docs/prompts/queue.md`.
10. CI off, or add `.github/workflows/ci.yml` that runs CHECK_COMMANDS. Say which in `docs/PROJECT.md`.
11. Commit on `docs/phase0-kit`: `docs: add project kit and phase 0 plan`. Review. **Create a merge commit**.
12. Give builders repo access and this README.

## Owner: run the work

- Start a phase only after the previous phase’s last task is merged, unless you allow an exception in writing.
- Assign only tasks **written in full**. Needs must already be merged. One builder, one task, one checkout.
- Answer plan vs design conflicts. Approve or refuse new deps, data-model changes, shared files, someone else’s task.
- Triage issues: bug → `fix/…`; plan change → update design/plan first; docs → `docs/…`.
- Merge only when the PR has the template, every review round, final `No findings.`, true ticks, and green checks (or **Local checks (CI off)**). Then **Create a merge commit**.
- After a merge, add a CHANGELOG line under Unreleased if users will notice it.
- End of phase: copy `docs/handover-template.md`, walk the real stack, mark Passed only if you checked. Release is owner only.
- Pause: set queue **Paused: yes** and say who takes the rest.
- Never ask an agent to deploy, force-push `MAIN_BRANCH`, skip review, change the data model without your OK, print secrets, or open a public security issue.

## Builder: one task

1. Clone, install, run, and pass CHECK_COMMANDS (`docs/PROJECT.md`).
2. Read `AGENTS.md`, `docs/PROJECT.md`, `docs/specs/design.md`, `docs/specs/DECISIONS.md`, the current plan, and mockups if the task has UI.
3. Take the first queue row whose **Start when** is true.
4. `git switch MAIN_BRANCH && git pull`. **New** chat. Orientation once per phase: `docs/prompts/phase.md` §1.
5. Paste `docs/prompts/phase.md` §2. Watch: branch, tests first, tests fail. If code appears before tests, stop the agent.
6. Agent commits only. You review **before** push:
   - **New** chat: §4 review prompt
   - You: checklist below
   - Implementing chat: §3 fix prompt
   - New review chat until the reply is exactly `No findings.` and you have none either
7. Push. Open the PR with the template. Paste every review round.
8. If the owner reviews, treat that list like any findings, fix, review again, push.
9. Checks green. Merge with **Create a merge commit**. `git branch -d` the old branch. Next row.

One task at a time. Review chat never writes code. Build chat never reviews itself.

## Review checklist

- [ ] Tests are real. Every planned test exists and asserts what the plan says. You ran the suite.
- [ ] Names match the plan.
- [ ] Isolation / auth checks exist if this project has them.
- [ ] No secrets in code, tests, logs, or commits.
- [ ] UI matches the mockup.
- [ ] Nothing extra.
- [ ] Deviations explained on the PR.

## Git (short)

- Branch: `<type>/phaseN-task-NN-short-name` — normal task `feat/phase1-task-01-sign-in`
- Commit: `<type>(scope): short description` — `feat(auth): add company sign-in`
- Types: `feat` `fix` `docs` `ref` `remove` `test` `perf` `chore` `ci` `build` `style` `revert` `hotfix` `release`
- Full rules live in `docs/PROJECT.md`

## First week

- [ ] Placeholders replaced; PROJECT.md and setup filled
- [ ] GitHub merge commits on; labels created
- [ ] Design written; Task 1 written in full; queue has Task 1
- [ ] Builder can run the app and the checks
- [ ] First PR used review-before-push and a merge commit
