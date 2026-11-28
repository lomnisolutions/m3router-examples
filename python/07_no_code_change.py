"""Already have OpenAI code? You may not need to edit it at all.

The OpenAI Python SDK reads OPENAI_BASE_URL and OPENAI_API_KEY from the
environment, so this unmodified code talks to M3Router when you run:

    export OPENAI_BASE_URL=https://m3router.ai/v1
    export OPENAI_API_KEY=$M3ROUTER_API_KEY
    export MODEL=LingxiNova-M3         # any model ID enabled on your key
    python 07_no_code_change.py

The only thing that has to change is the model name.
"""
import os

from openai import OpenAI

client = OpenAI()  # picks up OPENAI_BASE_URL and OPENAI_API_KEY

response = client.chat.completions.create(
    model=os.environ.get("MODEL", "LingxiNova-M3"),
    messages=[{"role": "user", "content": "Hello"}],
)
print(response.choices[0].message.content)
