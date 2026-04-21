"""

Functions that handle AI functionality.

Kanon Nishiyama

Apr 20, 2025

"""

import asyncio
import sys
import time

async def print_loading():
    try:
        load_chars = "|/-\\"
        i = 0
        while True:
            print(f"{load_chars[i]}")
            time.sleep(0.1)
            sys.stdout.write("\033[F\033[K")
            i += 1

    except asyncio.CancelledError:
        print("\n")
