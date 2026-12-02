# Uncomment the imports below before you add the function code
import requests
import os
from urllib.parse import quote
from dotenv import load_dotenv

load_dotenv()

backend_url = os.getenv(
    'backend_url', default="http://localhost:3030")
sentiment_analyzer_url = os.getenv(
    'sentiment_analyzer_url',
    default="http://localhost:5050/")


def get_request(endpoint, **kwargs):
    params = ""
    if (kwargs):
        for key, value in kwargs.items():
            params = params + key + "=" + value + "&"

    request_url = backend_url + endpoint + "?" + params

    print("GET from {} ".format(request_url))
    try:
        # Call get method of requests library with URL and parameters
        response = requests.get(request_url, timeout=30)
        return response.json()
    except BaseException:
        # If any error occurs
        print("Network exception occurred")
        return None
# Add code for get requests to back end


def analyze_review_sentiments(text):
    # quote() encodes characters like / ? # so the review text can't break the URL
    request_url = sentiment_analyzer_url + "analyze/" + quote(text, safe="")
    try:
        # Call get method of requests library with URL and parameters
        response = requests.get(request_url, timeout=30)
        return response.json()
    except Exception as err:
        print(f"Unexpected {err=}, {type(err)=}")
        print("Network exception occurred")
        # Fallback so one failed analysis doesn't break the whole page
        return {"sentiment": "neutral"}

# Add code for retrieving sentiments


def post_review(data_dict):
    request_url = backend_url + "/insert_review"
    try:
        response = requests.post(request_url, json=data_dict, timeout=30)
        print(response.json())
        return response.json()
    except BaseException:
        print("Network exception occurred")
        return None
