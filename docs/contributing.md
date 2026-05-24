# Contributing to DAEMON

Welcome. We're glad you're here.

This guide assumes you're **new to open source contribution**. If you've done this
before, skip to [the short version](#the-short-version).

---

## What We're Building

DAEMON is a teaching project first, a useful tool second. That means:

- Code should be readable over clever
- Documentation is a first-class contribution
- "I don't know how to do this yet" is a valid starting point -- give it a shot and see what happens!
- We don't gatekeep on experience level
- If you use genAI to assist you in coding, you MUST verify the code fits the style guide, is well-constructed, is readable, and passes all tests

---

## Before You Start

Make sure you can run DAEMON locally. If you can't, that's a bug -- open an issue.

---

## Types of Contributions

### 🟢 Great for beginners

**Write a persona**
No ML knowledge required. Teaches you how system prompts work.
See [docs/writing-a-persona.md](writing-a-persona.md).

**Improve documentation**
If something confused you, fix it for the next person. That's a real contribution.

**Report a bug**
Detailed bug reports with steps to reproduce are genuinely valuable.

**Test on your hardware**
Try different models, different operating systems, different Python versions.
Tell us what works and what doesn't.

### 🟡 Intermediate

**Add a CLI feature**
Things like `--list-personas`, `--version`, conversation history export.

**Improve error messages**
When Ollama isn't running, when a persona file is malformed, etc.
Good error messages are a form of documentation.

**Add model documentation**
Update `docs/choosing-a-model.md` with your experience running specific models.

### 🔴 More involved

**Web UI**
A simple interface using FastAPI + HTMX or similar. See the web-ui Issue for discussion.

**Conversation persistence**
Optional save/load of conversation history.

**Plugin/tool system**
Letting DAEMON call local tools (calculator, calendar, search, etc.).

---

## Your First PR: Step by Step

### 1. Fork the repository

On GitHub, click **Fork** in the top right. This creates your own copy.

### 2. Clone your fork

```bash
git clone https://github.com/YOUR_USERNAME/daemon.git
cd daemon
```

### 3. Create a branch

```bash
git checkout -b my-contribution-name
```

Use a descriptive name: `add-vera-persona`, `fix-ollama-timeout`, `improve-readme-install`.

### 4. Make your changes

Write code, edit docs, add a persona -- whatever you're contributing.

### 5. Test it

```bash
python -m daemon
```

Make sure it still works. If you added a feature, make sure the feature works.

### 6. Commit your changes

```bash
git add .
git commit -m "Add ripley persona: terse, no-nonsense, deeply competent"
```

Write a commit message that describes *what* and *why*, not just *what*.

### 7. Push to your fork

```bash
git push origin my-contribution-name
```

### 8. Open a Pull Request

On GitHub, you'll see a banner prompting you to open a PR. Click it.

Write a short description:
- What does this change?
- Why?
- Anything reviewers should know?

---

## Code Style

- Python 3.10+
- Format with `black` (run `black .` before committing)
- Type hints where they add clarity
- Comments that explain *why*, not *what*
- No magic. If it's clever, it should be obviously clever.

---

## The Short Version

1. Fork → clone → branch
2. Make your change
3. Test it
4. `git add . && git commit -m "description" && git push`
5. Open PR on GitHub

---

## Questions

Open an Issue. There are no dumb questions here -- if you're confused, the docs
probably need improving, and that's on us.
