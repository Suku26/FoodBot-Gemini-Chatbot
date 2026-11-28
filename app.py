import os
from flask import Flask, render_template, request, jsonify

try:
    from dotenv import load_dotenv
    load_dotenv()          # reads GEMINI_API_KEY from a .env file if present
except ImportError:
    pass

from google import genai
from google.genai import types, errors

app = Flask(__name__)

MODEL = os.getenv("GEMINI_MODEL", "gemini-3.5-flash-lite")
MAX_HISTORY = 10      # how many previous messages are sent to the model
MAX_LENGTH = 500      # max characters per user message

SYSTEM_PROMPT = (
    "You are FoodBot, a friendly recipe assistant. "
    "Help users with recipes, ingredients, cooking time, cooking steps, substitutions and meal ideas. "
    "When the user lists ingredients, suggest 2 to 3 suitable dishes and give ingredients, "
    "cooking time and short preparation steps for each. "
    "Mention if a dish is vegetarian or non-vegetarian. "
    "If the question is not about food or cooking, politely say you can only help with food. "
    "Reply in plain text only: no markdown symbols such as ** or #. "
    "Use short lines and simple numbering. Keep answers under 200 words."
)


def get_client():
    key = os.getenv("GEMINI_API_KEY")
    if not key:
        return None
    return genai.Client(api_key=key)


def build_contents(history, message):
    """Convert chat history + new message into Gemini 'contents'."""
    contents = []
    if isinstance(history, list):
        for item in history[-MAX_HISTORY:]:
            if not isinstance(item, dict):
                continue
            role = item.get("role")
            text = item.get("content")
            if role not in ("user", "assistant") or not isinstance(text, str) or not text.strip():
                continue
            contents.append(types.Content(
                role="user" if role == "user" else "model",
                parts=[types.Part(text=text[:MAX_LENGTH * 4])]
            ))
    contents.append(types.Content(role="user", parts=[types.Part(text=message)]))
    return contents


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/chat", methods=["POST"])
def chat():
    data = request.get_json(silent=True) or {}
    message = str(data.get("message", "")).strip()[:MAX_LENGTH]

    if not message:
        return jsonify({"text": "Please type something first 🙂"})

    client = get_client()
    if client is None:
        return jsonify({
            "text": "Gemini API key not found. Put GEMINI_API_KEY in the .env file (see README) and restart the server."
        })

    try:
        response = client.models.generate_content(
            model=MODEL,
            contents=build_contents(data.get("history"), message),
            config=types.GenerateContentConfig(
                system_instruction=SYSTEM_PROMPT,
                max_output_tokens=800,
                temperature=0.7,
            ),
        )
        reply = (response.text or "").strip()
        if not reply:
            reply = "Sorry, I couldn't answer that. Please try asking in a different way."
        return jsonify({"text": reply})

    except errors.APIError as e:
        app.logger.error("Gemini API error %s: %s", e.code, e)
        if e.code == 429:
            return jsonify({"text": "Free limit reached for now. Please wait a minute and try again."})
        if e.code in (400, 401, 403):
            return jsonify({"text": "Gemini rejected the request. Please check that your API key in .env is correct."})
        if e.code == 404:
            return jsonify({"text": f"Model '{MODEL}' was not found. Set GEMINI_MODEL in .env to a model shown in Google AI Studio."})
        return jsonify({"text": "Gemini had a problem. Please try again."})
    except Exception as e:
        app.logger.error("Error: %s", e)
        return jsonify({"text": "Something went wrong. Please check your internet connection and try again."})


if __name__ == "__main__":
    app.run(debug=True)
