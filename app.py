import sqlite3
from flask import Flask, render_template, request

app = Flask(__name__)

# تهيئة قاعدة البيانات وإضافة مستخدم تجريبي
def init_db():
    conn = sqlite3.connect("users.db")
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT NOT NULL,
            password TEXT NOT NULL,
            role TEXT NOT NULL
        )
    """)
    cursor.execute("SELECT COUNT(*) FROM users")
    if cursor.fetchone()[0] == 0:
        cursor.execute(
            "INSERT INTO users (username, password, role) VALUES (?, ?, ?)",
            ("admin", "SuperSecret123", "Administrator"),
        )
        cursor.execute(
            "INSERT INTO users (username, password, role) VALUES (?, ?, ?)",
            ("guest", "guest123", "User"),
        )
    conn.commit()
    conn.close()

@app.route("/", methods=["GET", "POST"])
def login():
    message = ""
    executed_query = ""
    user_data = None

    if request.method == "POST":
        username = request.form.get("username", "")
        password = request.form.get("password", "")

        conn = sqlite3.connect("users.db")
        cursor = conn.cursor()

        # استعلام غير آمن (دمج مباشر للنصوص) لغرض المختبر التعليمي
        query = f"SELECT id, username, role FROM users WHERE username = '{username}' AND password = '{password}'"
        executed_query = query

        try:
            cursor.execute(query)
            user_data = cursor.fetchone()
            if user_data:
                message = f"تم تسجيل الدخول بنجاح! مرحبًا {user_data[1]} (الصلاحية: {user_data[2]})"
            else:
                message = "فشل تسجيل الدخول: اسم المستخدم أو كلمة المرور غير صحيحة."
        except sqlite3.Error as e:
            # إظهار أخطاء SQL لتسهيل اختبار Error-Based SQLi
            message = f"خطأ في قاعدة البيانات: {e}"
        finally:
            conn.close()

    return render_template(
        "login.html",
        message=message,
        executed_query=executed_query,
        user_data=user_data,
    )

import os

if __name__ == "__main__":
    init_db()
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)