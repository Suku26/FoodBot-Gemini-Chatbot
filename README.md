# FoodBot - Recipe Chatbot using Google Gemini

FoodBot is a web-based recipe assistant. You type the ingredients you have (for example, "I have potato and onion") or ask for vegetarian or non-vegetarian ideas, and the bot replies with dishes, ingredients, cooking time and preparation steps. It remembers the last few messages, so follow-up questions like "make it spicier" also work.

The backend is built with Python Flask and sends each message to the Google Gemini API, with a system prompt that keeps the bot focused on food and cooking.

## Screenshots

<p>
  <img src="screenshots/chatbot_img1.png" width="48%">
  <img src="screenshots/chatbot_img2.png" width="48%">
</p>
<p>
  <img src="screenshots/chatbot_img3.png" width="48%">
  <img src="screenshots/chatbot_img4.png" width="48%">
</p>

## Features

- Chat-style interface with message bubbles and quick-option buttons (Vegetarian, Non-Veg, Potato, Chicken, Egg, Fish, Paneer)
- Recipe suggestions from the ingredients you type
- Shows whether a dish is vegetarian or non-vegetarian, with cooking time and steps
- Remembers the last 10 messages for follow-up questions
- Replies politely when the question is not about food
- Friendly error messages for a missing or wrong API key, rate limits and connection problems

## Tech Stack

| Layer | Technology |
|---|---|
| Backend | Python, Flask |
| AI model | Google Gemini API (`google-genai` library) |
| Frontend | HTML, CSS, JavaScript (fetch API) |
| Data format | JSON (REST API, POST `/chat`) |
| Config | `python-dotenv` for the API key |

## How It Works

1. The user types a message in the chat (JavaScript).
2. JavaScript sends the message and recent chat history to the Flask `/chat` route as JSON.
3. Flask adds a system prompt (FoodBot's role and rules) and calls the Gemini API.
4. Gemini's reply is returned as JSON and shown as a chat bubble.

## Project Structure

```
foodbot-gemini/
├── app.py              # Flask server and Gemini API call
├── requirements.txt    # Python packages
├── .env.example        # Example for the API key file
├── templates/
│   └── index.html      # Chat page
├── static/
│   ├── style.css       # Styling
│   └── script.js       # Chat logic
└── screenshots/
    └── chatbot_img1.png
    └── chatbot_img2.png
    └── chatbot_img3.png
    └── chatbot_img4.png
```

## Setup

1. Clone the repository and open the folder:
   ```
   git clone https://github.com/Suku26/FoodBot-Gemini-Chatbot.git
   cd FoodBot-Gemini-Chatbot
   ```
2. Install the packages:
   ```
   pip install -r requirements.txt
   ```
3. Get a free API key from [Google AI Studio](https://aistudio.google.com/apikey).
4. Create a file named `.env` next to `app.py` and add your key (no quotes or spaces):
   ```
   GEMINI_API_KEY=your_key_here
   ```
5. Run the app:
   ```
   python app.py
   ```
6. Open http://127.0.0.1:5000 in your browser.

Optional: to use a different Gemini model, add `GEMINI_MODEL=model-name` to the `.env` file.

**Never upload your `.env` file or API key to GitHub.** The included `.gitignore` already blocks it.

## Future Scope

- Show recipes as structured cards (ingredients, time, steps)
- Add nutrition and calorie information and dietary filters
- Voice input and multi-language support
- Save favourite recipes with user accounts
- Deploy online

## Author

Sukanya S. Naik - M.E. (Artificial Intelligence & Data Science), Padre Conceição College of Engineering
