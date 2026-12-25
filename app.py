from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/")
def index():
    return "Hello, Mood Journal!"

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

        return "Hello " + username + "! You have successfully registered."
    return render_template("register.html")