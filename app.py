import sqlite3
from flask import (
    Flask,
    render_template,
    request,
    redirect,
    url_for,
    flash,
    abort,
)

app = Flask(__name__)
app.secret_key = "tutorial-secret-change-me"

DATABASE = "tasks.db"


def get_db():
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    conn = get_db()
    conn.execute(
        """
        CREATE TABLE IF NOT EXISTS tasks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            description TEXT,
            completed INTEGER DEFAULT 0
        )
        """
    )
    conn.commit()
    conn.close()


init_db()


@app.route("/")
def index():
    return ""


@app.route("/add", methods=["POST"])
def add():
    return ""


@app.route("/complete/<int:task_id>", methods=["POST"])
def complete(task_id):
    return ""


@app.route("/edit/<int:task_id>", methods=["GET", "POST"])
def edit(task_id):
    return ""


@app.route("/delete/<int:task_id>", methods=["POST"])
def delete(task_id):
    return ""


if __name__ == "__main__":
    app.run(debug=True, use_reloader=False, port=5050)
