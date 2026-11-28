"""Stream tokens as they are generated."""
from config import MODELS, client

stream = client().chat.completions.create(
    model=MODELS["default"],
    messages=[{"role": "user", "content": "Count from 1 to 10, one number per line."}],
    stream=True,
)
for chunk in stream:
    if chunk.choices and chunk.choices[0].delta.content:
        print(chunk.choices[0].delta.content, end="", flush=True)
print()
