import os
import sqlite3
from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

# This is an intentionally vulnerable SQLi training lab.
# Use only test data. Do not add real users, passwords, or sensitive information.
DATABASE = os.environ.get("DATABASE_PATH", "users.db")


def get_db_connection():
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    conn = get_db_connection()
    conn.execute("""
        CREATE TABLE IF NOT EXISTS lab_users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT NOT NULL UNIQUE,
            password TEXT NOT NULL,
            role TEXT NOT NULL
        )
    """)

    # Harmless demo accounts only. These are not production credentials.
    conn.execute(
        "INSERT OR IGNORE INTO lab_users (username, password, role) VALUES (?, ?, ?)",
        ("student", "student123", "Student")
    )
    conn.execute(
        "INSERT OR IGNORE INTO lab_users (username, password, role) VALUES (?, ?, ?)",
        ("demo", "demo123", "Demo User")
    )
    conn.commit()
    conn.close()


@app.route("/", methods=["GET", "POST"])
def login():
    error = None

    if request.method == "POST":
        username = request.form.get("username", "")
        password = request.form.get("password", "")

        conn = get_db_connection()
        try:
            # INTENTIONALLY VULNERABLE:
            # Directly concatenating user input demonstrates SQL Injection.
            # Keep this isolated to this training database and never reuse in production.
            query = (
                "SELECT id, username, role FROM lab_users "
                f"WHERE username = '{username}' AND password = '{password}'"
            )
            user = conn.execute(query).fetchone()

            if user:
                return render_template(
                    "success.html",
                    username=user["username"],
                    role=user["role"]
                )
            error = "فشل تسجيل الدخول. جرّب بيانات الاختبار أو حمولة SQLi في المختبر."
        except sqlite3.Error:
            # Do not expose database internals in the browser.
            error = "تعذّر تنفيذ الاستعلام. تحقق من صيغة الإدخال وحاول مرة أخرى."
        finally:
            conn.close()

    return render_template("login.html", error=error)


@app.get("/health")
def health():
    return {"status": "ok"}


# Render runs Gunicorn using the Procfile. Initialize the demo DB on startup.
init_db()


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port, debug=False)
