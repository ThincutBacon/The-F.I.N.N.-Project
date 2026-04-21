"""

Functions that handle user input.

Kanon Nishiyama

Apr 20, 2025

"""

def is_command(user_input):
    if len(user_input) > 0:
        if user_input[0] == "/":
            return True
    return False