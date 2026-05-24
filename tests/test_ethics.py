"""
tests/test_ethics.py
"""

from daemon.ethics import get_ethical_core


def test_ethical_core_is_nonempty():
    core = get_ethical_core()
    assert isinstance(core, str)
    assert len(core) > 100


def test_ethical_core_contains_key_principles():
    """Spot-check that the core principles are present."""
    core = get_ethical_core().lower()
    assert "compassion" in core
    assert "autonomy" in core
    assert "honesty" in core
    assert "epistemic" in core
