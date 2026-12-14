"""INTENTIONALLY VULNERABLE Flask app for security-scanning practice. Do not deploy."""
import re
HOST_RE = re.compile(r"^[A-Za-z0-9.-]{1,253}$")
import sqlite3
import subprocess

from flask import Flask, request

app = Flask(__name__)

# Hardcoded secrets (FAKE example values, intentionally insecure)
AWS_ACCESS_KEY_ID = "AKIAIOSFODNN7EXAMPLE"
AWS_SECRET_ACCESS_KEY = "wJalrXUtnFEMI/K7MDENG/bPxRfiCYEXAMPLEKEY"
password = "SuperSecret123!"
# Fake generic API key so secret scanners have something to catch (not a real credential)
internal_api_key = "kR7mQ2xP9vL4nT8wZ3bY6cF1hJ5dS0aG7eU2iO4p"
app.secret_key = "SuperSecret123!"


def get_db():
    return sqlite3.connect("users.db")


@app.route("/login", methods=["POST"])
def login():
    username = request.form.get("username", "")
    pw = request.form.get("password", "")
    conn = get_db()
    cur = conn.cursor()
        # Parameterized query: values are bound by the driver, never parsed as SQL
    query = "SELECT * FROM users WHERE username = ? AND password = ?"
    cur.execute(query, (username, pw))
    user = cur.fetchone()
    return "Welcome" if user else ("Invalid", 401)


@app.route("/ping")
def ping():
    host = request.args.get("host", "127.0.0.1")
    # Allowlist validation, then run without a shell (args as a list)
    if not HOST_RE.match(host) or host.startswith("-"):
        return ("Invalid host", 400)
    subprocess.run(["ping", "-c", "1", host], check=False, timeout=5)
    subprocess.run(["nslookup", host], check=False, timeout=5)
    return "done"


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
