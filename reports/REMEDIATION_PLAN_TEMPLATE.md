# Remediation Plan

| Finding ID | Root cause | Recommended fix | Priority | Owner | Target date | Retest evidence | Status |
|---|---|---|---|---|---|---|---|
| | | | | | | | |

## Guidance
- Broken access control: centralize server-side authorization and verify ownership.
- Injection: use parameterized queries and safe APIs.
- XSS: use context-aware output encoding and safe templating.
- Authentication/session: hash passwords, use MFA where appropriate, rotate and expire sessions.
- CSRF: use framework-supported CSRF tokens and suitable SameSite settings.
- Misconfiguration: harden defaults, remove unused services and configure headers.
- Vulnerable components: update supported dependencies and monitor advisories.
- Logging: record security events without recording secrets.

## Retest checklist
- [ ] Original reproduction no longer demonstrates the issue.
- [ ] Legitimate functionality still works.
- [ ] Authorization checks cover relevant roles and resources.
- [ ] Tests pass.
- [ ] Evidence is saved and sensitive values are redacted.
- [ ] Residual risks and limitations are documented.
