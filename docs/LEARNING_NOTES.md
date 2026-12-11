# Web Application Security — Module 03 Learning Notes

## 1. Web application fundamentals
A web application is software accessed through a browser or HTTP-capable client. Common components are:
- **Client:** browser or mobile app that sends requests and displays responses.
- **Web server:** receives HTTP requests and returns responses.
- **Application logic:** implements business rules and workflows.
- **Database/storage:** stores accounts, transactions and application data.
- **Supporting services:** identity providers, APIs, caches and queues.

A typical flow: the browser sends an HTTP request, the server processes it, may read or update data, and returns an HTTP response.

## 2. HTTP request and response lifecycle
HTTP (Hypertext Transfer Protocol) is an application-layer protocol. A request commonly contains:
- **Method:** GET, POST, PUT, PATCH or DELETE.
- **Path:** resource or endpoint, such as `/profile`.
- **Headers:** metadata such as Host, Accept, Content-Type and Cookie.
- **Body:** optional submitted data, often JSON or form data.

A response commonly contains:
- **Status code:** result such as 200, 302, 400, 401, 403, 404 or 500.
- **Headers:** metadata such as Content-Type, Cache-Control and Set-Cookie.
- **Body:** optional HTML, JSON or other content.

| Code | Meaning |
|---|---|
| 200 | OK — request succeeded |
| 201 | Created |
| 301/302 | Redirect |
| 400 | Bad Request |
| 401 | Unauthorized — authentication required or failed |
| 403 | Forbidden — access denied |
| 404 | Not Found |
| 500 | Internal Server Error |

HTTP is stateless at the protocol level. Applications commonly use cookies and sessions to associate requests with a signed-in user.

## 3. Cookies and sessions
A **cookie** is a small piece of data stored by the browser and sent back to a site according to its scope and attributes. A **session** is application state associated with a user across requests. Often the browser stores a random session identifier in a cookie while the server stores session data.

Important cookie attributes:
- `Secure`: sent only over secure HTTPS connections.
- `HttpOnly`: prevents ordinary JavaScript from reading the cookie.
- `SameSite`: controls when cookies are sent with cross-site requests; helps reduce some CSRF risks.
- `Path` / `Domain`: define where the cookie is sent.
- `Max-Age` / `Expires`: control cookie lifetime.

Security practices: use HTTPS, unpredictable session identifiers, rotate IDs after login or privilege changes, invalidate sessions on logout, set Secure/HttpOnly/appropriate SameSite, and never store passwords in cookies.

## 4. Authentication and authorization
**Authentication** answers “Who are you?” and verifies identity, for example through a password plus MFA.
**Authorization** answers “What may you do?” and checks whether an identity may access a resource or perform an action.

A logged-in user must not automatically be trusted with every record. Enforce authorization on the server for every protected request, including resource ownership checks. Apply least privilege and deny by default.

## 5. OWASP Top 10 — 2021 categories
The following are the widely taught 2021 categories. Check the official OWASP project for the latest edition before citing a version in a formal report.

| Category | Meaning | Key defences |
|---|---|---|
| A01 Broken Access Control | Users act outside intended permissions. | Server-side checks on every request, ownership checks, deny by default, least privilege. |
| A02 Cryptographic Failures | Sensitive data is inadequately protected. | Modern TLS, approved crypto libraries, key management, minimise stored sensitive data. |
| A03 Injection | Untrusted input is interpreted as a command/query. | Parameterized queries, safe APIs, validation, output encoding. |
| A04 Insecure Design | Security controls are missing at design level. | Threat modelling, abuse-case analysis, secure design requirements. |
| A05 Security Misconfiguration | Unsafe defaults, unnecessary features, verbose errors or missing headers. | Secure baselines, patching, remove unused features, configuration review. |
| A06 Vulnerable and Outdated Components | Dependencies contain known flaws or are unsupported. | Inventory, update, monitor advisories, remove unused packages. |
| A07 Identification and Authentication Failures | Weak identity verification or session handling. | MFA, password hashing, rate limits, secure session management. |
| A08 Software and Data Integrity Failures | Code or data is trusted without verifying integrity/origin. | Trusted builds, signed artifacts, dependency verification, protected CI/CD. |
| A09 Security Logging and Monitoring Failures | Events are not recorded or acted upon. | Log security events, protect logs, monitor alerts, never log secrets. |
| A10 SSRF | App fetches a user-influenced URL without sufficient validation. | Allowlist destinations, validate resolved addresses, restrict outbound access. |

