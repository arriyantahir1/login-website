from flask import Flask, request, jsonify
from flask_cors import CORS
import bcrypt

app = Flask(__name__)
CORS(app)

# Demo in-memory database (replace with a real DB in production)
users = {}

@app.post("/register")
def register():
    data = request.get_json()
    if not data.get("username") or not data.get("email") or not data.get("password"):
        return jsonify(success=False, error="All fields are required"), 400
    if data["username"] in users:
        return jsonify(success=False, error="Username already exists"), 400

    hashed_pw = bcrypt.hashpw(data["password"].encode(), bcrypt.gensalt())
    users[data["username"]] = {
        "email": data["email"],
        "password": hashed_pw,
        "message": data.get("message", "Welcome!")
    }
    return jsonify(success=True)

@app.post("/login")
def login():
    data = request.get_json()
    identity = data.get("identity")
    password = data.get("password")
    for username, info in users.items():
        if identity in (username, info["email"]):
            if bcrypt.checkpw(password.encode(), info["password"]):
                return jsonify(success=True, username=username)
    return jsonify(success=False, error="Invalid credentials"), 401

@app.get("/logout")
def logout():
    return jsonify(success=True)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
