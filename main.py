import json
import os

from sentry_sdk import api

from api import API

import requests
MODEL_ID= "gemini-3.5-flash-lite"
url=f"https://generativelanguage.googleapis.com/v1beta/models/{MODEL_ID}:generateContent"
headers={
    "Content_Type":"application/json",
    "x-goog-api-key":api,
}
while True:
    prompt=input("Chat: ")

    payload={
        "contents":[
            {
                "parts":[
                    {"text":prompt}
                ]
            }
        ]
    }
    r = requests.post(url, headers=headers, json=payload)
    #print("Status:", r.status_code)

    data = r.json()
    if r.ok:
        print(data["candidates"][0]["content"]["parts"][0]["text"])
    else:
        print("Error:", data)