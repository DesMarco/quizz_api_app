import requests

parameters = {
    "amount": 10,
    "type": "boolean",
}

request = requests.get("https://opentdb.com/api.php?amount=10&type=boolean", params=parameters)
request.raise_for_status()
question_data = request.json()
question_data = (question_data["results"])

