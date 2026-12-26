from flask import (
    Flask, render_template, redirect,
    url_for, flash, jsonify
)
import sqlite3
import requests
from pathlib import Path

app = Flask(__name__)
app.secret_key = "quotebloom-project-key"

BASE_DIR = Path(__file__).resolve().parent
DATABASE = BASE_DIR / "quotes.db"

API_URL = "https://dummyjson.com/quotes/random"


def get_db():
    connection = sqlite3.connect(DATABASE, timeout=10)
    connection.row_factory = sqlite3.Row
    return connection


def init_db():
    with get_db() as connection:
        connection.execute("""
            CREATE TABLE IF NOT EXISTS history (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                quote TEXT NOT NULL,
                author TEXT NOT NULL,
                fetched_at TEXT NOT NULL
                    DEFAULT CURRENT_TIMESTAMP,
                UNIQUE(quote, author)
            )
        """)


def get_history():
    with get_db() as connection:
        return connection.execute("""
            SELECT id, quote, author, fetched_at
            FROM history
            ORDER BY id DESC
            LIMIT 10
        """).fetchall()


def get_total():
    with get_db() as connection:
        result = connection.execute(
            "SELECT COUNT(*) AS total FROM history"
        ).fetchone()

        return result["total"]


@app.route("/")
def index():
    history = get_history()
    current = history[0] if history else None

    return render_template(
        "index.html",
        history=history,
        current=current,
        total=get_total()
    )


@app.route("/generate", methods=["POST"])
def generate():
    try:
        response = requests.get(API_URL, timeout=5)
        response.raise_for_status()

        data = response.json()

        quote = data.get("quote")
        author = data.get("author")

        if not isinstance(quote, str):
            raise ValueError("Invalid quote")

        if not isinstance(author, str):
            raise ValueError("Invalid author")

        quote = quote.strip()
        author = author.strip()

        if not quote or not author:
            raise ValueError("Empty response")

        with get_db() as connection:
            cursor = connection.execute("""
                INSERT INTO history (quote, author)
                VALUES (?, ?)
                ON CONFLICT(quote, author) DO NOTHING
            """, (quote, author))

            if cursor.rowcount == 0:
                flash(
                    "You've already discovered this little gem. "
                    "Let's find another!",
                    "info"
                )
            else:
                flash(
                    "A little inspiration added to your collection!",
                    "success"
                )

    except (requests.RequestException, ValueError):
        flash(
            "The inspiration cloud is taking a little break. "
            "Try again in a moment!",
            "error"
        )

    return redirect(url_for("index"))


init_db()


if __name__ == "__main__":
    app.run(debug=True)