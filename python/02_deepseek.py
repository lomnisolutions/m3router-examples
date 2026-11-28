"""Call a DeepSeek model through M3Router. Set the ID in config.py."""
from config import MODELS, client

response = client().chat.completions.create(
    model=MODELS["deepseek"],
    messages=[
        {"role": "system", "content": "You are a concise assistant."},
        {"role": "user", "content": "Summarize what an API gateway does in two sentences."},
    ],
)
print(response.choices[0].message.content)
print(response.usage)  # input, output and cached tokens are billed separately
