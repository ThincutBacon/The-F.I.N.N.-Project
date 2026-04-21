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
    :return: If successful, returns a dictionary containing data, otherwise, None.
    """
    try:
        with open(file_name, "r") as file:
            data = json.load(file)

        return data

    except IOError:
        print("File not found.")
        return None


def save_json(data, file_name):
    """
    Saves data as a json file.

    :param data: A dictionary.
    :param file_name: A string of the name of the file.
    """
    try:
        with open(file_name, "w") as file:
            json.dump(data, file, indent=4)

    except IOError:
        print("File not found.")
        return