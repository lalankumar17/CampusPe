# Test Plan

## 1. Objective

Validate the CampusPe pre-production web platform for a student/job-seeker journey and the corresponding authorised administrative/recruiter journeys. Focus on correctness, security of normal access controls, reliability, usability, and release readiness.

## 2. Scope

| Area | Coverage |
|---|---|
| Authentication | Registration, login, logout, password reset if exposed, session expiry, validation, and access-control redirects |
| Candidate journey | Profile creation/editing, search/browse, filters, details, saved items, recommendations, and authorised application draft flow only |
| Employer/admin journey | Login, role-gated navigation, candidate/job management features visible to authorised roles, and audit/validation behaviour |
| Integrations | UI to API contracts, error states, persistence after refresh, and email/OTP only if a sandbox is supplied |
| API | Authorised endpoints: authentication, profile, catalog/search, detail, create/update operations, validation, and errors |
| Quality attributes | Responsive layout, keyboard use, labels/focus, browser compatibility, page feedback/loading behaviour, and basic non-destructive security checks |

## 3. Out of scope

Production, real job applications, payment actions, destructive data changes, high-volume/load testing, intrusive vulnerability scanning, and any endpoint or role not explicitly authorised.

## 4. Test approach

1. **Smoke:** reachability, login, primary navigation, core API health, and logout.
2. **Functional:** happy-path, negative, boundary, and state-transition tests in `TEST_CASES.csv`.
3. **Exploratory:** short sessions around validation, interrupted network/loading, navigation history, errors, empty states, and role boundaries.
4. **Integration/regression:** verify persistence and UI/API consistency; rerun impacted smoke and regression cases after defects are fixed.
5. **Automation:** Playwright covers five stable, high-value regression scenarios once selectors/accounts are provided.
6. **API:** execute only documented and authorised requests through Postman or an equivalent client; record request/response evidence with sensitive values redacted.

## 5. Test data

| Data set | Purpose | Constraint |
|---|---|---|
| Candidate A | Valid active candidate | Synthetic account only |
| Candidate B | New/uncompleted profile | Synthetic account only |
| Recruiter/Admin A | Role-authorised review | Only if supplied in writing |
| Invalid inputs | Negative/boundary validation | Non-sensitive, harmless values |

Never include passwords, tokens, mobile numbers, resumes containing personal data, or real applicant data in evidence.

## 6. Environments and compatibility matrix

| Surface | Planned coverage |
|---|---|
| Desktop Chrome (latest stable) | Full smoke and regression |
| Desktop Edge (latest stable) | Smoke + critical path |
| Firefox (latest stable) | Smoke + critical path |
| Android Chrome | Responsive candidate smoke |
| iOS Safari | Responsive candidate smoke, if available |

## 7. Entry and exit criteria

**Entry:** authorised URL is reachable; authorised test accounts and synthetic data are available; supported roles/API documentation are provided; evidence capture is possible.

**Exit:** all critical-path cases executed; no open blocker/critical defect; high-severity defects have an accepted mitigation; automation and API results are attached; known limitations are documented.

## 8. Risks and mitigations

| Risk | Impact | Mitigation |
|---|---|---|
| Missing test accounts/roles | Access-control and end-to-end coverage blocked | Request named synthetic accounts and role matrix |
| Unreachable pre-production environment | All execution blocked | Record timestamp/network error; request availability window |
| No API contract | API testing could become unsafe/guesswork | Request Swagger/Postman collection or endpoint list |
| Unstable selectors | Brittle automation | Prefer `data-testid` attributes and page objects |
| Shared data | False failures/data conflicts | Use unique synthetic prefixes and clean up only when authorised |

## 9. Deliverables

Completed execution sheet, evidence-backed defect reports, Playwright source + report, authorised API results/collection, UI/UX compatibility findings, and final QA summary.
