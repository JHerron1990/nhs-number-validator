"""Unit tests for the NHS number validation and formatting utility."""

import pytest

from nhs_number_validator.validator import format_nhs_number, is_valid_nhs_number


class TestIsValidNhsNumber:
    """Tests for the Modulus 11 NHS number validation function."""

    @pytest.mark.parametrize(
        "nhs_number",
        [
            "943 476 5919",  # Standard valid number with spaces
            "943-476-5919",  # Valid number with hyphens
            "9434765919",    # Valid raw 10-digit number
            "987 654 3210",  # Valid number with check digit 0
        ],
    )
    def test_valid_nhs_numbers(self, nhs_number: str) -> None:
        """Verifies that valid NHS numbers return True regardless of spacing or hyphens."""
        assert is_valid_nhs_number(nhs_number) is True

    @pytest.mark.parametrize(
        "nhs_number",
        [
            "943 476 5918",  # Wrong check digit
            "123 456 7890",  # Remainder calculation results in invalid check digit (10)
            "000 000 0000",  # Dummy zero number
        ],
    )
    def test_invalid_checksum_and_dummy_numbers(self, nhs_number: str) -> None:
        """Verifies that numbers failing checksum or using dummy zeros return False."""
        assert is_valid_nhs_number(nhs_number) is False

    @pytest.mark.parametrize(
        "nhs_number",
        [
            "",               # Empty string
            "12345",          # Too short
            "9434765919000",  # Too long
            "943476591A",     # Contains letters
            "943-476-591!",    # Contains invalid symbols
        ],
    )
    def test_invalid_formatting_and_length(self, nhs_number: str) -> None:
        """Verifies that malformed, incomplete, or non-numeric strings return False."""
        assert is_valid_nhs_number(nhs_number) is False


class TestFormatNhsNumber:
    """Tests for the NHS number 3-3-4 display formatting function."""

    def test_format_valid_raw_string(self) -> None:
        """Formats a raw 10-digit string into 3-3-4 spacing."""
        assert format_nhs_number("9434765919") == "943 476 5919"

    def test_format_already_formatted_string(self) -> None:
        """Normalises a string with hyphens into standard spaces."""
        assert format_nhs_number("943-476-5919") == "943 476 5919"

    def test_format_invalid_length_returns_original(self) -> None:
        """Returns the original raw input untouched if string length is not 10."""
        assert format_nhs_number("12345") == "12345"