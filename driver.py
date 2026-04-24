"""

Driver.

Kanon Nishiyama

Apr 20, 2025

"""

import asyncio

from modules import input_handling
from modules import output_handling
from classes.Chat import Chat


async def input_loop(chat):
    """
    Main input loop.

    :param chat: a Chat object.
    """
    print("F.I.N.N. is now online.", flush=True)

    while True:
        print("\n> ", end="", flush=True)
        user_input = input()

        if input_handling.is_command(user_input):
            command = user_input[1:]
            if command == "quit":
                return
            elif command == "save":
                await output_handling.print_save(chat)
            else:
                print("\n\nInvalid Command\n")
                continue
        else:
            await output_handling.print_response(chat, user_input)

    print("\n\nGoodbye.")


def main():
    """
    Main driving function.
    """
    chat = Chat()
    if not chat.is_valid():
        print("\nF.I.N.N. has failed to run.")
    else:
        asyncio.run(input_loop(chat))

    print("\nQuitting program...")


if __name__ == '__main__':
    main()