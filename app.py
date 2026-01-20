import os
import datetime
from flask import Flask, jsonify

app = Flask(__name__)

START_TIME = datetime.datetime.utcnow()


@app.route("/")
def index():
    return jsonify(
        {
            "service": "flask-api",
            "version": os.getenv("APP_VERSION", "1.0.0"),
            "environment": os.getenv("ENVIRONMENT", "development"),
        }
    )


@app.route("/health")
def health():
    uptime = datetime.datetime.utcnow() - START_TIME
    return jsonify({"status": "healthy", "uptime_seconds": int(uptime.total_seconds())})


@app.route("/api/v1/info")
def info():
    return jsonify(
        {
            "app": "Flask CI/CD Demo",
            "python_version": os.popen("python --version").read().strip(),
            "endpoints": ["/", "/health", "/api/v1/info"],
        }
    )


if __name__ == "__main__":
    port = int(os.getenv("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
