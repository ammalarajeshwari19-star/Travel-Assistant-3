import requests

response = requests.post(
    "http://127.0.0.1:8000/travel-assistant",
    json={
        "query": "Travel to Paris from Hyderabad"
    }
)

print(response.text)