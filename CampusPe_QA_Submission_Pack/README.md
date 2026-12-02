# CampusPe Software Testing Internship - Round 1 QA Pack

**Target:** `https://preprod-5927.campuspe.com/`  
**Prepared:** 2 December 2026  
**Test environment:** Pre-production only

## Important execution note

This pack separates planned coverage from verified findings. The public application shell was reachable on 2 December 2026; however, no authorised test account, API specification, or browser session was available for authenticated/UI execution. Therefore:

- Only the public reachability smoke check is passed. Authenticated, UI, API, and compatibility results remain `Blocked` or `Not Executed`.
- No defects are asserted as product bugs.
- The automation suite is a runnable, selector-ready scaffold; it intentionally skips until authorised credentials and stable selectors are supplied.
- Do not submit this as a completed execution report without running the cases and replacing the placeholders with your own evidence.

## Contents

- `CampusPe_QA_Assignment_Submission.pdf` - submission-ready QA report summarising scope, coverage, evidence, limitations, and recommendations.
- `TEST_PLAN.md` - scope, approach, risks, and entry/exit criteria.
- `TEST_CASES.csv` - functional, negative, boundary, integration, regression, usability, and compatibility coverage.
- `BUG_REPORT_TEMPLATE.md` - reproducible defect format.
- `API_TEST_REPORT.md` - API coverage plan and evidence table.
- `api/` - import-ready Postman collection and environment template for authorised API testing.
- `UI_UX_COMPATIBILITY.md` - review checklist and reporting format.
- `FINAL_QA_SUMMARY.md` - release decision template.
- `EXECUTION_LOG.md` - verified public-surface and automation-project checks.
- `AI_USAGE_DISCLOSURE.md` - transparent statement of AI assistance and evidence boundaries.
- `SUBMISSION_CHECKLIST.md` - upload and evaluator-access checklist.
- `automation/` - Playwright setup and five scenario skeletons.

## What to do before submission

1. Obtain written confirmation of an authorised pre-production account and safe synthetic test data.
2. Execute the smoke tests first, then the remaining cases. Update `Actual Result`, `Status`, and `Evidence` in `TEST_CASES.csv`.
3. For each reproducible issue, create a separate bug report using the template and attach screenshot/video, browser/version, and timestamp.
4. Discover API routes only through the authorised application/API documentation. Populate the API report and collection with real endpoints; do not guess endpoints or probe broadly.
5. Replace the `TODO` locators in the Playwright suite with stable `data-testid` locators where available, run it, and include its HTML report/output.
6. Update `FINAL_QA_SUMMARY.md` with actual metrics and an evidence-based recommendation.

## Safety boundaries followed

Only the named pre-production environment may be tested. Use authorised accounts and synthetic data. Do not submit job applications, run destructive or intrusive security tests, attempt privilege escalation, scan the environment, or generate high request volumes.
