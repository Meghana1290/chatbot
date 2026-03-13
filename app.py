print("--- THE BOT IS STARTING ---")
from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

# This is where the 'brain' of your chatbot lives
def get_bot_response(user_input):
    user_input = user_input.lower()
    if "hi" in user_input or "hello" in user_input:
        return "Hello there! How can I help you today?"
    elif "who are you" in user_input:
        return "I am a custom Flask chatbot built just for you."
    else:
        return f"That's interesting! You said: '{user_input}'. Tell me more."

@app.route("/")
def home():
    return render_template("index.html", username="Explorer")

@app.route("/get_response", methods=["POST"])
def chat():
    user_message = request.json.get("message")
    bot_answer = get_bot_response(user_message)
    return jsonify({"answer": bot_answer})

if __name__ == "__main__":
    app.run(debug=True)