from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/")
def index():
    return "Hello, Mood Journal!"

@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        username = request.form.get("username")
        return "Hello " + username + "! You have successfully registered."
    return render_template("register.html")