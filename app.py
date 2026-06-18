from flask import Flask, render_template, request, jsonify, send_from_directory
import json
import os

app = Flask(__name__, template_folder="templates")

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# Load JSON
with open("choices.json", "r", encoding="utf-8") as f:
    choices = json.load(f)


# Serve CSS & JS
@app.route('/templates/<path:filename>')
def template_file(filename):
    return send_from_directory('templates', filename)


# Home page
@app.route("/")
def home():
    return render_template("index.html")


# Voice processing
@app.route("/process", methods=["POST"])
def process_voice():

    data = request.json
    text = data["text"].lower()

    mentioned = [word for word in choices if word in text]

    images = []

    for word in mentioned:
        images.append({
            "name": word,
            "path": "/" + choices[word]   # IMPORTANT FIX
        })

    return jsonify(images)


# Serve images from images folder
@app.route("/images/<path:filename>")
def serve_image(filename):
    return send_from_directory("images", filename)


if __name__ == "__main__":
    app.run(debug=True)