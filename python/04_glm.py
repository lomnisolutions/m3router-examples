"""Call a GLM (Zhipu) model through M3Router. Set the ID in config.py."""
from config import MODELS, client

response = client().chat.completions.create(
    model=MODELS["glm"],
    messages=[{"role": "user", "content": "Translate to French: The meeting moved to Thursday."}],
)
print(response.choices[0].message.content)
