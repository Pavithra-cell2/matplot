import requests
import os
from dotenv import load_dotenv

# Requirement 1: Load API key from .env
load_dotenv()

API_KEY = os.getenv("API_KEY")

# Requirement 2: Call headers API
try:
    headers = {
        "X-API-Key": API_KEY
    }

    response = requests.get(
        "https://httpbin.org/headers",
        headers=headers,
        timeout=5
    )

    response.raise_for_status()

    data = response.json()

    received_key = data["headers"].get("X-Api-Key")

    if received_key is None:
        received_key = data["headers"].get("X-API-Key")

    print("Server received key:", received_key)

except requests.exceptions.Timeout:
    print("Request timed out")

except requests.exceptions.ConnectionError:
    print("Connection error occurred")

except requests.exceptions.HTTPError as e:
    print("HTTP error:", e)


# Requirement 3 & 4: Handle timeout and connection error
try:
    response = requests.get(
        "https://httpbin.org/delay/10",
        timeout=3
    )

    response.raise_for_status()

except requests.exceptions.Timeout:
    print("Timeout after 3 seconds: please try again")

except requests.exceptions.ConnectionError:
    print("Connection error: please check your internet")


# Requirement 5: Handle HTTP 500 error
try:
    response = requests.get(
        "https://httpbin.org/status/500",
        timeout=5
    )

    response.raise_for_status()

except requests.exceptions.HTTPError:
    print("Server error 500 handled")

except requests.exceptions.Timeout:
    print("Request timed out")

except requests.exceptions.ConnectionError:
    print("Connection error occurred")

