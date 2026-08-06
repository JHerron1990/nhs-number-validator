# NHS Number Validator

A lightweight, enterprise-grade Python library and CLI utility that validates 10-digit National Health Service (NHS) numbers using the official Modulus 11 checksum algorithm and official NHS brand aesthetics.

## Features
* **Algorithmic Validation:** Implements official NHS Modulus 11 logic, including check digit exception handling and dummy zero string rejection (`000 000 0000`).
* **NHS Digital Branding:** Built with `Rich` terminal UI elements styled using official NHS identity hex codes (`#005A9E` NHS Blue, `#007F3B` NHS Dark Green, `#DA291C` Emergency Red).
* **Standard Display Formatting:** Automatically formats validated 10-digit strings into the official 3-3-4 display layout (`XXX XXX XXXX`).
* **Input Sanitisation:** Automatically strips spaces and hyphens so users can input numbers naturally.
* **Modular Architecture:** Clean `src/` layout separating interactive CLI components, brand theme tokens, and pure checksum logic.
* **Comprehensive Test Suite:** Fully tested with `pytest` covering valid checksums, invalid bounds, edge cases, and string formatting.

## How the Algorithm Works
The NHS uses a specific checksum process to prevent data entry errors:
1. Multiplies the first 9 digits by descending weights from 10 down to 2.
2. Sums the total and calculates the remainder when divided by 11.
3. Subtracts the remainder from 11 to determine the check digit.
4. Validates the result against the final (10th) digit. (If the calculated result is 10, the number is automatically deemed invalid).

## Project Structure
```text
nhs-number-validator/
├── pyproject.toml
├── src/
│   └── nhs_number_validator/
│       ├── __init__.py
│       ├── cli.py          # Interactive Rich terminal UI
│       ├── theme.py        # NHS Digital brand theme tokens
│       └── validator.py    # Pure checksum & formatting functions
└── tests/
    └── test_validator.py   # Pytest suite
```

## Getting Started

### Prerequisites
* Python 3.11 or higher installed on your system.
* [uv](https://github.com/astral-sh/uv) installed.

### Installation

1. Clone this repository to your local machine:

```bash
git clone [https://github.com/JHerron1990/nhs-number-validator.git](https://github.com/JHerron1990/nhs-number-validator.git)
cd nhs-number-validator
```

2. Sync environment dependencies and install the local package in editable mode:

```bash
uv sync
```

## Running the Application

### Interactive Terminal CLI
Execute the registered script entry point using uv::

```bash
uv run nhs-validate
```

## Testing & Quality Assurance

* Run unit tests:

```bash
uv run pytest
```

* Check code quality and linting:

```bash
uv run ruff check .
```

* Format code:

```bash
uv run ruff format .
```

## License
This project is licensed under the MIT Licence.