"""
daemon/client.py

HTTP communication with the local Ollama server.
This is intentionally simple and readable -- no magic.
"""

import json
from typing import Generator
import httpx

"""
We're using a class here to close over host and timeout, keeping call
signatures clean. A valid alternative is a module of functions that
accept a config dict — less overhead, equally readable.
Neither is wrong. Pick the pattern that makes sense to you and your team.
Good first discussion: when does OO programming make sense -- when is it worth
the trade-offs?
"""

class OllamaClient:
    """
    A minimal client for the Ollama local API.
    
    The full Ollama API docs are at: https://github.com/ollama/ollama/blob/main/docs/api.md
    We're only using /api/chat here. Read this class and you'll understand
    exactly what's happening on the wire.
    """

    def __init__(self, host: str = "http://localhost:11434", timeout: int = 60):
        self.host = host.rstrip("/")
        self.timeout = timeout

    def check_connection(self) -> bool:
        """Return True if Ollama is reachable."""
        try:
            response = httpx.get(f"{self.host}/api/tags", timeout=5)
            return response.status_code == 200
        except (httpx.ConnectError, httpx.TimeoutException):
            return False

    def list_models(self) -> list[str]:
        """Return the names of locally available models."""
        response = httpx.get(f"{self.host}/api/tags", timeout=10)
        response.raise_for_status()
        return [m["name"] for m in response.json().get("models", [])]

    def chat_stream(
        self,
        model: str,
        system_prompt: str,
        messages: list[dict],
    ) -> Generator[str, None, None]:
        """
        Send a chat request to Ollama and stream the response token by token.
        
        Args:
            model: The Ollama model name (e.g. "llama3.2")
            system_prompt: The combined ethical core + persona instructions
            messages: Conversation history as list of {"role": ..., "content": ...} dicts
        
        Yields:
            Response text tokens as they arrive
        """
        payload = {
            "model": model,
            "system": system_prompt,
            "messages": messages,
            "stream": True,
        }

        with httpx.stream(
            "POST",
            f"{self.host}/api/chat",
            json=payload,
            timeout=self.timeout,
        ) as response:
            response.raise_for_status()
            for line in response.iter_lines():
                if line:
                    chunk = json.loads(line)
                    if content := chunk.get("message", {}).get("content"):
                        yield content
                    if chunk.get("done"):
                        break
