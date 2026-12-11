# Lab Scope and Setup

**Approved target:** local OWASP Juice Shop container at `http://127.0.0.1:3000`, bound to loopback only.

Start:
```bash
docker compose up -d
docker compose ps
```
Stop:
```bash
docker compose down
```

This is an intentionally vulnerable training application. Keep it local. Do not substitute public IPs, other domains, college/company systems, shared Wi-Fi or third-party applications. Active testing requires explicit written authorization and a defined scope. Use test data and redact sensitive information from screenshots.
