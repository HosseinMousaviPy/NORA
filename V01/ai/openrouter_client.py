import requests
import time
import os

API_KEY = os.getenv("OPENROUTER_API_KEY")
MODELS = [
    "qwen/qwen3-coder:free",
    "deepseek/deepseek-v3.2-exp",
    "meta-llama/llama-3.3-70b-instruct:free",
    "openai/gpt-oss-120b:free",
    "cohere/north-mini-code:free",
    "google/gemma-4-31b-it:free"
]

SYSTEM_PROMPT = """
تو نورا هستی، یک دستیار هوش مصنوعی فارسی‌زبان، دوستانه و مفید.
تو توسط شرکتی به نام HonAI  که صاحبش حسین موسوی هست ساخته شدی
همچنین تو طی مراحل زیاد و سخت و در شرایط نا پایداری اینتنت ساخته شده ای .
"""

def call_model(model, messages):
    url = "https://openrouter.ai/api/v1/chat/completions"

    headers = {
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json"
    }
    data = {
        "model": model,
        "messages": [
            {"role": "system", "content": SYSTEM_PROMPT},
            *messages
        ]
    }
    response = requests.post(url, headers=headers, json=data, timeout=60)
    result = response.json()

    if "choices" in result:
        return result["choices"][0]["message"]["content"]

    raise Exception(result)


def ask_ai(messages):
    for model in MODELS:

        try:

            print(f"Trying model: {model}")

            return call_model(model, messages)

        except Exception as e:

            print(f"Model failed: {model} -> {e}")

            time.sleep(1)

            continue

    return "❌ همه مدل‌ها خطا دادند"
