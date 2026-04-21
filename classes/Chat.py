"""

The Chat class.

Kanon Nishiyama

Apr 20, 2025

"""

import asyncio
from ollama import AsyncClient

from modules import file_handling, output_handling

class Chat:
    def __init__(self):
        self.data = file_handling.open_json("./memory/memory.json")
        self.client = AsyncClient()

        rules_string = "\n".join(self.data["core"]["rules"])

        self.personality_information = {
            "role": "system",
            "content": (
                "Name:\n"
                f"{self.data["core"]["name"]}\n"
                "\n"
                "Personality:\n"
                f"{self.data["core"]["personality"]}\n"
                "\n"
                "Purpose:\n"
                f"{self.data["core"]["purpose"]}\n"
                "\n"
                "Rules:\n"
                f"{rules_string}"
            )
        }


    async def get_response(self, user_input):
        user_message = {"role": "user", "content": user_input}

        messages = [self.personality_information] + self.data["recent_log"] + [user_message]

        try:
            loading_task = asyncio.create_task(output_handling.print_loading())
            response = await self.client.chat(self.data["model"], messages=messages)
            loading_task.cancel()
            await loading_task

            response_message = {"role": response["message"]["role"], "content": response["message"]["content"]}

            await self.save_chat_log(user_message, response_message)

            return response["message"]["content"]

        except Exception as e:
            return "Sorry, something went wrong while trying to generate a response."

    async def save_chat_log(self, user_message, response_message):
        self.data["recent_log"].append(user_message)
        self.data["recent_log"].append(response_message)

        while len(self.data["recent_log"]) > 10:
            self.data["recent_log"].pop(0)

    async def save_data(self):
        loading_task = asyncio.create_task(output_handling.print_loading())
        file_handling.save_json(self.data, "./memory/memory.json")
        loading_task.cancel()
        await loading_task