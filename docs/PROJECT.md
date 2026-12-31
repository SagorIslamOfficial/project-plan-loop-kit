# PROJECT_NAME — project card

Fill this once. Agents read it after `AGENTS.md`.

## Identity

- Product: PROJECT_NAME
- One line: …
- Repo: REPO_SLUG
- Default branch: MAIN_BRANCH
- Local URL: LOCAL_URL
- Owner GitHub: OWNER_GITHUB
- Security contact: OWNER_CONTACT
- Production: owner-only. Agents never deploy.
- Who may merge: owner / builder self-merge

## Stack

- Backend: …
- Web: …
- Mobile: none / …
- DB / other: …

## Local setup

Need: Git, (runtime), (database), `.env` from the owner. Never commit `.env`.

```bash
git clone https://github.com/REPO_SLUG.git
cd REPO_SLUG
git switch MAIN_BRANCH && git pull
# install
# copy .env.example to .env
# run
```

Open `LOCAL_URL`. Then run CHECK_COMMANDS.

| If this fails | Do this |
|---|---|
| … | … |

## Authority (highest first)

1. `docs/specs/design.md`
2. `docs/specs/DECISIONS.md`
3. current plan in `docs/plans/`
4. `docs/mockups/` if the task has UI
5. this card and `AGENTS.md`

Plan vs design disagree: **stop and ask**.

## Project rules

Add only rules that are true here. Examples: tenancy, auth path, UI kit, money format. Always: no secrets in git, logs, or chat.

## Checks

```bash
# CHECK_COMMANDS
```

## Git

Branch: `<type>/phaseN-task-NN-short-name`  
Commit: `<type>(scope): short description`  
PR title: same as a commit  
Merge: **Create a merge commit**  
Review until `No findings.` **before** push.

| Type | Use for |
|---|---|
| `feat` | new feature or task |
| `fix` | bug fix |
| `docs` | docs / plan only |
| `ref` | structure change, same behaviour |
| `remove` | delete unused code or features |
| `test` `perf` `chore` `ci` `build` `style` `revert` | tests, speed, tooling, CI, build, format, undo |
| `hotfix` `release` | owner production fix / release prep |

Rules: lowercase and hyphens; one task = one branch from up-to-date `MAIN_BRANCH`; never commit on `MAIN_BRANCH` or `production`; review fixes are new `fix(scope): …` commits; do not rewrite pushed history; do not force-push `MAIN_BRANCH`.

After merge: `git switch MAIN_BRANCH && git pull && git branch -d <branch>`

GitHub once: allow merge commits; turn off squash and rebase; do not require linear history.

## Who builds what

| Who | Work |
|---|---|
| Developer | … |

## CI

- On: add `.github/workflows/ci.yml` that runs CHECK_COMMANDS. Merge only when CI is green.
- Off: run CHECK_COMMANDS locally, paste counts in **Local checks (CI off)**. If `MAIN_BRANCH` moved, run again.

## Words

| Term | Meaning |
|---|---|
| Task | one plan item, one branch, one PR |
| No findings. | exact success line from the review prompt |
| Merge commit | GitHub **Create a merge commit** |
