# Secure Coding Checklist

- Validate type, length, format and allowed values on the server.
- Use parameterized SQL queries; never concatenate untrusted input into SQL.
- Encode output for its HTML, attribute, JavaScript or URL context.
- Store passwords with dedicated password-hashing algorithms such as Argon2id, scrypt or bcrypt.
- Enforce authorization server-side on every protected request; check ownership as well as role.
- Deny by default and apply least privilege.
- Use HTTPS and Secure, HttpOnly and appropriate SameSite cookie attributes.
- Rotate session IDs after login/privilege changes and invalidate sessions at logout.
- Use framework CSRF protection for cookie-authenticated state-changing requests.
- Configure security headers and test Content Security Policy before deployment.
- Return generic errors; never log passwords, tokens, cookies or private keys.
- Keep dependencies updated and secrets out of source control.
- Test security controls and retest after fixes.
