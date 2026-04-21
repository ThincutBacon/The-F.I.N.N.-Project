import asyncio
import json

from ollama import AsyncClient

from modules import file_handling

async def loading():
    try:
        print("Loading...")
        while True:
            print(".")
            await asyncio.sleep(0.1)
    except asyncio.CancelledError:
        print("\n")

async def main():
    client = AsyncClient()

    print("F.I.N.N. is now online.\n")
    while True:
        user_input = input()
        if user_input[0] == "/":
            if user_input[1:] == "quit":
                break
            else:
                print("\nInvalid Command\n")
        else:
            print("Input Received: " + user_input + "\n")

            loading_task = asyncio.create_task(loading())

            messages = [
                {"role": "system", "content": "Your name is F.I.N.N. which stands for Friendly Interactive Neural Network, but just Finn is fine."},
                {"role": "user", "content": user_input},
            ]

            response = await client.chat("phi", messages=messages)

            loading_task.cancel()

            print(response["message"]['content'])

    print("\nGoodbye.")

if __name__ == '__main__':
    print(json.dumps(files.open_json("./memory/memory.json"), indent=4))
    # asyncio.run(main())