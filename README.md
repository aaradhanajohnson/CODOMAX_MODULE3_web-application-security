# Module 03 — Web Application Security

A practical learning repository covering HTTP, cookies, sessions, authentication, authorization, OWASP Top 10 risks, secure coding and a controlled web security lab.

## Objectives
1. Understand web applications and HTTP request/response lifecycles, cookies, sessions, authentication and authorization.
2. Study OWASP Top 10 risks including injection, broken access control, authentication failures and XSS.
3. Practise secure coding using Identify → Test → Fix → Document in a safe sandbox.
4. Prepare an OWASP analysis, vulnerability report, remediation recommendations and demo walkthrough.

## Repository contents
- `docs/LEARNING_NOTES.md` — complete module notes
- `docs/OWASP_TOP_10.md` — risk categories and defences
- `docs/SECURE_CODING.md` — secure development practices
- `docs/DEMO_WALKTHROUGH.md` — step-by-step demonstration
- `lab/SCOPE_AND_SETUP.md` — lab setup and safety boundaries
- `secure_demo/` — small local Flask secure-coding demonstration
- `reports/` — OWASP analysis, vulnerability and remediation templates
- `evidence/` — folder for your own redacted screenshots

## Start the controlled lab
Requirements: Docker Desktop or Docker Engine with Compose.

```bash
docker compose up -d
docker compose ps
```
Open `http://127.0.0.1:3000`. This launches OWASP Juice Shop, an intentionally vulnerable training app, bound to loopback only.

Stop it:
```bash
docker compose down
```

## Run the secure coding demo
```bash
cd secure_demo
python -m venv .venv
# Windows: .venv\\Scripts\\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
python app.py
```
Open `http://127.0.0.1:5000`. Demo login: `trainee` / `ChangeThisDemoPassword!`.

This small app is for local teaching only, not production use. It uses a demo password and development secret-key fallback. Do not expose it publicly.

## Workflow: Identify → Test → Fix → Document
1. Identify the feature, data flow, trust boundaries and likely risks.
2. Test a hypothesis only inside the authorized local lab.
3. Fix the weakness using an appropriate defensive control.
4. Document evidence, impact, remediation and retest result.

## Safety
Only test the local lab started by this repository, or systems for which you have explicit written authorization and a defined scope. Do not scan public websites, college/company systems, shared networks or third-party applications. Redact cookies, tokens, passwords and personal data from evidence.

## Submission checklist
- [ ] Start and stop the local Juice Shop lab.
- [ ] Review HTTP requests, responses, headers and cookie attributes.
- [ ] Complete the local Burp/ZAP observation exercises.
- [ ] Review the secure coding demo.
- [ ] Complete report templates using actual observations.
- [ ] Add redacted screenshots to `evidence/`.
- [ ] Present remediation recommendations and retest results.

This is an educational project, not a certification or professional penetration-test report. Tool alerts require validation.
