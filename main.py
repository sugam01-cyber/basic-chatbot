from api import API
from fastapi import FastAPI
from pydantic import BaseModel
import requests

#make a basemodel for user prompts //backend input validation


app=FastAPI()
MODEL_ID= "gemini-3.5-flash-lite"
url=f"https://generativelanguage.googleapis.com/v1beta/models/{MODEL_ID}:generateContent"
headers={
    "Content-Type":"application/json",
    "x-goog-api-key":API,
}

@app.post("/posting_prompt")
def giving_prompt(prompts:str): #expects prompt and sends requests and returns response in JSON format
    payload={
        "contents":[
            {
                "parts":[
                    {"text":prompts}
                ]
            }
        ]
    }
    r = requests.post(url, headers=headers, json=payload)
    response=r.json()
    return response

@app.get("/fetching_response")
def get_response():
    response_for_get=giving_prompt()
    return response_for_get
























'''below is al for terminal basic structure 

while True:




    #print("Status:", r.status_code)


    if r.ok:
        print(data["candidates"][0]["content"]["parts"][0]["text"])
    else:
        print("Error:", data)'''