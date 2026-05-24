"""
tests/test_persona.py

Basic tests for persona loading. A good place for new contributors to add tests.
Run with: pytest
"""

import pytest
from daemon.persona import load_persona, list_personas, Persona


def test_list_personas_returns_names():
    """list_personas() should return at least the bundled defaults."""
    names = list_personas()
    assert "default" in names
    assert "flo" in names
    assert "vera" in names


def test_load_default_persona():
    """The default persona should load without errors."""
    persona = load_persona("default")
    assert isinstance(persona, Persona)
    assert persona.name
    assert persona.greeting


def test_load_flo_persona():
    persona = load_persona("flo")
    assert persona.profanity is True
    assert persona.warmth == "high"


def test_load_vera_persona():
    persona = load_persona("vera")
    assert persona.profanity is False
    assert persona.warmth == "high"


def test_load_missing_persona_raises():
    """Loading a nonexistent persona should raise FileNotFoundError."""
    with pytest.raises(FileNotFoundError):
        load_persona("this_persona_does_not_exist")


def test_system_prompt_addition_is_string():
    """system_prompt_addition() should always return a string."""
    for name in list_personas():
        persona = load_persona(name)
        assert isinstance(persona.system_prompt_addition(), str)
