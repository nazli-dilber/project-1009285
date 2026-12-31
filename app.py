from flask import Flask, render_template, request, session, redirect
from werkzeug.security import generate_password_hash, check_password_hash
import secrets
import os
from helpers import sort_by_count, login_required, get_db_connection, is_valid_mood

app = Flask(__name__)
app.secret_key = secrets.token_hex()

# create the database on the first run
if not os.path.exists("mood.db"):
    db = get_db_connection()
    with open("schema.sql") as file:
        db.executescript(file.read())
    db.close()


@app.route("/")
@login_required
def index():
    db = get_db_connection()
    entries = db.execute("SELECT entries.date, moods.name, entries.note, entries.id FROM entries JOIN moods ON entries.mood_id = moods.id WHERE entries.user_id = ?", (session["user_id"],)).fetchall()
    db.close()

    return render_template("index.html", entries=entries)


@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        username = request.form.get("username")
        password = request.form.get("password")
        confirmation = request.form.get("confirmation")

        if not username:
            return "Username is required."
        if not password:
            return "Password is required."

        if password != confirmation:
            return "Passwords do not match."
        password_hash = generate_password_hash(password)

        db = get_db_connection()
        existing_user = db.execute("SELECT * FROM users WHERE username = ?", (username,)).fetchone()
        if existing_user:
            return "Username already exists."
        db.execute("INSERT INTO users (username, hash) VALUES (?, ?)", (username, password_hash))
        db.commit()
        db.close()

        return "Hello " + username + "! You have successfully registered."
    return render_template("register.html")


@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form.get("username")
        password = request.form.get("password")

        if not username:
            return "Username is required."
        if not password:
            return "Password is required."

        db = get_db_connection()
        user = db.execute("SELECT * FROM users WHERE username = ?", (username,)).fetchone()
        db.close()

        if user is None or not check_password_hash(user[2], password):
            return "Invalid username or password."

        session["user_id"] = user[0]
        return redirect("/")
    return render_template("login.html")


@app.route("/logout")
def logout():
    session.clear()
    return redirect("/login")


@app.route("/add", methods=["GET", "POST"])
@login_required
def add():
    if request.method == "POST":
        mood_id = request.form.get("mood_id")
        date = request.form.get("date")
        note = request.form.get("note")

        if not mood_id or not date:
            return "Mood_id and date are required."

        db = get_db_connection()
        mood_row = db.execute("SELECT name FROM moods WHERE id = ?", (mood_id,)).fetchone()
        if not mood_row or not is_valid_mood(mood_row[0]):
            db.close()
            return "Invalid mood_id."
        db.execute("INSERT INTO entries (user_id, mood_id, date, note) VALUES (?, ?, ?, ?)", (session["user_id"], mood_id, date, note))
        db.commit()
        db.close()

        return redirect("/")
    return render_template("add.html")


@app.route("/delete", methods=["POST"])
@login_required
def delete():
    entry_id = request.form.get("entry_id")
    if not entry_id:
        return "Entry ID is required."

    db = get_db_connection()
    db.execute("DELETE FROM entries WHERE id = ? AND user_id = ?", (entry_id, session["user_id"]))
    db.commit()
    db.close()

    return redirect("/")


@app.route("/edit/<int:entry_id>", methods=["GET", "POST"])
@login_required
def edit(entry_id):
    db = get_db_connection()
    entry = db.execute("SELECT date, mood_id, note, id FROM entries WHERE id = ? AND user_id = ?", (entry_id, session["user_id"])).fetchone()
    if not entry:
        db.close()
        return "Entry not found."

    if request.method == "POST":
        mood_id = request.form.get("mood_id")
        date = request.form.get("date")
        note = request.form.get("note")

        if not mood_id or not date:
            db.close()
            return "Mood_id and date are required."

        mood_row = db.execute("SELECT name FROM moods WHERE id = ?", (mood_id,)).fetchone()
        if not mood_row or not is_valid_mood(mood_row[0]):
            db.close()
            return "Invalid mood_id."

        db.execute("UPDATE entries SET mood_id = ?, date = ?, note = ? WHERE id = ? AND user_id = ?", (mood_id, date, note, entry_id, session["user_id"]))
        db.commit()
        db.close()

        return redirect("/")

    db.close()
    return render_template("edit.html", entry=entry)


@app.route("/stats")
@login_required
def stats():
    db = get_db_connection()
    rows = db.execute("SELECT moods.name, COUNT(*) FROM entries JOIN moods ON entries.mood_id = moods.id WHERE entries.user_id = ? AND entries.date >= date('now', '-6 days') GROUP BY moods.name", (session["user_id"],)).fetchall()
    db.close()
    rows = sort_by_count(rows)

    return render_template("stats.html", rows=rows)