"""

Functions that handle AI functionality.

Kanon Nishiyama

Apr 20, 2025

"""

import asyncio
import sys

async def print_loading():
    try:
        load_chars = "|/-\\"
        i = 0
        while True:
            print(f"{load_chars[i]}")
            await asyncio.sleep(0.1)
            sys.stdout.write("\033[F\033[K")
            if i < 3:
                i += 1
            else:
                i = 0

    except asyncio.CancelledError:
        sys.stdout.write("\033[F\033[K\n")
