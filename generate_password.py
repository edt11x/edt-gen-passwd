#!/usr/bin/env python3
import argparse
import random
import string

def generate_password(length, numbers_only=False):
    # Non-ambiguous characters
    # https://ux.stackexchange.com/questions/21076/are-there-numbers-and-letters-to-avoid-for-activation-codes-via-sms
    if numbers_only:
        char_set = '34689' # Only non-ambiguous numbers
    else:
        char_set = 'abcdefghkmnoprstwxzABCDEFGHJKLMNPQRTWXY34689'
    password = ''.join(random.choice(char_set) for _ in range(length))
    return password

def generate_vertiv_password():
    char_set_letters = 'abcdefghkmnoprstwxzABCDEFGHJKLMNPQRTWXY'
    char_set_combined = 'abcdefghkmnoprstwxzABCDEFGHJKLMNPQRTWXY34689'
    char_set_numbers = '34689' # Define char_set_numbers

    # First character: non-ambiguous letter (upper or lower)
    first_char = random.choice(char_set_letters)
    
    # Generate potential characters for positions 2, 3, 5, 6, 7
    # These are the 5 positions that need to contain at least one number
    potential_numeric_chars = [random.choice(char_set_combined) for _ in range(5)]

    # Check if at least one character is a number
    has_number = any(c in char_set_numbers for c in potential_numeric_chars)

    # If no number is present, force one of the characters to be a number
    if not has_number:
        # Randomly choose one of the 5 positions (0-4 index)
        idx_to_force_number = random.randrange(5)
        potential_numeric_chars[idx_to_force_number] = random.choice(char_set_numbers)

    # Assign to chars_2_3 and chars_5_7
    chars_2_3 = "".join(potential_numeric_chars[0:2])
    chars_5_7 = "".join(potential_numeric_chars[2:5])
    
    # 4th character: '<'
    fourth_char = '<'
    
    # Construct the first 7 characters
    first_seven = first_char + chars_2_3 + fourth_char + chars_5_7
    
    # Repeat the first 7 characters to get a 14-character password
    password = first_seven + first_seven
    return password

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Generate random passwords with options for length, numbers-only, or a specific 14-character Vertiv format. The Vertiv format ensures a number is present in positions 2-3 and/or 5-7.')
    parser.add_argument('--length', type=int, default=16, help='Length of the password.')
    parser.add_argument('--numbers-only', action='store_true', help='Generate a password with only numbers.')
    parser.add_argument('--vertiv-format', action='store_true', help='Generate a password in Vertiv format (14 characters, specific pattern).')
    args = parser.parse_args()

    if args.vertiv_format:
        password = generate_vertiv_password()
    else:
        pw_len = args.length
        if pw_len < 1:
            pw_len = 16 # Default to 16 if length is less than 1

        password = generate_password(pw_len, args.numbers_only)
    print(password)
