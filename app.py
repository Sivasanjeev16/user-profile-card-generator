from flask import Flask, render_template, request, redirect, url_for, flash
import sqlite3
import os
from urllib.parse import urlparse

app = Flask(__name__)
app.secret_key = "profile-generator-local-secret"

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATABASE = os.path.join(BASE_DIR, "database", "profiles.db")

def get_db():
    connection = sqlite3.connect(DATABASE)
    connection.row_factory = sqlite3.Row
    return connection

def init_db():
    with get_db() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS profiles (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                bio TEXT NOT NULL,
                image_url TEXT NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/create", methods=["POST"])
def create_profile():
    name = request.form.get("name", "").strip()
    bio = request.form.get("bio", "").strip()
    image_url = request.form.get("image_url", "").strip()

    if not name or not bio or not image_url:
        flash("Please fill in all fields.")
        return redirect(url_for("home"))

    parsed_url = urlparse(image_url)
    if parsed_url.scheme not in ("http", "https") or not parsed_url.netloc:
        flash("Please enter a valid image URL.")
        return redirect(url_for("home"))

    with get_db() as conn:
        conn.execute(
            "INSERT INTO profiles (name, bio, image_url) VALUES (?, ?, ?)",
            (name, bio, image_url)
        )

    flash("Profile created successfully!")
    return redirect(url_for("profiles"))

@app.route("/profiles")
def profiles():
    with get_db() as conn:
        all_profiles = conn.execute(
            "SELECT * FROM profiles ORDER BY id DESC"
        ).fetchall()

    return render_template("profiles.html", profiles=all_profiles)

@app.route("/profile/<int:profile_id>")
def profile_detail(profile_id):
    with get_db() as conn:
        profile = conn.execute(
            "SELECT * FROM profiles WHERE id = ?",
            (profile_id,)
        ).fetchone()

    if profile is None:
        return "Profile not found", 404

    return render_template("profiles.html", profiles=[profile])

if __name__ == "__main__":
    init_db()
    app.run(debug=True)
