import sqlite3
from functools import wraps
from flask import redirect, session


# source: Flask docs, "View Decorators"
def login_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if session.get("user_id") is None:
            return redirect("/login")
        return f(*args, **kwargs)
    return decorated_function


# selection sort: puts the most frequent mood first
def sort_by_count(rows):
    for i in range(len(rows)):
        best = i
        for j in range(i + 1, len(rows)):
            if rows[j][1] > rows[best][1]:
                best = j
        rows[i], rows[best] = rows[best], rows[i]
    return rows


# opens a connection to the database
def get_db_connection():
    conn = sqlite3.connect("mood.db")
    return conn

def is_valid_mood(mood):
    valid_moods = ["Happy", "Sad", "Angry", "Tired", "Calm"]
    return mood in valid_moods