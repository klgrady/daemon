#!/usr/bin/env python3
"""
scripts/check-ollama.py

Run this to verify your Ollama setup before using DAEMON.
"""

import sys
import httpx

OLLAMA_HOST = "http://localhost:11434"


def check():
    print("Checking Ollama setup...\n")

    # Check connection
    print(f"  Connecting to {OLLAMA_HOST}... ", end="")
    try:
        response = httpx.get(f"{OLLAMA_HOST}/api/tags", timeout=5)
        response.raise_for_status()
        print("✓")
    except httpx.ConnectError:
        print("✗")
        print(f"\n  Cannot connect to Ollama at {OLLAMA_HOST}")
        print("  Is Ollama running? Try: ollama serve")
        sys.exit(1)
    except Exception as e:
        print(f"✗ ({e})")
        sys.exit(1)

    # List models
    models = [m["name"] for m in response.json().get("models", [])]
    if models:
        print(f"\n  Available models:")
        for m in models:
            print(f"    - {m}")
    else:
        print("\n  No models found.")
        print("  Pull one with: ollama pull llama3.2")
        print("  See docs/choosing-a-model.md for more options.")
        sys.exit(1)

    print("\n✓ Ollama is ready. You can run DAEMON with: python -m daemon\n")


if __name__ == "__main__":
    check()
