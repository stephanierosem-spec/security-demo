import requests
from flask import Flask

app = Flask(__name__)

@app.route("/")
def index():
    # Simple HTTP request using an old version of requests
    resp = requests.get("https://example.com")
    return f"Status: {resp.status_code}"

if __name__ == "__main__":
    app.run(debug=True)
