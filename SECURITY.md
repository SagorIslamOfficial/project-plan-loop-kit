# Security policy: PROJECT_NAME

## Report a vulnerability

Do **not** open a public GitHub issue, pull request, or discussion for a security problem.

Send a private report to the owner:

- Contact: OWNER_CONTACT
- Include: what you found, how to reproduce, impact, and any proof that does not dump secrets or personal data

The owner confirms receipt, decides the fix, and tells you when it is safe to talk about it in public.

## What counts

- Auth bypass, privilege gain, tenant / user data leak
- Secret in git, logs, or the client
- Injection, unsafe upload, or remote code execution
- Dependency with a known exploit that this project ships

## What builders and agents must do

- Never commit `.env`, keys, or tokens
- Never log tokens or auth headers
- Never paste secrets into chat
- Fix security bugs on a `hotfix/…` or `fix/…` branch after the owner says go

## Supported versions

Only `MAIN_BRANCH` and the current production release. Older tags get a fix only if the owner says so.
