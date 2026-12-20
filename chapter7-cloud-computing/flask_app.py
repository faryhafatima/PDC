"""Chapter 7, Recipe 3: the starter Flask app PythonAnywhere creates.

On PythonAnywhere this file is loaded by the WSGI config. Keep the
variable named `app`, because the web server looks for it.
"""
from flask import Flask

app = Flask(__name__)


@app.route("/")
def hello_world():
    return "Hello from Flask!"
