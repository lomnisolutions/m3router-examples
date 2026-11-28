"""All model IDs and connection settings live here.

Model IDs change as new models are added. Check the Models page
(https://m3router.ai/models.html) or your console, and edit the values below.
Each model must also be selected on your API key in the console.

You can also override any value with an environment variable, for example:
    export M3ROUTER_MODEL_KIMI=some-new-kimi-id
"""
import os

API_KEY = os.environ.get("M3ROUTER_API_KEY", "YOUR_API_KEY")
BASE_URL = os.environ.get("M3ROUTER_BASE_URL", "https://m3router.ai/v1")

MODELS = {
    "default": os.environ.get("M3ROUTER_MODEL", "LingxiNova-M3"),  # M Series smart-routing model
    "deepseek": os.environ.get("M3ROUTER_MODEL_DEEPSEEK", "deepseek-flash"),
    "kimi": os.environ.get("M3ROUTER_MODEL_KIMI", "kimi-k3"),
    "glm": os.environ.get("M3ROUTER_MODEL_GLM", "glm-5.3-flash"),
}


def client():
    from openai import OpenAI

    return OpenAI(api_key=API_KEY, base_url=BASE_URL)
