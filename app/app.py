# app/app.py
from flask import Flask, request, jsonify
import os
import requests

app = Flask(__name__)

OPENAI_KEY = os.environ.get("OPENAI_API_KEY")
OPENAI_ENDPOINT = os.environ.get("OPENAI_ENDPOINT")  # e.g., https://<your-resource>.openai.azure.com/openai/deployments/<model>/completions?api-version=2023-10-01

if not OPENAI_KEY:
    app.logger.warning("OPENAI_API_KEY not set. The app will not be able to call Azure OpenAI.")

@app.route("/")
def index():
    return "AKS + Azure OpenAI Flask demo. POST /ask {\"prompt\": \"...\"}"

@app.route("/ask", methods=["POST"])
def ask():
    payload = request.get_json() or {}
    prompt = payload.get("prompt", "Hello from AKS!")
    if not OPENAI_KEY:
        return jsonify({"error": "OPENAI_API_KEY is not configured"}), 500

    headers = {
        "api-key": OPENAI_KEY,
        "Content-Type": "application/json"
    }

    data = {
        "prompt": prompt,
        "max_tokens": 50,
        "temperature": 0.7
    }

    try:
        resp = requests.post(OPENAI_ENDPOINT, json=data, headers=headers, timeout=30)
        resp.raise_for_status()
        return jsonify(resp.json())
    except Exception as e:
        app.logger.exception("OpenAI call failed")
        return jsonify({"error": str(e)}), 500

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=3000)
