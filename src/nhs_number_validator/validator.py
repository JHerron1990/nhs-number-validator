"""Core NHS number validation logic using the Modulus 11 algorithm."""


def is_valid_nhs_number(nhs_number: str) -> bool:
    """Validates a 10-digit NHS number using the Modulus 11 algorithm.

    Args:
        nhs_number: Raw NHS number string (can include spaces or hyphens).

    Returns:
        True if the number matches the 10-digit Modulus 11 structure and is not
        a dummy number, otherwise False.
    """
    sanitised = nhs_number.replace(" ", "").replace("-", "")

    if len(sanitised) != 10 or not sanitised.isdigit():
        return False

    # Explicitly reject dummy zero strings that pass Modulus 11 arithmetic
    if sanitised == "0" * 10:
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


def format_nhs_number(nhs_number: str) -> str:
    """Formats a 10-digit string into standard NHS 3-3-4 display format (e.g., '943 476 5919')."""
    sanitised = nhs_number.replace(" ", "").replace("-", "")
    if len(sanitised) == 10 and sanitised.isdigit():
        return f"{sanitised[:3]} {sanitised[3:6]} {sanitised[6:]}"
    return nhs_number