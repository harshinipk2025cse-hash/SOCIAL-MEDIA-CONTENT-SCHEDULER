# app.py

from flask import Flask, render_template, request, jsonify, redirect, session
from pymongo import MongoClient
import random

app = Flask(__name__)
app.secret_key = "secret123"

# MongoDB Connection
client = MongoClient("mongodb://localhost:27017/")
db = client["scheduler_db"]
posts_collection = db["posts"]

USERNAME = "admin"
PASSWORD = "1234"


# Login Page
@app.route("/", methods=["GET", "POST"])
def login():

    if request.method == "POST":

        username = request.form["username"]
        password = request.form["password"]

        if username == USERNAME and password == PASSWORD:
            session["user"] = username
            return redirect("/dashboard")

    return render_template("login.html")


# Dashboard
@app.route("/dashboard")
def dashboard():

    if "user" not in session:
        return redirect("/")

    return render_template("index.html")


# Create Post Page
@app.route("/create")
def create():

    if "user" not in session:
        return redirect("/")

    return render_template("create.html")


# View Posts Page
@app.route("/posts")
def posts_page():

    if "user" not in session:
        return redirect("/")

    posts = list(posts_collection.find())

    return render_template("posts.html", posts=posts)


# Analytics Page
@app.route("/analytics")
def analytics_page():

    if "user" not in session:
        return redirect("/")

    return render_template("analytics.html")


# Logout
@app.route("/logout")
def logout():

    session.clear()
    return redirect("/")


# Schedule Post
@app.route("/schedule", methods=["POST"])
def schedule():

    if "user" not in session:
        return redirect("/")

    data = request.json

    post = {
        "content": data["content"],
        "platform": data["platform"],
        "time": data["time"],
        "status": "Scheduled",
        "likes": random.randint(50, 200),
        "comments": random.randint(10, 50),
        "shares": random.randint(5, 30)
    }

    posts_collection.insert_one(post)

    return jsonify({"message": "Post Scheduled Successfully"})


# Get Analytics
@app.route("/get_analytics")
def get_analytics():

    if "user" not in session:
        return redirect("/")

    posts = list(posts_collection.find())

    likes = sum(p["likes"] for p in posts)
    comments = sum(p["comments"] for p in posts)
    shares = sum(p["shares"] for p in posts)

    return jsonify({
        "likes": likes,
        "comments": comments,
        "shares": shares,
        "total": len(posts)
    })


if __name__ == "__main__":
    app.run(debug=True)