from flask import Flask, request, jsonify
from flask_cors import CORS
import sqlite3
import os

app = Flask(__name__)
CORS(app)

# Database path inside backend folder
DB_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "portfolio.db")

# Initialize DB if it doesn't exist
def init_db():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS messages (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT NOT NULL,
            message TEXT NOT NULL
        )
    """)
    conn.commit()
    conn.close()

init_db()

# Route to save contact form messages
@app.route("/submit", methods=["POST"])
def submit():
    try:
        data = request.json
        name = data.get("name")
        email = data.get("email")
        message = data.get("message")

        if not name or not email or not message:
            return jsonify({"status": "error", "message": "Please fill all fields"}), 400

        conn = sqlite3.connect(DB_PATH)
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO messages (name, email, message) VALUES (?, ?, ?)",
            (name, email, message)
        )
        conn.commit()
        conn.close()

        return jsonify({"status": "success", "message": "Message saved successfully 💾"})

    except Exception as e:
        return jsonify({"status": "error", "message": str(e)}), 500

# Route to view all messages (for testing)
@app.route("/messages", methods=["GET"])
def view_messages():
    try:
        conn = sqlite3.connect(DB_PATH)
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM messages")
        rows = cursor.fetchall()
        conn.close()
        messages = []
        for row in rows:
            messages.append({"id": row[0], "name": row[1], "email": row[2], "message": row[3]})
        return jsonify(messages)
    except Exception as e:
        return jsonify({"status": "error", "message": str(e)}), 500

if __name__ == "__main__":
    app.run(debug=True)
