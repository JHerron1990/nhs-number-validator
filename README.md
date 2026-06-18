# NHS Number Validator

A lightweight, enterprise-grade Python command-line utility that validates 10-digit National Health Service (NHS) numbers using the official Modulus 11 checksum algorithm.

## Features
* **Full Algorithmic Validation:** Implements the official NHS Modulus 11 logic (including handling unique check digit exceptions).
* **Robust Input Sanitisation:** Automatically strips spaces and hyphens so users can type naturally.
* **Continuous Interface:** A safe, user-friendly command-line loop allowing batch verification without restarting the script.
* **Production-Grade Structure:** Written using modern Python standards, including type hinting, docstrings, and a main runtime guard.
* **Modern Tooling:** Pre-configured for `uv` environment management and ultra-fast `Ruff` linting/formatting.

---

## How the Algorithm Works
The NHS uses a specific checksum process to prevent data entry errors:
1. Multiplies the first 9 digits by descending weights from 10 down to 2.
2. Sums the total and calculates the remainder when divided by 11.
3. Subtracts the remainder from 11 to determine the check digit.
4. Validates the result against the final (10th) digit. (If the calculated result is 10, the number is automatically deemed invalid).

---

## Getting Started

### Prerequisites
* Python 3.8 or higher installed on your system.
* [uv](https://github.com/astral-sh/uv) installed (modern, ultra-fast Python package and environment manager).

### Installation
1. Clone this repository to your local machine:

```bash
git clone https://github.com/JHerron1990/nhs-number-validator.git
```

2. Navigate into the project folder:

```bash
cd nhs-number-validator
```

## Running the Application
Instead of manually managing virtual environments, use uv to safely execute the script with a single command:

```bash
uv run nhs_validator.py
```

## Development & Linting
This project uses Ruff for linting and formatting. You can run these commands instantly using uv without needing to install anything globally:

* Check code for quality/errors:

```bash
uv x ruff check
```

* Auto-format code cleanly:

```bash
uv x ruff format
```

## License
This project is licensed under the MIT Licence - see the LICENSE file for details.