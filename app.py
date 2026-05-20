from flask import Flask, request
import os, json

app = Flask(__name__)

@app.route("/")
def index():
    return "Mail Relay Running"

@app.route("/api/health")
def health():
    return {"status": "ok"}

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 8080)))
