"""Interactive terminal UI for NHS number validation."""

from rich.panel import Panel
from rich.prompt import Prompt
from rich.text import Text

from nhs_number_validator.theme import console
from nhs_number_validator.validator import format_nhs_number, is_valid_nhs_number


def run_menu() -> None:
    """Executes the interactive command-line validation loop."""
    console.clear()
    console.print(
        Panel.fit(
            "[bold nhs.white]NHS Number Validator[/bold nhs.white]\n"
            "[nhs.grey]Modulus 11 Checksum Verification Engine[/nhs.grey]",
            border_style="nhs.blue",
            subtitle="[nhs.grey]Type 'quit' or 'exit' to close[/nhs.grey]",
        )
    )

    while True:
        raw_input = Prompt.ask("\n[bold nhs.white]Enter NHS number[/bold nhs.white]").strip()

        if raw_input.lower() in ["quit", "exit", "q"]:
            console.print(
                "\n[nhs.yellow]Thank you for using the validator. Goodbye![/nhs.yellow]\n"
            )
            break

        if not raw_input:
            console.print("[nhs.red]⚠ Input cannot be empty. Please try again.[/nhs.red]")
            continue

        sanitised = raw_input.replace(" ", "").replace("-", "")

        if is_valid_nhs_number(raw_input):
            formatted = format_nhs_number(sanitised)
            content = Text()
            content.append("✔ VALID NHS NUMBER\n\n", style="bold nhs.green")
            content.append(f"Number:    {formatted}\n", style="bold nhs.white")
            content.append(f"Raw Input: {raw_input}", style="nhs.grey")

            console.print(Panel(content, border_style="nhs.green", expand=False))
        else:
            content = Text()
            content.append("✖ INVALID NHS NUMBER\n\n", style="bold nhs.red")
            content.append(f"Input: {raw_input}\n", style="nhs.white")
            content.append(
                "Fails Modulus 11 checksum or 10-digit formatting rules.", style="nhs.grey"
            )

            console.print(Panel(content, border_style="nhs.red", expand=False))


def main() -> None:
    """Main entry point."""
    run_menu()


if __name__ == "__main__":
    main()
