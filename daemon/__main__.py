"""
daemon/__main__.py

Entry point. Parses arguments, checks Ollama, loads persona, starts the loop.
"""

import argparse
import sys
from pathlib import Path

from .assistant import Assistant
from .client import OllamaClient
from .persona import load_persona, list_personas

# Try to load config; fall back to defaults
try:
    try:
        import tomllib
    except ImportError:
        import tomli as tomllib  # type: ignore

    config_path = Path(__file__).parent.parent / "config.toml"
    if config_path.exists():
        with open(config_path, "rb") as f:
            _config = tomllib.load(f)
    else:
        _config = {}
except Exception:
    _config = {}

_daemon_config = _config.get("daemon", {})
_ollama_config = _config.get("ollama", {})

DEFAULT_PERSONA = _daemon_config.get("persona", "default")
DEFAULT_MODEL = _daemon_config.get("model", "llama3.2")
DEFAULT_HOST = _ollama_config.get("host", "http://localhost:11434")
DEFAULT_TIMEOUT = _ollama_config.get("timeout", 60)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        prog="daemon",
        description="DAEMON -- a locally-run personal assistant with configurable personality",
    )
    parser.add_argument(
        "--persona",
        default=DEFAULT_PERSONA,
        help=f"Persona to use (default: {DEFAULT_PERSONA}). Use --list-personas to see options.",
    )
    parser.add_argument(
        "--model",
        default=DEFAULT_MODEL,
        help=f"Ollama model to use (default: {DEFAULT_MODEL})",
    )
    parser.add_argument(
        "--host",
        default=DEFAULT_HOST,
        help=f"Ollama host (default: {DEFAULT_HOST})",
    )
    parser.add_argument(
        "--list-personas",
        action="store_true",
        help="List available personas and exit",
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()

    if args.list_personas:
        print("Available personas:")
        for name in sorted(list_personas()):
            try:
                p = load_persona(name)
                print(f"  {name:<12}  {p.tagline}")
            except Exception:
                print(f"  {name:<12}  (could not load)")
        sys.exit(0)

    # Check Ollama
    client = OllamaClient(host=args.host, timeout=DEFAULT_TIMEOUT)
    if not client.check_connection():
        print(
            f"\nError: Cannot connect to Ollama at {args.host}\n"
            "Make sure Ollama is running: https://ollama.com\n"
            "Then try: ollama serve\n",
            file=sys.stderr,
        )
        sys.exit(1)

    # Check model
    available_models = client.list_models()
    if not any(args.model in m for m in available_models):
        print(
            f"\nError: Model '{args.model}' not found.\n"
            f"Pull it with: ollama pull {args.model}\n"
            f"Available models: {', '.join(available_models) or 'none'}\n",
            file=sys.stderr,
        )
        sys.exit(1)

    # Load persona
    try:
        persona = load_persona(args.persona)
    except FileNotFoundError as e:
        print(f"\nError: {e}\n", file=sys.stderr)
        sys.exit(1)

    # Start
    assistant = Assistant(model=args.model, persona=persona, client=client)

    print(f"\nDAEMON [{persona.name}] -- {args.model}")
    print("Type 'quit' or Ctrl+C to exit. Type 'reset' to clear conversation history.\n")
    print(f"{persona.name}: {persona.greeting}\n")

    while True:
        try:
            user_input = input("You: ").strip()
        except (KeyboardInterrupt, EOFError):
            print("\nGoodbye.")
            break

        if not user_input:
            continue

        if user_input.lower() in ("quit", "exit", "q"):
            print("Goodbye.")
            break

        if user_input.lower() == "reset":
            assistant.reset()
            print(f"{persona.name}: Conversation cleared. Fresh start.\n")
            continue

        print(f"\n{persona.name}: ", end="")
        assistant.chat(user_input)
        print()


if __name__ == "__main__":
    main()
