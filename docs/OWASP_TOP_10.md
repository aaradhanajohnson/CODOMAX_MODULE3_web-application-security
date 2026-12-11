# OWASP Top 10 — 2021 Quick Reference

The OWASP Top 10 is an awareness document for important web application security risks. These are the widely taught 2021 categories; verify the latest edition with OWASP before formal citation.

1. **A01 Broken Access Control:** users access or modify resources outside their permissions. Defend with server-side authorization, ownership checks and least privilege.
2. **A02 Cryptographic Failures:** sensitive data is not adequately protected. Use modern TLS, approved cryptography and sound key management.
3. **A03 Injection:** untrusted data changes the meaning of a query or command. Use parameterized queries and safe APIs.
4. **A04 Insecure Design:** security requirements and controls are missing in design. Use threat modelling and abuse-case analysis.
5. **A05 Security Misconfiguration:** unsafe defaults, verbose errors or missing controls. Harden configuration and remove unused features.
6. **A06 Vulnerable and Outdated Components:** dependencies contain known flaws or are unsupported. Inventory and update dependencies.
7. **A07 Identification and Authentication Failures:** weak identity verification or session handling. Use MFA, password hashing and secure sessions.
8. **A08 Software and Data Integrity Failures:** code/data is trusted without verifying origin or integrity. Protect build pipelines and verify artifacts.
9. **A09 Security Logging and Monitoring Failures:** security events are not captured or acted on. Protect logs and monitor alerts.
10. **A10 SSRF:** server fetches user-influenced URLs without adequate validation. Allowlist destinations and restrict outbound access.

A scanner alert is a lead, not proof. Validate it safely and record evidence and limitations.
