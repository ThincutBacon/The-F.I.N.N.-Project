"""

Functions that handle files.

Kanon Nishiyama

Apr 20, 2025

"""

import json

def open_json(file_name):
    """
    Opens a json file and returns data.

    :param file_name: A string of the name of the file.
    :return: If file is successfully opened, the contents of it as a string, otherwise, an empty string.
    """
    try:
        with open(file_name, "r") as file:
            data = json.load(file)

        return data

    except IOError:
        print("File not found.")

    return None