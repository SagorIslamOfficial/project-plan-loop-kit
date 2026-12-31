# Phase N: <name> Implementation Plan

**Goal:** what this phase delivers, in a few bullets.

**Architecture:** apps / folders, where business rules live, what must not import what.

**Tech stack:** what this phase may add.

**Spec:** `docs/specs/design.md`. §n = sections.

## Who builds what

- Who builds which tasks
- Order
- One task at a time
- Shared files (each builder adds only their lines)

## Global Constraints

- modules / permissions
- tenancy
- errors
- audit
- money
- statuses

## Review Focus

Numbered risks later reviews must test.

## Tasks

| # | Task | Who | Needs | Status |
|---|---|---|---|---|
| 1 | … | … | … | Written below / Outline |

Only **Written below** may be built.

### Task 1: <title>

**Needs:** …

**Files:** create / modify / test

**Interfaces:** exact names, URLs, JSON, errors

- [ ] Step 1: failing tests (list every test function and what it asserts)
- [ ] Step 2: implement
- [ ] Step 3: full checks
- [ ] Commit: `feat(<scope>): <message>` (`docs/PROJECT.md`)
- [ ] Branch: `feat/phaseN-task-NN-short-name`
- [ ] Review in a new chat until `No findings.`, then push
