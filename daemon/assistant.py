"""
daemon/assistant.py

The main conversation loop. This is where everything connects.
Start here when reading the codebase.
"""

from .client import OllamaClient
from .ethics import get_ethical_core
from .persona import Persona


def build_system_prompt(persona: Persona) -> str:
    """
    Combine the ethical core and persona instructions into a single system prompt.
    
    The ethical core always comes first. The persona adds voice on top of it.
    """
    parts = [get_ethical_core()]

    if persona.system_prompt_addition():
        parts.append("## Persona")
        parts.append(persona.system_prompt_addition())

    return "\n\n".join(parts)


class Assistant:
    """
    The main DAEMON assistant.
    
    Manages conversation state and handles the message loop.
    """

    def __init__(self, model: str, persona: Persona, client: OllamaClient):
        self.model = model
        self.persona = persona
        self.client = client
        self.system_prompt = build_system_prompt(persona)
        self.history: list[dict] = []

    def chat(self, user_message: str) -> str:
        """
        Send a message and get a response.
        
        Adds the message to history, streams the response, then adds
        the response to history for future context.
        
        Returns the full response as a string.
        """
        self.history.append({"role": "user", "content": user_message})

        response_parts = []
        for token in self.client.chat_stream(
            model=self.model,
            system_prompt=self.system_prompt,
            messages=self.history,
        ):
            print(token, end="", flush=True)
            response_parts.append(token)

        print()  # newline after streaming completes
        full_response = "".join(response_parts)
        self.history.append({"role": "assistant", "content": full_response})

        return full_response

    def reset(self) -> None:
        """Clear conversation history."""
        self.history = []
