"""Validates National Health Service (NHS) numbers.

Provides a core utility function to validate 10-digit NHS numbers using 
the standard Modulus 11 checksum algorithm, along with an interactive CLI loop.
"""


def is_valid_nhs_number(nhs_number: str) -> bool:
    """Validates a 10-digit NHS number using the Modulus 11 algorithm.

    Args:
        nhs_number: Raw NHS number string (can include spaces or hyphens).

    Returns:
        True if the number matches the 10-digit Modulus 11 structure, 
        otherwise False.
    """
    sanitised = nhs_number.replace(" ", "").replace("-", "")

    if len(sanitised) != 10 or not sanitised.isdigit():
        return False

    # Weighted sum of first 9 digits: position 1 weight 10, position 2 weight 9...
    total_sum = sum(int(digit) * (10 - idx) for idx, digit in enumerate(sanitised[:9]))

    remainder = total_sum % 11
    result = 11 - remainder

    if result == 11:
        expected_check_digit = 0
    elif result == 10:
        return False
    else:
        expected_check_digit = result

    return expected_check_digit == int(sanitised[9])


def run_menu() -> None:
    """Executes the interactive command-line validation loop."""
    print("--- NHS Number Validator ---")
    print("Type 'quit' or 'exit' to close the application.\n")

    while True:
        raw_input = input("Please enter an NHS number to check: ").strip()

        if raw_input.lower() in ["quit", "exit"]:
            print("Thank you for using the validator. Goodbye!")
            break

        if not raw_input:
            print("You didn't enter anything. Please try again.\n")
            continue

        if is_valid_nhs_number(raw_input):
            print("This is a valid NHS number structure.\n")
        else:
            print("This is NOT a valid NHS number.\n")


def main() -> None:
    """Main CLI entry point."""
    run_menu()


if __name__ == "__main__":
    main()