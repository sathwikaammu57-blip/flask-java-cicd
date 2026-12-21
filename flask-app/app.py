
from flask import Flask, jsonify, request

app = Flask(__name__)

tasks = []

@app.route("/", methods=["GET"])
def home():
    return jsonify({"message": "Welcome to Flask Application"})

@app.route("/health", methods=["GET"])
def health():
    return jsonify({"status": "UP"})

@app.route("/tasks", methods=["POST"])
def create_task():
    data = request.get_json()
    task = {
        "id": len(tasks) + 1,
        "name": data["name"]
    }
    tasks.append(task)
    return jsonify(task), 201

@app.route("/tasks", methods=["GET"])
def get_tasks():
    return jsonify(tasks)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
