from flask import Flask, render_template, session, redirect, url_for, request

app = Flask(__name__)
app.secret_key = "your_secret_key_here"

@app.route("/")
def home():
    return render_template("home.html")

@app.route("/login")
def login_page():
    return render_template("login.html")

@app.route("/submit", methods=["POST"])
def submit():
    username = request.form.get("name")
    email = request.form.get("email")
    intention = request.form.get("intention")

    valid_users={
        'admin':'123@gmail',
        'vanshika':'vanshika@gmail',
        'samyak':'samyak@gmail',
        'priya':'priya@gmail',
        'riya':'riya@gmail'
    }

    if username in valid_users  and email==valid_users[username]:
        session["username"] = username
        return redirect(url_for("welcome"))
   
    return redirect(url_for("login_page"))

@app.route("/welcome")
def welcome():
    username = session.get("username", "Guest")
    return render_template("welcome.html", name=username)


@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("login_page"))

if __name__ == "__main__":
    app.run(debug=True)