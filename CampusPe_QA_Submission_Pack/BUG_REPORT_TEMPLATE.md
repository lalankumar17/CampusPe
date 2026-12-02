# Bug Report Template

Create one copy of this template per **reproducible** issue. Do not report expected behaviour, unverified assumptions, or issues seen only once without labelling them as intermittent.

## BUG-XXX - Concise, observable title

| Field | Value |
|---|---|
| Status | New / Open / Retest / Closed |
| Environment | Pre-production URL, browser + version, viewport/device |
| Module | Authentication / Profile / Search / API / Other |
| Severity | Blocker / Critical / High / Medium / Low |
| Priority | P0 / P1 / P2 / P3 |
| Frequency | Always / Intermittent / Once |
| Reporter | Your name |
| Date/time (IST) | YYYY-MM-DD HH:MM |

### Preconditions

- Authorised role/account type:
- Safe synthetic test data:

### Steps to reproduce

1. 
2. 
3. 

### Expected result

State the intended observable outcome.

### Actual result

State exactly what happened; include error message/status only after redacting sensitive values.

### Impact and rationale

Explain affected users and why severity/priority were chosen.

### Evidence

- Screenshot/video: filename or link
- Console/network/API evidence: redacted excerpt
- Related test case ID:

### Suggested next check

Optional: narrow, non-prescriptive troubleshooting lead for the engineering team.

## Severity guide

| Severity | Meaning |
|---|---|
| Blocker | Core testing or primary user journey cannot continue; no viable workaround |
| Critical | Security/data-loss risk or primary flow fails for most users |
| High | Major function fails; workaround is difficult |
| Medium | Noticeable feature/validation/usability failure with workaround |
| Low | Minor visual/content inconsistency with limited impact |
