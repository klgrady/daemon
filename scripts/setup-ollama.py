#!/usr/bin/env python3
"""
scripts/setup-ollama.py

Interactive setup helper for Ollama + DAEMON.
Installs Ollama if missing, checks for models, and offers to pull one.
"""

import os
import platform
import shutil
import subprocess
import sys

OLLAMA_HOST = "http://localhost:11434"

RECOMMENDED_MODELS = [
    ("llama3.2", "~2GB", "General-purpose, good balance of quality and speed (not compatible with Flo persona)"),
    ("llama3.2:1b", "~1GB", "Lighter variant, good for 8GB machines (not compatible with Flo persona)"),
    ("mistral", "~4GB", "Fast responses, lower hardware requirements"),
    ("phi3", "~2GB", "Very fast, surprisingly capable for the size"),
    ("llama3.3", "~43GB", "70B model, needs serious hardware (not compatible with Flo persona)"),
]


def print_header(text: str) -> None:
    print(f"\n{'─' * 60}")
    print(f"  {text}")
    print(f"{'─' * 60}\n")


def command_exists(cmd: str) -> bool:
    """Check whether a command is available on PATH."""
    return shutil.which(cmd) is not None


def install_ollama() -> bool:
    """Attempt to install Ollama. Returns True on success."""
    system = platform.system().lower()

    if system == "linux":
        print("  Installing Ollama via the official install script...")
        print("  Running: curl -fsSL https://ollama.com/install.sh | sh\n")
        try:
            result = subprocess.run(
                ["sh", "-c", "curl -fsSL https://ollama.com/install.sh | sh"],
                check=True,
            )
            return result.returncode == 0
        except subprocess.CalledProcessError as e:
            print(f"\n  Installation failed (exit code {e.returncode}).")
            return False
        except FileNotFoundError:
            print("\n  Could not run the install script. Is curl installed?")
            return False

    elif system == "darwin":
        # macOS: prefer Homebrew if available, otherwise point to the website
        if command_exists("brew"):
            print("  Installing Ollama via Homebrew...")
            print("  Running: brew install ollama\n")
            try:
                result = subprocess.run(["brew", "install", "ollama"], check=True)
                return result.returncode == 0
            except subprocess.CalledProcessError:
                print("\n  Homebrew installation failed.")
                return False
        else:
            print("  On macOS, the easiest install method is Homebrew:")
            print("    brew install ollama")
            print("\n  Or download from: https://ollama.com/download")
            return False

    elif system == "windows":
        print("  On Windows, download the installer from:")
        print("    https://ollama.com/download")
        print("\n  Run the installer, then re-run this script.")
        return False

    else:
        print(f"  Unsupported platform: {system}")
        print("  Visit https://ollama.com/download for install instructions.")
        return False


def ensure_ollama_running() -> bool:
    """Check if Ollama is responding. If not, try to start it."""
    import httpx

    try:
        httpx.get(f"{OLLAMA_HOST}/api/tags", timeout=5).raise_for_status()
        return True
    except Exception:
        pass

    # Try to start ollama serve in the background
    print("  Ollama isn't responding. Attempting to start it...")
    try:
        subprocess.Popen(
            ["ollama", "serve"],
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
        )
    except Exception:
        print("  Could not start Ollama automatically.")
        print("  Please run `ollama serve` in another terminal, then re-run this script.")
        return False

    # Give it a moment to come up
    import time

    for _ in range(10):
        time.sleep(1)
        try:
            httpx.get(f"{OLLAMA_HOST}/api/tags", timeout=3).raise_for_status()
            print("  Ollama is now running. ✓\n")
            return True
        except Exception:
            continue

    print("  Ollama did not start in time.")
    print("  Please run `ollama serve` in another terminal, then re-run this script.")
    return False


def get_installed_models() -> list[str]:
    """Return list of installed model names via the Ollama API."""
    import httpx

    try:
        resp = httpx.get(f"{OLLAMA_HOST}/api/tags", timeout=5)
        resp.raise_for_status()
        return [m["name"] for m in resp.json().get("models", [])]
    except Exception:
        return []


def pull_model(model_name: str) -> bool:
    """Pull a model using the ollama CLI (streams progress to terminal)."""
    print(f"\n  Pulling {model_name}... (this may take a while)\n")
    try:
        result = subprocess.run(["ollama", "pull", model_name])
        return result.returncode == 0
    except FileNotFoundError:
        print("  Could not find the `ollama` command.")
        return False


def prompt_for_model(installed: list[str]) -> str | None:
    """Show recommended models and ask the user to pick one. Returns None to skip."""
    print("  Recommended models:\n")
    print(f"    {'#':<4} {'Model':<16} {'Size':<8} Description")
    print(f"    {'─'*4} {'─'*16} {'─'*8} {'─'*36}")

    for i, (name, size, desc) in enumerate(RECOMMENDED_MODELS, 1):
        marker = " ✓" if any(name in m for m in installed) else ""
        print(f"    {i:<4} {name:<16} {size:<8} {desc}{marker}")

    print(f"\n    (Models marked ✓ are already installed)")
    print()

    while True:
        choice = input("  Enter a number to install, or 'n' to skip: ").strip().lower()

        if choice in ("n", "no", "none", "skip", ""):
            return None

        try:
            idx = int(choice) - 1
            if 0 <= idx < len(RECOMMENDED_MODELS):
                return RECOMMENDED_MODELS[idx][0]
            else:
                print("  Invalid number. Try again.")
        except ValueError:
            # Maybe they typed a model name directly
            if choice.replace(":", "").replace(".", "").isalnum():
                return choice
            print("  Invalid input. Enter a number, a model name, or 'n' to skip.")


def main() -> None:
    print_header("DAEMON — Ollama Setup Helper")

    # Step 1: Check if Ollama is installed
    print("  [1/3] Checking for Ollama installation...")
    if command_exists("ollama"):
        print("  Ollama is installed. ✓\n")
    else:
        print("  Ollama is not installed.\n")
        answer = input("  Would you like to install it now? [Y/n] ").strip().lower()
        if answer in ("", "y", "yes"):
            if not install_ollama():
                print("\n  Setup cannot continue without Ollama.")
                sys.exit(1)
            # Verify it's now available
            if not command_exists("ollama"):
                print("\n  Ollama was installed but isn't on PATH yet.")
                print("  You may need to open a new terminal. Then re-run this script.")
                sys.exit(1)
            print("\n  Ollama installed successfully. ✓\n")
        else:
            print("\n  Ollama is required for DAEMON. Install it from https://ollama.com")
            sys.exit(0)

    # Step 2: Ensure Ollama is running and check models
    print("  [2/3] Checking Ollama status and installed models...")
    if not ensure_ollama_running():
        sys.exit(1)

    installed = get_installed_models()
    if installed:
        print(f"  Found {len(installed)} installed model(s):")
        for m in installed:
            print(f"    - {m}")
        print()
    else:
        print("  No models installed yet.\n")

    # Step 3: Offer to install a model
    print("  [3/3] Model installation")
    model = prompt_for_model(installed)

    if model is None:
        print("\n  Skipping model installation.")
    else:
        if not pull_model(model):
            print(f"\n  Failed to pull {model}.")
            sys.exit(1)
        print(f"\n  Model '{model}' is ready. ✓")

    # Done
    print_header("Setup complete!")
    print("  You can now run DAEMON with:\n")
    print("    python -m daemon\n")
    if model:
        print(f"  Using model: {model}")
        print(f"  (Set this in config.toml under [daemon] model = \"{model}\")\n")


if __name__ == "__main__":
    main()
