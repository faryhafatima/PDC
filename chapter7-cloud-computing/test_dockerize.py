"""Quick tests for the Flask app. Run with: pytest test_dockerize.py"""
from dockerize import app


def test_home_page_says_hello():
    client = app.test_client()
    response = client.get("/")
    assert response.status_code == 200
    assert response.get_data(as_text=True) == "Hello World!"
