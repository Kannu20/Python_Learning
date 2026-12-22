from flask import Flask, flash, redirect, render_template, request, session, url_for
from werkzeug.security import check_password_hash, generate_password_hash

app = Flask(__name__)
app.secret_key = "change-this-to-a-random-secret"

# Demo account
DEMO_EMAIL = "kannu@example.com"
DEMO_PASSWORD_HASH = generate_password_hash("demo123")


@app.route("/")
def home():
    if "user" not in session:
        return redirect(url_for("login"))

    return render_template("home.html", email=session["user"])


@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        email = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "")

        if email == DEMO_EMAIL and check_password_hash(
            DEMO_PASSWORD_HASH, password
        ):
            session["user"] = email
            return redirect(url_for("home"))

        flash("Email ya password sahi nahi hai.", "error")

    return render_template("login.html")


@app.route("/logout", methods=["POST"])
def logout():
    session.clear()
    return redirect(url_for("login"))


if __name__ == "__main__":
    app.run(debug=True)