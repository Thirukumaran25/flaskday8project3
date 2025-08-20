from flask import Flask, jsonify, render_template
import random

app = Flask(__name__)

QUOTES = [
    "Life is what happens when you're busy making other plans. – John Lennon",
    "The purpose of our lives is to be happy. – Dalai Lama",
    "Get busy living or get busy dying. – Stephen King",
    "You only live once, but if you do it right, once is enough. – Mae West",
    "In the end, we only regret the chances we didn’t take.",
    "Turn your wounds into wisdom. – Oprah Winfrey",
    "The best time to plant a tree was 20 years ago. The second best time is now. – Chinese Proverb"
]

@app.route('/')
def index():
    initial_quote = random.choice(QUOTES)
    return render_template('index.html', quote=initial_quote, title="Random Quote Generator")

@app.route('/api/quote')
def get_quote():
    return jsonify({"quote": random.choice(QUOTES)})

if __name__ == '__main__':
    app.run(debug=True)
