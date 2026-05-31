from flask import Flask, request, jsonify
import requests

app = Flask(__name__)

GEMINI_API_KEY =os.environ.get("GEMINI_API_ KEY")

@app.route("/chat", methods=["POST"])
def chat():
    user_input = request.json["message"]

    url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-1.5-flash:generateContent?key={GEMINI_API_KEY}"

    payload = {
        "contents": [
            {
                "parts": [
                    {"text": user_input}
                ]
            }
        ]
    }

    res = requests.post(url, json=payload)
    data = res.json()

    reply = data["candidates"][0]["content"]["parts"][0]["text"]

    return jsonify({"response": reply})


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000
