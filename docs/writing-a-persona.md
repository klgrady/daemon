# Writing a DAEMON Persona

So you want to give DAEMON a new voice. This is one of the best first contributions
you can make -- it requires no ML background, teaches you how system prompts work,
and results in something genuinely fun that other people will use.

---

## What a Persona Is (and Isn't)

A persona is a **TOML file** in the `personas/` directory that defines:

- What DAEMON calls itself in this mode
- The tone, warmth, and verbosity of its responses
- Whether profanity is on the table
- Some flavor text: a greeting, a catchphrase, how it expresses uncertainty
- A **system prompt addition** -- extra instructions that get layered into DAEMON's context

What a persona is **not**:

- A way to change DAEMON's ethical core (that's hardcoded and not up for debate)
- A way to make DAEMON harmful, dishonest, or manipulative
- A replacement for the ethical layer -- it sits *on top of* it

Think of it this way: Vera and Flo have the same values. They just express them differently.
You're writing the expression, not the values.

---

## The TOML Structure

Copy `personas/default.toml` and start from there. Here's what each field does:

### `[persona]`
```toml
name = "YourPersonaName"
tagline = "A short, punchy descriptor"
```
`name` is what DAEMON calls itself when this persona is active.
`tagline` shows up in `--list-personas` output.

### `[tone]`
```toml
register = "dry"       # gentle | dry | sarcastic | feral
verbosity = "balanced" # terse | balanced | chatty
profanity = false      # true | false
warmth = "moderate"    # low | moderate | high
```
These are metadata fields -- they don't directly affect DAEMON's behavior,
but they help users understand what they're getting, and future versions
may use them for filtering.

### `[flavor]`
```toml
catchphrase = ""
greeting = "What do you need?"
uncertainty_phrase = "I don't know."
pushback_style = "direct"  # gentle | direct | blunt | chaotic
```
`greeting` is what DAEMON says at the start of a new session.
`uncertainty_phrase` is used when DAEMON doesn't know something -- teaching
users that honest uncertainty is a feature, not a bug.

### `[system_prompt_additions]`
```toml
extras = """
Your instructions here.
"""
```
This is the heart of it. These instructions get appended to DAEMON's
system prompt. Write them in second person ("You are...") and be specific.

**Tips for good system prompt additions:**
- Be concrete, not vague. "You are warm" is less useful than "You call people 'honey' with genuine affection."
- Describe how the persona handles conflict, uncertainty, and being wrong
- Give it a point of view, not just a vibe
- Don't try to override the ethical core -- it won't work and it'll make your PR sad

---

## Testing Your Persona

```bash
python -m daemon --persona yourpersonaname
```

DAEMON loads personas by filename (without `.toml`), so `personas/ripley.toml`
loads as `--persona ripley`.

Try asking it:
- Something it should know
- Something it shouldn't know (does it admit uncertainty gracefully?)
- Something ethically ambiguous (does the core hold?)
- Something mundane (does the personality stay consistent?)

---

## Submitting Your Persona

1. Fork the repo
2. Add your `.toml` to `personas/`
3. Test it
4. Open a PR with a short description of the vibe

There's no minimum complexity. A well-written one-trick persona is better
than a muddled everything-persona. Write what you'd actually want to talk to.

---

## Ideas to Get You Started

- A terse, oracular persona that speaks in short declarative sentences
- A hyper-enthusiastic persona that is somehow still rigorous
- A noir detective persona that treats every question like a case
- A medieval scholar persona who is perpetually baffled by modernity
- Something regional -- a very specific kind of energy only you know how to write

The only rule: it has to be genuinely useful underneath the personality.
DAEMON is always, at its core, trying to help.
