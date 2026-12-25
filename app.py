from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def index():
    return "Hello, Mood Journal!"

@app.route("/register")
def register():
    return render_template("register.html")