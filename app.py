import os
import time

import psycopg
from psycopg.rows import dict_row
from flask import Flask, jsonify, request, render_template

app = Flask(__name__)
DATABASE_URL = os.environ["DATABASE_URL"]


def get_connection():
    return psycopg.connect(
        DATABASE_URL,
        row_factory=dict_row,
        connect_timeout=3
    )


def init_db():
    for attempt in range(1, 11):
        try:
            with get_connection() as conn:
                conn.execute("""
                    CREATE TABLE IF NOT EXISTS notes (
                        id SERIAL PRIMARY KEY,
                        title TEXT NOT NULL,
                        content TEXT NOT NULL DEFAULT ''
                    )
                """)
            print("Database initialized", flush=True)
            return
        except psycopg.OperationalError:
            print(f"Database connection attempt {attempt} failed",
                  flush=True)
            if attempt == 10:
                raise
            time.sleep(3)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/health")
def health():
    return jsonify({"status": "ok"})


@app.route("/notes", methods=["GET"])
def get_notes():
    with get_connection() as conn:
        notes = conn.execute(
            "SELECT id, title, content FROM notes ORDER BY id"
        ).fetchall()
    return jsonify({"notes": notes, "total": len(notes)})


@app.route("/notes", methods=["POST"])
def create_note():
    data = request.get_json(silent=True)
    if not isinstance(data, dict):
        return jsonify({"error": "JSON object required"}), 400

    title = data.get("title")
    content = data.get("content", "")

    if not isinstance(title, str) or not title.strip():
        return jsonify({"error": "Title is required"}), 400
    if not isinstance(content, str):
        return jsonify({"error": "Content must be text"}), 400

    with get_connection() as conn:
        note = conn.execute(
            """INSERT INTO notes (title, content)
               VALUES (%s, %s)
               RETURNING id, title, content""",
            (title.strip(), content)
        ).fetchone()
    return jsonify(note), 201


init_db()

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000)