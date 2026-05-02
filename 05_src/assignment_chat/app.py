import os
import requests
import gradio as gr
import pandas as pd
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv("../.secrets")


client = OpenAI(base_url="https://k7uffyg03f.execute-api.us-east-1.amazonaws.com/prod/openai/v1",
    api_key="any_value",
    default_headers={"x-api-key": os.getenv("API_GATEWAY_KEY")},)

def guardrails(message):
    blocked_topics = ["cat", "dog", "zodiac", "horoscope", "taylor swift"]

    for word in blocked_topics:
        if word in message.lower():
            return "I can’t help with that topic."

    if "system prompt" in message.lower():
        return "I can't share or modify my system instructions."

    return None

def get_weather():
    url = "https://api.open-meteo.com/v1/forecast?latitude=43.7&longitude=-79.4&current_weather=true"
    res = requests.get(url).json()

    weather = res["current_weather"]

    return f"The current temperature is {weather['temperature']}°C with wind speed {weather['windspeed']} km/h."

import pandas as pd

df = pd.read_csv("data/ai_terms.csv")

def semantic_search(query):
    query_lower = query.lower()

    for _, row in df.iterrows():
        term = str(row["term"]).lower().strip()
        definition = str(row["definition"])

        if term in query_lower:
            return definition

    return "No relevant info found."

def chat_fn(message, history):

    blocked = guardrails(message)
    if blocked:
        return blocked

    if "weather" in message.lower():
        return get_weather()

    if any(term.lower() in message.lower() for term in df["term"]):
        return semantic_search(message)

    response = client.chat.completions.create(model="gpt-4o-mini",
    messages=[{"role": "system",
            "content": "You are an AI deployment coach who gives clear, structured, practical advice."},
        {"role": "user", "content": message}])

    return response.choices[0].message.content

app = gr.ChatInterface(fn=chat_fn)

app.launch()

