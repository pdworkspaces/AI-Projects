import requests
from openai import OpenAI

client = OpenAI()

ai_mode = "llama"  # default


def set_mode(mode):
    global ai_mode
    ai_mode = mode


def ask_llama(prompt):
    try:
        response = requests.post(
            "http://localhost:11434/api/generate",
            json={"model": "llama3:latest", "prompt": prompt, "stream": False},
            timeout=120
        )
        return response.json().get("response", "Llama error.")
    except:
        return "⚠️ Ollama not running."


def ask_openai(prompt):
    try:
        response = client.responses.create(
            model="gpt-4.1-mini",
            input=prompt
        )
        return response.output_text
    except:
        return "⚠️ OpenAI error."


def ask_ai(prompt, coding_mode=False):
    if coding_mode:
        return ask_openai(prompt)

    if ai_mode == "openai":
        return ask_openai(prompt)
    else:
        return ask_llama(prompt)
