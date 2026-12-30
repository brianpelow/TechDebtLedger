# Security policy

## Reporting a vulnerability

Open a [private security advisory](https://github.com/brianpelow/TechDebtLedger/security/advisories/new) rather than a public issue. Expect a first response within seven days.

## Scope

Reads source files on the local disk and does not run them. The web view has no login, so it listens on localhost by default. `OPENROUTER_API_KEY` is optional. When it is set, prompt text built from the inputs is sent to OpenRouter, a third party.

## Supported versions

Fixes go to the `main` branch. There are no maintained release branches.
