import sqlite3
from pathlib import Path

from django.contrib.auth.decorators import login_required
from django.shortcuts import render

DB_PATH = Path("/tmp/dekal_lab_sqli_demo.sqlite3")


def _init_demo_db():
    with sqlite3.connect(DB_PATH) as db:
        db.execute("""
            CREATE TABLE IF NOT EXISTS demo_users (
                id INTEGER PRIMARY KEY,
                username TEXT NOT NULL,
                role TEXT NOT NULL
            )
        """)
        count = db.execute("SELECT COUNT(*) FROM demo_users").fetchone()[0]
        if count == 0:
            db.executemany(
                "INSERT INTO demo_users (username, role) VALUES (?, ?)",
                [("alice", "student"), ("bruno", "student"), ("admin_demo", "lab-admin")],
            )


@login_required
def sqli_lab(request):
    _init_demo_db()
    term = request.GET.get("q", "")
    rows = []
    executed_query = ""
    error = ""

    if "q" in request.GET:
        # INTENTIONALLY VULNERABLE: this concatenation is the SQL injection lesson.
        executed_query = (
            "SELECT id, username, role FROM demo_users "
            + "WHERE username LIKE '%" + term + "%'"
        )
        try:
            with sqlite3.connect(DB_PATH) as db:
                rows = db.execute(executed_query).fetchall()
        except sqlite3.Error as exc:
            error = str(exc)

    return render(request, "training/sqli_lab.html", {
        "term": term,
        "rows": rows,
        "executed_query": executed_query,
        "error": error,
    })
