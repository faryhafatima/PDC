"""Tests for the Lambda handler. Run with: pytest test_lambda_function.py"""
import json

from lambda_function import lambda_handler


def test_default_greeting():
    result = lambda_handler({}, None)
    assert result["statusCode"] == 200
    assert json.loads(result["body"])["message"] == "Hello, world, from Lambda!"


def test_named_greeting():
    result = lambda_handler({"name": "Faryha"}, None)
    assert json.loads(result["body"])["message"] == "Hello, Faryha, from Lambda!"