A category name or scanner alert is not proof of a vulnerability. Validate evidence in the authorized lab and document limitations.

## 6. Secure coding practices
1. **Input validation:** validate type, length, format and allowed values on the server. Browser validation is not a security boundary.
2. **Injection prevention:** use parameterized queries instead of concatenating user input into SQL.
3. **Output encoding:** encode untrusted data for the correct context; use safe templating and avoid unsafe HTML insertion.
4. **Password security:** use dedicated password-hashing algorithms such as Argon2id, scrypt or bcrypt; never store plaintext passwords.
5. **Authorization:** check role and resource ownership server-side on every protected operation.
6. **Session security:** use HTTPS, secure cookie attributes, session rotation and appropriate expiry.
7. **CSRF protection:** use framework CSRF protection or a well-designed anti-CSRF token pattern for cookie-authenticated state-changing requests.
8. **Security headers:** consider Content-Security-Policy, X-Content-Type-Options, Referrer-Policy and suitable frame protections.
9. **Error handling/logging:** return generic errors; never log passwords, cookies, tokens or private keys.
10. **Dependencies/secrets:** update dependencies, remove unused packages and keep secrets out of source code and Git history.

### SQL injection: unsafe vs safer
Unsafe:
```python
query = "SELECT * FROM users WHERE email = '" + email + "'"
```
Safer:
```python
cursor.execute("SELECT id, email FROM users WHERE email = ?", (email,))
```
Parameterized queries keep data separate from SQL instructions.

## 7. Safe lab and practical workflow
This repository uses OWASP Juice Shop, an intentionally vulnerable training application, bound to `127.0.0.1:3000`.

Start:
```bash
docker compose up -d
docker compose ps
```
Open `http://127.0.0.1:3000`.

Stop:
```bash
docker compose down
```

Use browser Developer Tools → Network to inspect your own local app requests. Inspect method, path, status, headers and response type. Review cookie names and attributes without copying cookie values into reports.

Use Burp Suite Community Edition's built-in browser to visit only `http://127.0.0.1:3000` and review Proxy → HTTP history.

Use OWASP ZAP with exactly `http://127.0.0.1:3000` as the target and a baseline/passive-oriented assessment. Treat alerts as leads, not proof.

## 8. Identify → Test → Fix → Document
- **Identify:** map feature, roles, data, inputs and trust boundaries.
- **Test:** validate a hypothesis using safe, non-destructive checks in the local lab.
- **Fix:** apply a defensive control and retest the same behaviour.
- **Document:** record evidence, impact, remediation, retest result and limitations.

## 9. Report structure
An OWASP analysis should include application overview, architecture/trust boundaries, HTTP observations, category-by-category review, confirmed findings and limitations.

A vulnerability report should include finding ID/title, category, affected feature, scope, preconditions, reproduction steps, redacted evidence, realistic impact, root cause, remediation and retest result.

## 10. Quick revision questions
1. Explain the components of a web application.
2. Describe the HTTP request/response lifecycle.
3. Differentiate GET, POST, PUT, PATCH and DELETE.
4. Explain cookies and sessions.
5. What do Secure, HttpOnly and SameSite cookie attributes do?
6. Differentiate authentication and authorization.
7. Explain the OWASP Top 10 categories.
8. What is SQL injection and how do parameterized queries help?
9. What is broken access control?
10. Explain XSS and output encoding.
11. What is CSRF and how can it be mitigated?
12. Explain secure password storage and session management.
13. What is the Identify → Test → Fix → Document workflow?
14. What details belong in a vulnerability report?
15. Why must active testing stay within an authorized scope?

## Recommended official resources
- OWASP Top 10: https://owasp.org/www-project-top-ten/
- OWASP Juice Shop: https://owasp.org/www-project-juice-shop/
- OWASP ZAP: https://www.zaproxy.org/
- PortSwigger Web Security Academy: https://portswigger.net/web-security
- Flask documentation: https://flask.palletsprojects.com/
- MDN HTTP documentation: https://developer.mozilla.org/en-US/docs/Web/HTTP
