FoodBot (Gemini version - free)

1. pip install -r requirements.txt
2. Get a free key: open https://aistudio.google.com/apikey , sign in with Google, click "Create API key".
3. Create a file named .env (next to app.py) and put:
      GEMINI_API_KEY=your_key_here
4. python app.py
5. Open http://127.0.0.1:5000

If you get "model not found", set another model in .env:  GEMINI_MODEL=model-name
(see the model list in Google AI Studio)
Never upload your .env file or key to GitHub.
