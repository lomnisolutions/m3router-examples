// Your first M3Router call with the official OpenAI Node SDK.
import { client, MODELS } from "./config.mjs";

const response = await client.chat.completions.create({
  model: MODELS.default,
  messages: [{ role: "user", content: "Hello" }],
});
console.log(response.choices[0].message.content);
