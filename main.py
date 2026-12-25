from api import API
from fastapi import FastAPI
import requests

from pydantic import BaseModel
from database import connection,create_db,post_data,fetch_data

#make a basemodel for user prompts //backend input validation

class Prompts(BaseModel):#for expected input
    question:str



app=FastAPI()
MODEL_ID= "gemini-3.5-flash-lite"
url=f"https://generativelanguage.googleapis.com/v1beta/models/{MODEL_ID}:generateContent"
headers={
    "Content-Type":"application/json",
    "x-goog-api-key":API,
}

@app.post("/posting_prompt")
def posting_prompt(prompts:Prompts): #expects prompt and sends requests and returns response in JSON format
    payload={
        "contents":[
            {
                "parts":[
                    {"text":prompts.question}
                ]
            }
        ]
    }
    r = requests.post(url, headers=headers, json=payload)
    response=r.json()
    response1=response["candidates"][0]["content"]["parts"][0]["text"]
    post_data(prompts.question,response1)
    return {"question": prompts.question, "answer": response1}

@app.get("/fetching_response")
def get_response():
    all_data=fetch_data()
    return {"message":all_data}
























'''below is al for terminal basic structure 

while True:




    #print("Status:", r.status_code)


    if r.ok:
        print(data["candidates"][0]["content"]["parts"][0]["text"])
    else:
        print("Error:", data)'''