from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("home.html")

@app.route("/submit", methods=["POST"])
def login():
    username= request.form.get("name")
    email=request.form.get("email")
    intention=request.form.get("intention")