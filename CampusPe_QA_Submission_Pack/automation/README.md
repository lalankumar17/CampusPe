# Playwright automation setup

## Prerequisites

- Node.js 20 or later.
- Written permission to use a synthetic pre-production account.
- Stable selectors confirmed with the product team (prefer `data-testid`).

## Setup

For a double-click setup and test run on Windows, open `RUN_AUTOMATION.bat`. It needs Node.js 20+ and internet access. It runs the public smoke test by default; it does not enable authenticated testing.

1. Run `npm install` in this folder.
2. Run `npx playwright install`.
3. Copy `.env.example` to `.env` and add synthetic credentials locally. The suite loads this file automatically.
4. Replace every `TODO` locator in `tests/campuspe.spec.ts` with real, stable selectors.
5. Set `RUN_AUTHORISED_TESTS=true` only after the preceding steps.
6. Run `npm test` and attach the generated `playwright-report` as execution evidence.

The four authenticated scenarios are intentionally skipped until authorisation and stable selectors are supplied. The public smoke scenario can run without credentials. A skipped scenario is not a passing automated result.
