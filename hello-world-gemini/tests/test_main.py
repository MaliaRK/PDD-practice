from rich.text import Text
from main import get_greeting


def test_get_greeting():
    """Tests the get_greeting function."""
    name = "World"
    expected_greeting = Text(f"Hello, {name}!", style="bold magenta")
    assert get_greeting(name) == expected_greeting

    name = "Gemini"
    expected_greeting = Text(f"Hello, {name}!", style="bold magenta")
    assert get_greeting(name) == expected_greeting
