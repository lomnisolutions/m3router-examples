# M3Router examples: many AI models from your existing OpenAI code

[M3Router](https://m3router.ai/) is an OpenAI-compatible API gateway. One key gives you many AI models. Each model is sourced from several providers, every call goes to the best price at or below the official list rate, and requests fail over automatically if a provider has problems.

If your code already uses an OpenAI SDK, switching takes three changes:

```python
from openai import OpenAI

client = OpenAI(
    api_key="YOUR_M3ROUTER_KEY",            # 1. your M3Router key
    base_url="https://m3router.ai/v1",      # 2. the M3Router base URL
)

response = client.chat.completions.create(
    model="LingxiNova-M3",                  # 3. any model enabled on your key
    messages=[{"role": "user", "content": "Hello"}],
)
print(response.choices[0].message.content)
```

Full guide: **[Quickstart](https://m3router.ai/quickstart.html)** · [Models](https://m3router.ai/models.html) · [Pricing](https://m3router.ai/pricing.html) · [FAQ](https://m3router.ai/faq.html)

## Setup

1. Sign up at [m3router.ai](https://m3router.ai/), create a key on the API Keys page and **select the models it can use** (a key can only call models you selected). The full key is shown once, so store it safely.
2. Export your key:
   ```bash
   export M3ROUTER_API_KEY=YOUR_API_KEY
   ```
3. Run an example:
   ```bash
   # Python
   cd python && pip install -r requirements.txt
   python 01_hello.py

   # Node.js
   cd node && npm install
   node hello.mjs

   # cURL
   ./curl/hello.sh LingxiNova-M3
   ```

## Choosing models

Model IDs change as new models are added, so **every model ID used in these examples is in one file per language**:

- Python: [`python/config.py`](python/config.py)
- Node.js: [`node/config.mjs`](node/config.mjs)

Edit the IDs there, or override them with environment variables (`M3ROUTER_MODEL`, `M3ROUTER_MODEL_DEEPSEEK`, `M3ROUTER_MODEL_KIMI`, `M3ROUTER_MODEL_GLM`). The current list of models is on the [Models page](https://m3router.ai/models.html) and in your console.

`LingxiNova-M3` is one of M3Router's **M Series** smart-routing models: each request is checked for difficulty, routine work runs on cost-efficient models and hard requests move up to a flagship model. Call a specific model if you need the same model on every call.

## Examples

| File | What it shows |
|---|---|
| `python/01_hello.py` | First call |
| `python/02_deepseek.py` | A DeepSeek model, and reading token usage |
| `python/03_kimi.py` | A Kimi (Moonshot) model |
| `python/04_glm.py` | A GLM (Zhipu) model |
| `python/05_compare_models.py` | One prompt across every model in `config.py`, changing only `model` |
| `python/06_streaming.py` | Streaming responses |
| `python/07_no_code_change.py` | Point unmodified OpenAI code at M3Router with environment variables |
| `node/hello.mjs` | First call with the OpenAI Node SDK |
| `node/compare-models.mjs` | Every model in `config.mjs` side by side |
| `curl/hello.sh` | Raw HTTP request |

## Already have OpenAI code? Try it without editing

The OpenAI SDKs read their base URL and key from the environment:

```bash
export OPENAI_BASE_URL=https://m3router.ai/v1
export OPENAI_API_KEY=$M3ROUTER_API_KEY
```

Then change only the `model` string in your code. This also works for most tools with an "OpenAI-compatible" provider setting: use the base URL `https://m3router.ai/v1` and your M3Router key.

## Pricing and caching

Pay-as-you-go prepaid credit in USD, billed per 1M tokens, with input, output, cache read and cache write measured separately. No contract, no monthly fee, no minimum top-up. Current rates are on the [Pricing page](https://m3router.ai/pricing.html).

Caching is automatic. Keep the stable part of your prompt (system prompt, documents, tool definitions) at the start and unchanged between calls to get more cache hits, which are billed at the lower cache-read rate.

## Errors

| Status | Meaning | What to do |
|---|---|---|
| 401 | Invalid or missing API key | Check the `Authorization: Bearer <key>` header and that the key isn't disabled |
| 402 | Insufficient balance | Add credit in the console |
| 429 | Rate limit or key's daily limit | Lower concurrency; email info@m3router.ai for higher limits |
| 500 | Server error | Retry; if it persists, email the `X-Request-ID` response header |

Upstream 429s and 500s are usually handled for you: M3Router switches the request to a backup provider within the same call.

## Data and privacy

Prompts and completions are processed in memory, not stored and not used for training. Requests are served by model providers in their own data centers, currently in China, so don't send personal, regulated or sensitive data. See the [FAQ](https://m3router.ai/faq.html) and [Terms of Service](https://m3router.ai/terms.html), section 6.4.

## Support

Email info@m3router.ai. M3Router is operated by Lomni Solutions, Inc.

## License

MIT
