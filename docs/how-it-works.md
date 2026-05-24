# How DAEMON Works (Plain English)

You don't need to understand any of this to *use* DAEMON.
But if you want to contribute -- or just satisfy your curiosity -- here's what's
actually happening when you have a conversation.

---

## The Big Picture

DAEMON is a wrapper around a local language model. That's it.
There's no magic. There's no cloud. There's no one watching.

When you type something, DAEMON:

1. Builds a **system prompt** from the ethical core + your chosen persona
2. Sends that system prompt + your message to **Ollama** running on your machine
3. Ollama runs the model locally and streams a response back
4. DAEMON prints the response to your terminal

Let's go deeper on each step.

---

## Step 1: Building the System Prompt

A **system prompt** is a set of instructions that tells the model how to behave.
It's not part of the conversation you see -- it's context that the model always has
in the background.

DAEMON's system prompt has two layers:

**Layer 1: The Ethical Core** (`daemon/ethics.py`)

This never changes. It contains the seven principles that ground DAEMON's reasoning:
compassion, epistemic humility, individual autonomy, bodily sovereignty, harm reduction,
honesty, and reasonableness. These are the instructions that make DAEMON *DAEMON*,
regardless of what persona is active.

**Layer 2: The Persona** (`personas/*.toml`)

This is the personality layer. It adds flavor text, tone instructions, and specific
behavioral guidance on top of the ethical core. Flo and Vera read the same underlying
instructions -- they just have different instructions about *how to express them*.

The final system prompt looks roughly like:

```
[ethical core instructions]

[persona-specific instructions]
```

---

## Step 2: Talking to Ollama

Ollama runs a local HTTP server (usually at `http://localhost:11434`).
DAEMON sends it a POST request to `/api/chat` with:

- The model name you've configured
- The system prompt
- Your conversation history
- Your new message

This is all JSON over HTTP -- no special SDK required, no magic.
You can look at `daemon/client.py` and read every line of it in about ten minutes.

---

## Step 3: The Model Runs Locally

The model (Llama, Mistral, or whatever you've pulled with Ollama) runs entirely
on your machine. The weights are files on your disk. The computation happens on
your CPU or GPU.

Nothing leaves your computer. No API keys. No accounts. No one else's servers.

---

## Step 4: The Response Streams Back

Ollama supports streaming -- sending the response token by token as it's generated,
rather than waiting for the whole thing. DAEMON uses this to print the response
as it arrives, so you see it appearing in real time rather than waiting.

---

## Conversation History

DAEMON keeps the conversation history in memory for the duration of your session.
Each time you send a new message, the full history goes to Ollama too -- that's
how the model knows what you've been talking about.

This history is **not saved to disk** by default. When you close DAEMON, the
conversation is gone. (Future contributors: this is a great feature to add!)

---

## What DAEMON Is Not

- A fine-tuned model -- DAEMON doesn't train anything. It just prompts.
- A RAG system -- it doesn't search documents (yet -- another good contribution area)
- Persistent -- it doesn't remember you between sessions by default
- Opinionated about your model -- swap in whatever Ollama supports

---

## The Code, Module by Module

| File | What it does |
|---|---|
| `daemon/__main__.py` | Entry point. Parses args, starts the loop. |
| `daemon/assistant.py` | The main conversation loop. Read this first. |
| `daemon/client.py` | HTTP calls to Ollama. Very short. Very readable. |
| `daemon/ethics.py` | The ethical core prompt. The soul of the thing. |
| `daemon/persona.py` | Loads and validates persona TOML files. |

Start with `assistant.py`. It's where everything connects.
