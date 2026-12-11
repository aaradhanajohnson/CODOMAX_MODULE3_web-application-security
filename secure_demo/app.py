"""Local-only Flask secure-coding example. Not production-ready."""
import os, sqlite3
from pathlib import Path
from functools import wraps
from flask import Flask, abort, flash, redirect, render_template_string, request, session, url_for
from flask_wtf.csrf import CSRFProtect
from werkzeug.security import check_password_hash, generate_password_hash

DB = Path(__file__).with_name("demo.sqlite3")
app = Flask(__name__)
app.config.update(
    SECRET_KEY=os.environ.get("FLASK_SECRET_KEY", "local-demo-only-change-me"),
    SESSION_COOKIE_HTTPONLY=True,
    SESSION_COOKIE_SAMESITE="Lax",
    SESSION_COOKIE_SECURE=False,  # Local HTTP demo only; enable HTTPS + True in production.
    PERMANENT_SESSION_LIFETIME=1800,
)
CSRFProtect(app)

def db():
    conn = sqlite3.connect(DB)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    with db() as conn:
        conn.execute("""CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY, username TEXT UNIQUE NOT NULL,
            password_hash TEXT NOT NULL, role TEXT NOT NULL)""")
        if not conn.execute("SELECT id FROM users WHERE username = ?", ("trainee",)).fetchone():
            conn.execute("INSERT INTO users(username,password_hash,role) VALUES(?,?,?)",
                         ("trainee", generate_password_hash("ChangeThisDemoPassword!"), "user"))

def login_required(fn):
    @wraps(fn)
    def wrapped(*args, **kwargs):
        if "user_id" not in session:
            return redirect(url_for("login"))
        return fn(*args, **kwargs)
    return wrapped

def admin_required(fn):
    @wraps(fn)
    @login_required
    def wrapped(*args, **kwargs):
        if session.get("role") != "admin":
            abort(403)
        return fn(*args, **kwargs)
    return wrapped

@app.after_request
def headers(response):
    response.headers["X-Content-Type-Options"] = "nosniff"
    response.headers["Referrer-Policy"] = "strict-origin-when-cross-origin"
    response.headers["Cache-Control"] = "no-store"
    response.headers["Content-Security-Policy"] = "default-src 'self'; style-src 'self' 'unsafe-inline'"
    response.headers["X-Frame-Options"] = "DENY"
    return response

@app.route("/")
def index():
    return '<h1>Local Secure Coding Demo</h1><a href="/login">Login</a>'

@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username, password = request.form.get("username", ""), request.form.get("password", "")
        with db() as conn:
            user = conn.execute(
                "SELECT id,username,password_hash,role FROM users WHERE username = ?", (username,)
            ).fetchone()  # Parameterized SQL query.
        if user and check_password_hash(user["password_hash"], password):
            session.clear()
            session.permanent = True
            session.update(user_id=user["id"], username=user["username"], role=user["role"])
            return redirect(url_for("dashboard"))
        flash("Invalid username or password.")
    return render_template_string("""
      <h1>Login</h1>
      {% for m in get_flashed_messages() %}<p>{{ m }}</p>{% endfor %}
      <form method="post">
        <input type="hidden" name="csrf_token" value="{{ csrf_token() }}">
        <label>Username <input name="username" required></label>
        <label>Password <input name="password" type="password" required></label>
        <button type="submit">Sign in</button>
      </form>
      <p>Local demo: trainee / ChangeThisDemoPassword!</p>
    """)

@app.route("/dashboard")
@login_required
def dashboard():
    return render_template_string("""
      <h1>Dashboard</h1><p>Signed in as {{ username }} ({{ role }}).</p>
      <a href="/admin">Admin page</a>
      <form method="post" action="/logout">
        <input type="hidden" name="csrf_token" value="{{ csrf_token() }}">
        <button>Logout</button>
      </form>
    """, username=session["username"], role=session["role"])

@app.route("/admin")
@admin_required
def admin():
    return "<h1>Admin-only demonstration page</h1>"

@app.route("/logout", methods=["POST"])
@login_required
def logout():
    session.clear()
    return redirect(url_for("index"))

if __name__ == "__main__":
    init_db()
    app.run(host="127.0.0.1", port=5000, debug=False)
