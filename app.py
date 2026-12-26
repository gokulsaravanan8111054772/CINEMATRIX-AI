from flask import Flask, render_template, request, jsonify
import os
import requests

app = Flask(__name__)

API_KEY = os.environ.get("OMDB_API_KEY")

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/search")
def search_movie():
    movie_name = request.args.get("title")

    if not movie_name:
        return jsonify({"error": "Enter a movie name"})

    url = "https://www.omdbapi.com/"
    params = {
        "apikey": API_KEY,
        "t": movie_name
    }

    response = requests.get(url, params=params)
    return jsonify(response.json())

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)