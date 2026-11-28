"""Your first M3Router call with the official OpenAI Python SDK.

The only differences from calling OpenAI are base_url, api_key and model.
"""
from openai import OpenAI

from config import API_KEY, BASE_URL, MODELS

client = OpenAI(api_key=API_KEY, base_url=BASE_URL)

response = client.chat.completions.create(
    model=MODELS["default"],
    messages=[{"role": "user", "content": "Hello"}],
)
print(response.choices[0].message.content)
