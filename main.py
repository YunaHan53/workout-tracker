import os
import requests
import datetime
from credentials import Credential, EndPoint

GENDER = Credential.gender
AGE = Credential.age
HEIGHT_CM = Credential.height
WEIGHT_KG = Credential.weight

MOCK_API_ENDPOINT = EndPoint.api_endpoint
API_KEY = os.environ["API_KEY"]
APP_ID = os.environ["APP_ID"]

SHEETY_API_ENDPOINT = EndPoint.sheety_api_endpoint
SHEETY_AUTH_TOKEN = os.environ["SHEETY_AUTH_TOKEN"]

today_date = datetime.date.today()
today = today_date.strftime("%Y/%m/%d")
time = datetime.datetime.now().time().strftime("%H:%M:%S")

user_input = input("Enter the exercise you did: ")

###---------------- Mock OpenAI API requests ----------------###
# Get server status
status_endpoint = f"{MOCK_API_ENDPOINT}/healthz"

status_response = requests.get(status_endpoint)
print(status_response.text)

# Post exercise
exercise_endpoint = f"{MOCK_API_ENDPOINT}/v1/nutrition/natural/exercise"

headers = {
    "x-app-id": APP_ID,
    "x-app-key": API_KEY,
}

data = {
    "query": user_input,
    "weight_kg": WEIGHT_KG,
    "height_cm": HEIGHT_CM,
    "age": AGE,
    "gender": GENDER,
}

response = requests.post(exercise_endpoint, json=data, headers=headers)
response.raise_for_status()
result = response.json()

exercise_entry = result["exercises"][0]
duration = exercise_entry["duration_min"]
exercise_name = exercise_entry["name"]
calories = exercise_entry["nf_calories"]

###---------------- Sheety API requests ----------------###
bearer_headers = {
    "Authorization": f"Bearer {SHEETY_AUTH_TOKEN}"
}

# GET request
get_sheet = requests.get(SHEETY_API_ENDPOINT, headers=bearer_headers)

body = {
    "workout": {
        "date": today,
        "time": time,
        "exercise": exercise_name,
        "duration": duration,
        "calories": calories,
    }
}

# # POST request
post_exercise_to_sheet = requests.post(SHEETY_API_ENDPOINT, json=body, headers=bearer_headers)
# print(post_exercise_to_sheet.text)

# PUT/DELETE request
# row_endpoint = f"{SHEETY_API_ENDPOINT}/{row_id}"

# delete_entry = requests.delete(row_endpoint, headers=sheety_headers)
# print(delete_entry.text)