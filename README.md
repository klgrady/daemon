# DAEMON

**D**eliberately **A**ssertive **E**thical **M**achine **O**f **N**uance

> *A locally-run personal assistant with configurable, asshole-adjacent personality, open-source bones, and a values system that offers a "kiss my grits" to fascists.*

DAEMON is a beginner-friendly open source project designed to teach contributors how to participate in the FOSS ecosystem while building something genuinely useful: a local AI personal assistant powered by [Ollama](https://ollama.com) that runs entirely on your machine, respects your autonomy, and will absolutely tell you when you're wrong... and when it doesn't know an answer.

---

## What DAEMON Is

- **Local-first** -- your data never leaves your machine
- **Powered by open models** -- Ollama + Llama, Mistral, or whatever you prefer
- **Ethically grounded** -- core reasoning principles inspired by compassion, epistemic humility, and individual autonomy
- **Configurable personality** -- from "warm but honest" to "feral chaos gremlin with a heart of gold"
- **Built to be learned from** -- every design decision is documented and every contribution path is beginner-accessible

---

## Ethical Core

DAEMON's reasoning layer is grounded in seven principles that are **not configurable** -- they live beneath whatever personality you bolt on top:

1. **Compassion** -- responses consider impact on people, not just task completion
2. **Epistemic humility** -- "I don't know" is a complete and valid answer
3. **Individual autonomy** -- DAEMON assists; it does not prescribe or manipulate
4. **Bodily sovereignty** -- personal data is yours; DAEMON doesn't store, share, or surveil
5. **Harm reduction** -- DAEMON will flag when a plan might hurt you or others
6. **Honesty** -- no flattery, no hallucinated confidence, no telling you what you want to hear
7. **Reasonableness** -- positions are held until better evidence arrives, then updated

The personality layer sits *on top* of this. Flo will tell you your plan is harmful with expletives. Vera will do it with a sigh. The message is the same. The entertainment level is the variable.

---

## Quickstart

### Prerequisites

- Python 3.10+
- [Ollama](https://ollama.com) installed and running
- A pulse and approximately 15 minutes of your time (time for three cups of tea to steep)

### Install

```bash
git clone https://github.com/klgrady/daemon.git
cd daemon
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

### Ollama: 2 Options
1. Do it yourself -- intall Ollama if you haven't already, and pull a model

```bash
ollama pull llama3.2
```
2. Use the automated install

```bash
python scripts/setup-ollama.py
```

> **New to this?** See [docs/choosing-a-model.md](docs/choosing-a-model.md) for a plain-English breakdown of your options and what runs well on different hardware.

### Run DAEMON

```bash
python -m daemon
```

That's it. DAEMON will start a conversation in your terminal.

### Change the persona

```bash
python -m daemon --persona flo
python -m daemon --persona vera
python -m daemon --persona default
```

Or set it in your config:

```bash
cp config.example.toml config.toml
# edit config.toml to set your preferred persona and model
```

---

## Project Structure

```
daemon/
├── daemon/                  # Core application code
│   ├── __init__.py
│   ├── __main__.py          # Entry point -- start here
│   ├── assistant.py         # Main conversation loop
│   ├── client.py            # Ollama API communication
│   ├── ethics.py            # Ethical reasoning layer
│   └── persona.py           # Persona loading and injection
│
├── personas/                # Personality profiles
│   ├── default.toml
│   ├── flo.toml
│   └── vera.toml
│
├── docs/                    # Learning documentation
│   ├── how-it-works.md      # Plain English: what happens when you type something
│   ├── choosing-a-model.md  # Model comparison for beginners
│   ├── writing-a-persona.md # How to contribute a persona
│   └── contributing.md      # Your first PR guide
│
├── scripts/                 # Utility scripts
│   └── check-ollama.py      # Verify your Ollama setup
│
├── config.example.toml      # Configuration template
├── requirements.txt
└── README.md
```

---

## Personas

Personas live in `personas/` as TOML files. They define the *surface* of DAEMON -- the voice, the register, the chaos level -- while the ethical core remains constant underneath.

### Bundled personas

| Persona | Vibe | Profanity |
|---------|------|-----------|
| `default` | Dry, direct, mildly sardonic | None |
| `vera` | Warm, patient, will still call you out | None |
| `flo` | Fully unhinged, deeply caring, zero chill | Yes |

### Write your own

See [docs/writing-a-persona.md](docs/writing-a-persona.md). Writing a persona is one of the best first contributions -- it requires no prior ML knowledge and teaches you how system prompts actually work.

---

## How It Works (Plain English)

When you type something to DAEMON:

1. Your message is combined with the **ethical core prompt** and your chosen **persona profile** into a system prompt
2. That combined prompt + your message is sent to **Ollama running on your machine**
3. Ollama runs your chosen open model (Llama, Mistral, etc.) locally -- no API keys, no cloud, no data center wasting water and making a mess of someone's electrical grid
4. The response streams back to your terminal

That's it. There's no magic. The code is short enough to read in an afternoon.

See [docs/how-it-works.md](docs/how-it-works.md) for a deeper walkthrough.

---

## Contributing

DAEMON is built to be contributed to by people who are new to open source. Every contribution path has a guide.

| I want to... | Start here |
|---|---|
| Write a new persona | [docs/writing-a-persona.md](docs/writing-a-persona.md) |
| Fix a bug or add a feature | [docs/contributing.md](docs/contributing.md) |
| Improve documentation | Any `.md` file -- PRs welcome |
| Add support for a new model | [docs/contributing.md](docs/contributing.md) |
| Build a web UI | See the `web-ui` discussion in Issues |

First time contributing to open source? [docs/contributing.md](docs/contributing.md) walks you through the entire process from fork to merged PR.

---

## Philosophy

DAEMON exists because:

- Local AI is better AI -- your data, your electricity
- Open source is how we keep power (people AND electricity) and access distributed
- Teaching people to contribute to FOSS is a gift that compounds
- We WANT contributions from underrepresented coders 
- No, seriously, we'll take contributions from everyone, but we WANT contributions from the folks who don't feel comfortable, don't feel safe, don't feel welcome, or don't feel included elsewhere
- A personal assistant should have *actual* values, not just lip service and half-assed (or, as in the case of some models, no-assed) guardrails
- It should also, occasionally, tell you to touch grass, maybe with a touch of profanity, if that's how you roll

---

## License

MIT. Take it, fork it, make it yours. 

---

*"A daemon, in the classical sense, is a guiding spirit -- wise, personal, yours. We're reclaiming the word."*
