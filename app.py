import os
from flask import Flask, jsonify

app = Flask(__name__)

@app.route("/")
def home():
    # Reads an environment variable passed at runtime, or uses a default
    app_env = os.getenv("APP_ENV", "development")
    return jsonify({
        "status": "running",
        "message": "Hello from inside a Docker container!",
        "environment": app_env
    })

@app.route("/health")
def health():
    return jsonify({"healthy": True}), 200

if __name__ == "__main__":
    # 0.0.0.0 is mandatory so the app accepts traffic from outside the container
    app.run(host="0.0.0.0", port=5000)
