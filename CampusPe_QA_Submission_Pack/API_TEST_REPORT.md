# API Test Report

## Execution status

**Blocked:** no authorised API specification, collection, credentials, or reachable target was available at preparation time. No endpoints were guessed or probed.

## Authorised coverage to execute

| ID | Endpoint / operation | Checks | Expected evidence | Status |
|---|---|---|---|---|
| API-001 | Documented authentication operation | success response, invalid credentials, required fields, token/cookie handling | Redacted request/response and status code | Blocked |
| API-002 | Documented profile read/update operation | schema, required fields, validation, persisted value | Redacted before/after response + UI comparison | Blocked |
| API-003 | Documented search/catalog operation | query/filter validation, pagination if specified, empty state consistency | Redacted response + matching UI screenshot | Blocked |
| API-004 | Documented protected operation | missing/invalid token produces safe 401/403 | Redacted response/status | Blocked |
| API-005 | Documented invalid-payload operation | consistent 4xx, actionable errors, no stack trace | Redacted response/status | Blocked |

## Per-request recording template

| Field | Record |
|---|---|
| Request ID | API-XXX |
| Method and authorised route | |
| Preconditions | |
| Sanitised request body/parameters | |
| Actual status | |
| Response schema/result | |
| Pass/Fail/Blocked | |
| Evidence file | |

## Rules

- Use only routes provided through CampusPe documentation, an approved Postman collection, or the authorised application workflow.
- Redact bearer tokens, cookies, passwords, email addresses, phone numbers, and user identifiers from exported evidence.
- Do not enumerate endpoints, fuzz inputs, or use automated scanners.
- Reconcile a sample of successful UI writes/reads against the authorised API to validate data consistency.
