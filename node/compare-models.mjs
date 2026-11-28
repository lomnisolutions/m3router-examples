// Same prompt to every model in config.mjs. Only the model name changes.
import { client, MODELS } from "./config.mjs";

for (const [name, model] of Object.entries(MODELS)) {
  try {
    const r = await client.chat.completions.create({
      model,
      messages: [{ role: "user", content: "Name one use for a hash map, in one sentence." }],
    });
    console.log(`--- ${name} (${model})\n${r.choices[0].message.content.trim()}\n`);
  } catch (err) {
    console.log(`--- ${name} (${model}): error: ${err.message}\n`);
  }
}
