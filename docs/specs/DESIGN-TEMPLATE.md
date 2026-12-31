# PROJECT_NAME — Design

Copy this file to `docs/specs/design.md` and fill it. This is the highest spec.
If a plan disagrees with this file, agents stop and ask.

Date:
Repository:

## 1. Intent

What the product is, who uses it, and how they reach it.

## 2. Goals, non-goals, anti-goals

**Goals**
- …

**Non-goals**
- …

**Anti-goals**
- …

## 3. Scope

Modules / areas and what each one includes.

## 4. Users and roles

| Role | Can do |
|---|---|
| … | … |

## 5. Main flows

1. …
2. …

## 6. Architecture

Apps, services, auth, data stores. What must not depend on what.

## 7. Data

Skip if the product has no records.

Shared rules: ids, timestamps, delete policy, tenancy, numbering, audit, statuses, money.

### Record: `Name`

| Field | Type | Rules |
|---|---|---|
| … | … | … |

Constraints:
- …

### Permissions

| Permission | Allows | Roles |
|---|---|---|
| … | … | … |

## 8. UI

Mockups live in `docs/mockups/`. List each screen and its mockup file. Wording and layout come from mockups. If there is no UI, write “none”.

## 9. Notifications and events

## 10. Phases

| Phase | Delivers | Plan file |
|---|---|---|
| 0 | … | `docs/plans/phase-0.md` |

## 11. Testing

What must be tested.

## 12. Release

Owner only.

## 13. Open decisions

Agents stop and ask.
