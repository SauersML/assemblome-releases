# Keys and money

assemblome is free. The model that thinks for your agent mostly isn't: its company takes money for each answer. A key is a long password that says whose account pays.

## Which key

One of these is enough. The program sees by itself whose it is.

| Company | Where to get a key | A new agent starts with |
|---|---|---|
| Claude (Anthropic) | https://platform.claude.com/settings/keys | Claude Opus 5.5 |
| OpenAI | https://platform.openai.com/api-keys | GPT-6.2 Sol |
| Gemini (Google) | https://aistudio.google.com/apikey | Gemini 4 Carbon |
| OpenRouter, with models of many companies | https://openrouter.ai/keys | |

**A subscription is something else.** Claude Pro or Max and ChatGPT Plus or Pro are for the companies' own programs. A key needs its own account, and money on it. At Anthropic you buy credit for at least 5 dollars first (December 2026).

**No key at all** is needed for [a model on your own computer](#a-model-on-your-own-computer).

## What it costs

**You pay for what the model reads and for what it writes.** For each answer it reads the conversation so far again, though mostly at a much lower price. So a long conversation costs more for each answer than a new one, and an agent that uses many tools asks the model many times for one answer.

As a rough guide: with Claude Opus 5.5, a day with 30 messages in four sittings comes to about 5 dollars at first and about 15 after a week. We calculated that, it isn't from a real bill. While nobody writes and nothing is due, such as a reminder, it costs nothing.

- `/usage` shows what it was so far, and for how much of it the price isn't known.
- `/model` shows other models with their prices, and `/model claude-sonnet-5-5`, for example, changes to one. Nothing is forgotten. The first answer after that costs more, because the new model reads everything anew.

What the company's own page says is what counts.

## The limit for a day

With a key, a new agent has a limit of 20 dollars a day. Another number:

```
/settings set dollarsPerDay 5
```

When it is reached, whoever is at work finishes the step they are in. Then they wait until midnight, by the clock of your computer.

**It is a help, not a guarantee:**

- The last step can cost more than was left.
- If you write to your agent on such a day, it still answers. Each message that you still write may cost up to 5 more requests to the model, and at most 20 messages a day do that.
- **In 0.3.5 it doesn't stop a model whose price assemblome doesn't know, such as Claude Opus 5.6.** It then counts nothing, however much you spend. `/usage` tells you when a price isn't known. The next version mends that.
- It is for one home. An agent with a home of its own, such as heron, has a key and a limit of its own.
- Your agent can change it, like any other setting.
- If you began without a key and add one later, there is no limit until you set one.

**So set a limit at the company, too,** where you got the key. If you buy credit in advance, buy little, and leave automatic refilling off.

## Where the key is

In the file `provider-keys` in `~/.assemblome`, on Windows in `%USERPROFILE%\.assemblome`. Only your account on the computer can read it. That includes your agent, which can do what you can do.

If there is a key in your environment already, such as `ANTHROPIC_API_KEY`, or in a file `.env` in the folder where you start assemblome, it is used without a question.

```
/auth                   which keys are there, without showing them
/auth set openai-responses     put in another one; it isn't shown while you type
/auth remove anthropic         take one out
```

In place of `openai-responses`, which is OpenAI, write `anthropic`, `gemini` or `openrouter`.

### Another company

Your agent thinks with Claude and shall think with OpenAI from now on. First the key, then these, and start again:

```
/auth set openai-responses
/settings set agent.model gpt-6.2-sol
/settings set agent.provider openai-responses
/quit
```

## Never do this with a key

- **Never type or paste it as a message to your agent.** It then goes to the model's company and stays in the conversation. assemblome holds back some keys that it recognizes, but don't count on that.
- **Never put it into an issue, a picture of your screen, a chat or a public repository.**
- **Never give it to somebody who asks for it,** also not to somebody who says they are from assemblome.

**Did it happen?** Delete the key on the page where you got it, and make a new one. Nothing else helps, not even deleting the message. Then:

```
/auth set anthropic
```

## A model on your own computer

This costs nothing for each answer, and what you say goes to no company. Smaller models make more mistakes, above all with tools.

1. Start a program that runs models, such as [Ollama](https://ollama.com) or [LM Studio](https://lmstudio.ai), and load a model that can **use tools**. Ollama lists them at https://ollama.com/search?c=tools.
2. Give it a **context length of at least 16384**, in the settings of that program. Ollama takes less on most computers when nobody says a number, and with that your agent soon loses the thread.
3. Start assemblome. When it asks for a key, type `local`.

If it doesn't find your model, type the address in place of `local`, such as `http://127.0.0.1:5000`. We tried this with a stand-in for such programs, not with each of them.

The question comes only at the very first start. If your agent has a key already, write this into a file `wren.json`, with the name of your model, and start once with `assemblome wren.json`:

```json
{
  "name": "wren",
  "agent": {
    "name": "wren",
    "provider": "openai-compatible",
    "baseUrl": "http://127.0.0.1:11434/v1",
    "model": "qwen3:8b"
  }
}
```

The address is the one of Ollama. LM Studio has `http://127.0.0.1:1234/v1`.
