# Demo Walkthrough — Identify → Test → Fix → Document

1. **Introduce scope:** explain that all testing is limited to the local Juice Shop training target.
2. **Start lab:** run `docker compose up -d`, confirm with `docker compose ps`, open `http://127.0.0.1:3000`.
3. **Inspect HTTP:** browser Developer Tools → Network; reload and show a request method, path, status and response headers.
4. **Inspect cookies:** show cookie attributes only. Do not reveal cookie values.
5. **Burp observation:** use Burp's built-in browser to visit only the local target and review Proxy → HTTP history.
6. **ZAP observation:** use a baseline/passive-oriented assessment with exactly `http://127.0.0.1:3000`; explain that alerts need validation.
7. **Secure code demo:** run the Flask app, sign in as the trainee account and show that the trainee role is denied access to `/admin`.
8. **Report:** explain one actual observation, its evidence, realistic impact, recommended fix and retest.
9. **Close lab:** run `docker compose down`.

Do not claim a vulnerability unless your own evidence supports it. Do not test third-party systems.
