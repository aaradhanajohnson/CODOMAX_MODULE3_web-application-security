# Local secure-coding demo

Demonstrates parameterized SQLite queries, password hashing, server-side login and role checks, CSRF protection, session clearing and basic security headers.

Run:
```bash
python -m venv .venv
# Windows: .venv\\Scripts\\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
python app.py
```
Open `http://127.0.0.1:5000`.

Demo login: `trainee` / `ChangeThisDemoPassword!`.
After login, `/dashboard` is available. Visiting `/admin` as the trainee should return HTTP 403.

**Limitations:** teaching example only. It uses a demo password, development secret-key fallback, local HTTP and a simple role model. Do not deploy publicly. A real deployment needs managed secrets, HTTPS, secure cookies, stronger account lifecycle controls, rate limiting, logging, dependency review and a full security assessment.
