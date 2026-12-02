# Final QA Summary - Draft

## Current decision

**No release recommendation can be made yet.** The public application shell is reachable, but no authorised account/API material or interactive browser session was available for functional execution.

## Completion snapshot

| Metric | Current value |
|---|---:|
| Planned test cases | 31 |
| Passed | 1 |
| Failed | 0 |
| Blocked | 4 |
| Not executed | 26 |
| Confirmed defects | 0 |
| Automated scenarios executed | 0 of 5 |
| API operations executed | 0 of 5 |

## Blocking limitations

1. No authorised candidate/recruiter/admin accounts or role matrix were available.
2. No API specification or approved collection/credentials were available.
3. No interactive browser session was available for visual/responsive execution or evidence capture.

## Recommendations before retest

1. Provide a test-account matrix and synthetic data guidelines.
2. Provide documented authorised API routes (Swagger/Postman collection preferred).
3. Add stable `data-testid` selectors to critical UI controls to make regression automation reliable.
4. Run smoke tests after access is restored, then prioritise authentication, profile persistence, search/filter/detail, role boundaries, and any approved draft application flow.

## Update before submitting

Replace this draft with actual counts, linked evidence, confirmed defects, re-test results, and a risk-based Go / Go with known issues / No-Go recommendation.
