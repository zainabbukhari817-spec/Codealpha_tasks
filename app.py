from flask import Flask, render_template, request, jsonify
import json

app = Flask(__name__)

with open("responses.json") as file:
    responses = json.load(file)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/get", methods=["POST"])
def chatbot():
    user_input = request.json["message"].lower()

    for key in responses:
        if key in user_input:
            return jsonify({"reply": responses[key]})

    return jsonify({"reply": "Sorry, I didn't understand that."})

if __name__ == "__main__":
    app.run(debug=True)