"""Chapter 7, Recipe 5: a Hello World AWS Lambda function (Python 3).

Lambda calls lambda_handler(event, context) for each event.
  event   - the input data (for example, the test event you send in the console)
  context - runtime details such as the request ID and remaining time
"""
import json


def lambda_handler(event, context):
    name = "world"
    if isinstance(event, dict) and event.get("name"):
        name = event["name"]

    return {
        "statusCode": 200,
        "body": json.dumps({"message": f"Hello, {name}, from Lambda!"}),
    }
