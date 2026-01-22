from flask import Flask, render_template, request, jsonify
import requests
import os
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)

OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY")

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/ask", methods=["POST"])
def ask_ai():
    user_question = request.json.get("question")

    headers = {
        "Authorization": f"Bearer {OPENROUTER_API_KEY}",
        "Content-Type": "application/json"
    }

    data = {
        "model": "openai/gpt-3.5-turbo",
        "messages": [
            {"role": "system", "content": "You are a stock market assistant. Give simple, beginner-friendly answers."},
            {"role": "user", "content": user_question}
        ]
    }

    response = requests.post(
        "https://openrouter.ai/api/v1/chat/completions",
        headers=headers,
        json=data
    )

    result = response.json()

    if "choices" not in result:
        return jsonify({"answer": result.get("error", {}).get("message", "Unknown AI error")})

    return jsonify({"answer": result["choices"][0]["message"]["content"]})

if __name__ == "__main__":
    app.run(debug=True)
