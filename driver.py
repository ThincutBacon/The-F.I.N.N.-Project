import asyncio

from modules import input_handling
from classes.Chat import Chat


async def input_loop(chat):
    print("F.I.N.N. is now online.", flush=True)

    while True:
        print("\n> ", end="", flush=True)
        user_input = input()

        if input_handling.is_command(user_input):
            command = user_input[1:]
            if command == "quit":
                return
            elif command == "save":
                await chat.save_data()
                print("\nMemory Saved.\n")
            else:
                print("\nInvalid Command\n")
                continue
        else:
            response = await chat.get_response(user_input)
            print(f"F.I.N.N.:\n{response}", flush=True)

    print("\nGoodbye.")


def main():
    chat = Chat()
    if chat is None:
        print("F.I.N.N. has failed to run.")
    else:
        asyncio.run(input_loop(chat))

    print("Quitting program...")

if __name__ == '__main__':
    main()