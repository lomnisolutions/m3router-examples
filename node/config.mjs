// All model IDs and connection settings live here.
// Model IDs change as new models are added. Check https://m3router.ai/models.html
// or your console, and edit the values below (or override them with env vars).
// Each model must also be selected on your API key in the console.
import OpenAI from "openai";

export const MODELS = {
  default: process.env.M3ROUTER_MODEL ?? "LingxiNova-M3", // M Series smart-routing model
  deepseek: process.env.M3ROUTER_MODEL_DEEPSEEK ?? "deepseek-flash",
  kimi: process.env.M3ROUTER_MODEL_KIMI ?? "kimi-k3",
  glm: process.env.M3ROUTER_MODEL_GLM ?? "glm-5.3-flash",
};

export const client = new OpenAI({
  apiKey: process.env.M3ROUTER_API_KEY,
  baseURL: process.env.M3ROUTER_BASE_URL ?? "https://m3router.ai/v1",
});
