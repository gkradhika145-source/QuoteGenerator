
from flask import Flask, render_template, jsonify
import sqlite3
import requests
from datetime import datetime

app = Flask(__name__)

DATABASE = "quotes.db"
API_URL = "https://dummyjson.com/quotes/random"
def get_db_connection():
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    conn = get_db_connection()
    conn.execute("""
        CREATE TABLE IF NOT EXISTS history (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            quote TEXT NOT NULL UNIQUE,
            author TEXT NOT NULL,
            fetched_at TEXT NOT NULL
        )
    """)
    conn.commit()
    conn.close()


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/new-quote", methods=["GET"])
def new_quote():
    try:
        response = requests.get(API_URL, timeout=5)
        response.raise_for_status()

        data = response.json()
        quote = data["quote"]
        author = data["author"]

        conn = get_db_connection()

        cursor = conn.execute("""
            INSERT OR IGNORE INTO history
            (quote, author, fetched_at)
            VALUES (?, ?, ?)
        """, (quote, author, datetime.now().strftime("%Y-%m-%d %H:%M:%S")))

        conn.commit()

        saved = cursor.rowcount == 1
        conn.close()

        return jsonify({
            "success": True,
            "quote": quote,
            "author": author,
            "saved": saved
        })

    except (requests.RequestException, ValueError, KeyError):
        return jsonify({
            "success": False,
            "message": "Sorry! We couldn't fetch a quote. Please try again."
        }), 200


@app.route("/history", methods=["GET"])
def get_history():
    conn = get_db_connection()
    history = conn.execute("""
        SELECT quote, author, fetched_at
        FROM history
        ORDER BY id DESC
        LIMIT 10
    """).fetchall()
    conn.close()

    return jsonify([dict(row) for row in history])


if __name__ == "__main__":
    init_db()
    app.run(debug=True)
