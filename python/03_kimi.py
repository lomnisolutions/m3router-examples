"""Call a Kimi (Moonshot) model through M3Router. Set the ID in config.py."""
from config import MODELS, client

response = client().chat.completions.create(
    model=MODELS["kimi"],
    messages=[{"role": "user", "content": "Write a Python function that checks if a string is a palindrome."}],
)
print(response.choices[0].message.content)
