"""Chapter 7, Recipe 4: a small Flask app to containerize with Docker."""
import os

from flask import Flask

app = Flask(__name__)


@app.route("/")
def hello():
    return "Hello World!"


if __name__ == "__main__":
    # 0.0.0.0 lets traffic from outside the container reach the app.
    # Debug mode is off by default; set FLASK_DEBUG=1 to turn it on locally.
    app.run(
        host="0.0.0.0",
        port=5000,
        debug=os.environ.get("FLASK_DEBUG") == "1",
    )
