# Choosing a Model

DAEMON works with any model that Ollama supports. Here's a plain-English
breakdown of your options and what actually runs well on different hardware.

---

## The Short Version

| Your situation | Recommended model |
|---|---|
| Modern machine, 16GB+ RAM | `llama3.2` or `llama3.3` |
| Older machine or 8GB RAM | `mistral` or `llama3.2:1b` |
| Want to try something different | See the list below |
| Have a GPU | Any of the above, but faster |

---

## Pulling a Model

```bash
ollama pull modelname
```

List what you have:

```bash
ollama list
```

---

## Recommended Models

### llama3.2 (default recommendation)
**Size:** ~2GB (3B) or ~5GB (8B)
**Good for:** General conversation, reasoning, most tasks
**Hardware:** Runs on most modern machines
**Note:** Guardrails will resist snark and especially curse words

```bash
ollama pull llama3.2
```

### llama3.3
**Size:** ~43GB (70B)
**Good for:** More nuanced reasoning, better at following complex instructions
**Hardware:** Needs substantial RAM/VRAM -- probably skip this one on a laptop
**Note:** Guardrails will resist snark and especially curse words

```bash
ollama pull llama3.3
```

### mistral
**Size:** ~4GB
**Good for:** Fast responses, lower hardware requirements
**Hardware:** Good option if llama3.2 feels slow on your machine, or if you want the Flo persona

```bash
ollama pull mistral
```

### phi3
**Size:** ~2GB
**Good for:** Very fast, surprisingly capable for the size
**Hardware:** Great for older machines or quick testing

```bash
ollama pull phi3
```

---

## How to Tell If a Model Is Working Well

Ask DAEMON something it shouldn't know (a recent event, something obscure).
A good model will say "I don't know" or express uncertainty.
A model that confidently makes things up is **hallucinating** --
it's a known limitation of language models, not a DAEMON bug.

DAEMON's ethical core instructs it to express uncertainty honestly,
but the underlying model's behavior still matters. If your model hallucinates
a lot, try a different one.

---

## Swapping Models Mid-Conversation

You can't swap models mid-conversation, but you can restart DAEMON with a different model:

```bash
python -m daemon --model mistral
```

Or set it permanently in your `config.toml`.
