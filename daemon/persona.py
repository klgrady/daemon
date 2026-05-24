"""
daemon/persona.py

Loads and validates persona TOML files from the personas/ directory.
"""

from pathlib import Path
from dataclasses import dataclass, field

try:
    import tomllib  # Python 3.11+
except ImportError:
    try:
        import tomli as tomllib  # fallback for 3.10
    except ImportError:
        raise ImportError(
            "Could not import a TOML library. "
            "On Python 3.10, run: pip install tomli"
        )


PERSONAS_DIR = Path(__file__).parent.parent / "personas"


@dataclass
class Persona:
    name: str
    tagline: str
    register: str
    verbosity: str
    profanity: bool
    warmth: str
    catchphrase: str
    greeting: str
    uncertainty_phrase: str
    pushback_style: str
    extras: str = ""

    def system_prompt_addition(self) -> str:
        """Return the persona's system prompt addition."""
        return self.extras.strip()


def load_persona(name: str) -> Persona:
    """
    Load a persona by name from the personas/ directory.
    
    Args:
        name: Persona name (filename without .toml extension)
    
    Returns:
        Loaded Persona object
    
    Raises:
        FileNotFoundError: If the persona file doesn't exist
        ValueError: If the persona file is malformed
    """
    persona_path = PERSONAS_DIR / f"{name}.toml"

    if not persona_path.exists():
        available = list_personas()
        raise FileNotFoundError(
            f"Persona '{name}' not found. "
            f"Available personas: {', '.join(available)}"
        )

    with open(persona_path, "rb") as f:
        data = tomllib.load(f)

    try:
        return Persona(
            name=data["persona"]["name"],
            tagline=data["persona"]["tagline"],
            register=data["tone"]["register"],
            verbosity=data["tone"]["verbosity"],
            profanity=data["tone"]["profanity"],
            warmth=data["tone"]["warmth"],
            catchphrase=data["flavor"]["catchphrase"],
            greeting=data["flavor"]["greeting"],
            uncertainty_phrase=data["flavor"]["uncertainty_phrase"],
            pushback_style=data["flavor"]["pushback_style"],
            extras=data.get("system_prompt_additions", {}).get("extras", ""),
        )
    except KeyError as e:
        raise ValueError(
            f"Persona file '{persona_path}' is missing required field: {e}"
        )


def list_personas() -> list[str]:
    """Return the names of all available personas."""
    return [p.stem for p in PERSONAS_DIR.glob("*.toml")]
