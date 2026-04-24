"""

Functions that relate to handling output.

Kanon Nishiyama

Apr 20, 2025

"""

import asyncio

async def print_loading(task, time = None):
    """
    Prints a loading message.

    :param task: The processing task as a string.
    :param time: Optional; the loading time (in seconds) as a non-zero positive integer.
    """
    try:
        i = 0
        time_counter = -1
        continue_loading = True

        if time is not None:
            time_counter = 0
            if time <= 0:
                return

        while continue_loading:
            print(f"{task}{'.' * i}   ", end="\r", flush=True)
            await asyncio.sleep(0.5)
            if i < 3:
                i += 1
            else:
                i = 0

            if time is not None:
                time_counter += 0.5

        print(f"{' ' * (len(task) + 3)}", end="\r", flush=True)

    except asyncio.CancelledError:
        print(f"{' ' * (len(task) + 3)}", end="\r", flush=True)


async def print_response(chat, user_input):
    """
    Prints the received response from the AI.

    :param chat: A Chat object.
    :param user_input: User input as a string.
    """
    print()
    loading_task = asyncio.create_task(print_loading("Thinking"))
    response = await chat.generate_response(user_input)
    loading_task.cancel()
    if loading_task.cancelled():
        await loading_task
    print(f"F.I.N.N.:\n{response.strip()}", flush=True)


async def print_save(chat):
    """
    Prints the saving process.

    :param chat: A Chat object.
    """
    loading_task = asyncio.create_task(print_loading("Saving"))
    response = await chat.save_data()
    loading_task.cancel()
    if loading_task.cancelled():
        await loading_task
    print(f"\n\n{response.strip()}\n", flush=True)