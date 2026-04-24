"""

Functions that relate to handling input.

Kanon Nishiyama

Apr 20, 2025

"""

def is_command(user_input):
    """
    Checks if the user input is a command or not.

    :param user_input: User input as a string.
    :return: If the input starts with a / True, otherwise, False.
    """
    if len(user_input) > 0:
        if user_input[0] == "/":
            return True
    return False