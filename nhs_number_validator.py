"""
NHS Number Validator

This script provides a utility function to validate 10-digit National Health 
Service (NHS) numbers using the standard Modulus 11 checksum algorithm. 
It includes a continuous command-line interface for batch checking.

Author: Joshua Herron
Date: June 2026
Version: 1.0.0
License: MIT
"""

def is_valid_nhs_number(nhs_number: str) -> bool:
    """Validates a 10-digit NHS number using the Modulus 11 algorithm."""
    # Clean the input
    nhs_number = nhs_number.replace(" ", "").replace("-", "")
    
    # Fail early if structural checks aren't met
    if len(nhs_number) != 10 or not nhs_number.isdigit():
        return False
        
    # Calculate checksum
    total_sum = 0
    for i in range(9):
        digit = int(nhs_number[i])
        weight = 10 - i
        total_sum += digit * weight
        
    remainder = total_sum % 11
    result = 11 - remainder
    
    # Determine expected check digit
    if result == 11:
        check_digit = 0
    elif result == 10:
        return False
    else:
        check_digit = result
        
    return check_digit == int(nhs_number[9])


def run_menu():
    """Handles the user interface loop."""
    print("--- NHS Number Validator ---")
    print("Type 'quit' or 'exit' to close the app.\n")

    while True:
        test_number = input("Please enter an NHS number to check: ")
        
        if test_number.lower() in ['quit', 'exit']:
            print("Thank you for using the validator. Goodbye!")
            break
            
        if not test_number.strip():
            print("You didn't enter anything. Please try again.\n")
            continue
        
        if is_valid_nhs_number(test_number):
            print("✅ This is a valid NHS number structure.\n")
        else:
            print("❌ This is NOT a valid NHS number.\n")


# This ensures the loop only runs if this file is executed directly
if __name__ == "__main__":
    run_menu()