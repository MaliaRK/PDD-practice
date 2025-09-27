from rich.console import Console
from rich.panel import Panel
from rich.text import Text


def get_greeting(name: str) -> Text:
    """Returns a personalized greeting."""
    return Text(f"Hello, {name}!", style="bold magenta")


def main():
    """Prints a colorful hello world and a personalized greeting."""
    console = Console()
    console.print(
        Panel(Text("Hello, World!", justify="center", style="bold green"))
    )  # noqa: E501

    name = console.input("[bold yellow]What's your name? [/bold yellow]")
    greeting = get_greeting(name)
    console.print(greeting)


if __name__ == "__main__":
    main()
