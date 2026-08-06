"""NHS Digital brand theme and palette definitions for Rich UI components."""

from rich.console import Console
from rich.theme import Theme

# Official NHS Identity Guidelines Hex Codes
NHS_THEME = Theme(
    {
        "nhs.blue": "#005A9E",
        "nhs.dark_blue": "#003087",
        "nhs.green": "#007F3B",
        "nhs.red": "#DA291C",
        "nhs.yellow": "#FFB81C",
        "nhs.grey": "#768692",
        "nhs.white": "#FFFFFF",
    }
)

console = Console(theme=NHS_THEME)
