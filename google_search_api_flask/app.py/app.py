from flask import Flask, render_template, request
import requests

app = Flask(__name__)

# তোমার Google API Key এবং Custom Search Engine ID
API_KEY = "YOUR_GOOGLE_API_KEY"
CSE_ID = "YOUR_SEARCH_ENGINE_ID"

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/search", methods=["POST"])
def search():
    query = request.form["query"]
    
    # Text search
    url = "https://www.googleapis.com/customsearch/v1"
    params = {
        "key": API_KEY,
        "cx": CSE_ID,
        "q": query,
        "searchType": "image",  # Image search
        "num": 5               # Number of results
    }
    
    response = requests.get(url, params=params).json()
    results = response.get("items", [])
    
    return render_template("results.html", query=query, results=results)

if __name__ == "__main__":
    app.run(debug=True)
