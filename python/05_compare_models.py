"""Send the same prompt to every model in config.py by changing only the model name."""
import time

from config import MODELS, client

PROMPT = "In one sentence, why do API responses use pagination?"
c = client()

for name, model in MODELS.items():
    start = time.time()
    try:
        r = c.chat.completions.create(model=model, messages=[{"role": "user", "content": PROMPT}])
    except Exception as e:  # e.g. the model isn't selected on your key
        print(f"--- {name} ({model}): error: {e}\n")
        continue
    u = r.usage
    print(f"--- {name} ({model}, {time.time() - start:.1f}s, {u.prompt_tokens} in / {u.completion_tokens} out)")
    print(r.choices[0].message.content.strip(), "\n")
