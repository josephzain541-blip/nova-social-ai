from flask import Flask, request, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

agents = {
    "researcher": "Research Agent",
    "editor": "Content Editor",
    "planner": "Strategy Planner",
    "uploader": "Publishing Agent"
}

@app.route("/")
def home():
    return jsonify({
        "system": "NOVA SOCIAL AI",
        "status": "ONLINE",
        "agents": list(agents.values())
    })

@app.route("/health")
def health():
    return jsonify({"status": "healthy"})

@app.route("/command", methods=["POST"])
def command():
    data = request.json or {}
    task = data.get("task", "").strip()

    if not task:
        return jsonify({"error": "Task required"}), 400

    return jsonify({
        "ceo_command": task,
        "workflow": [
            {
                "agent": "Researcher",
                "status": "Task received",
                "message": "Research task registered."
            },
            {
                "agent": "Editor",
                "status": "Waiting",
                "message": "Waiting for research."
            },
            {
                "agent": "Planner",
                "status": "Waiting",
                "message": "Waiting for edited content."
            },
            {
                "agent": "Uploader",
                "status": "Approval required",
                "message": "Publishing is locked until CEO