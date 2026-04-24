"""

The Chat class.

Kanon Nishiyama

Apr 20, 2025

"""

import asyncio

from ollama import AsyncClient

from modules import file_handling, output_handling

class Chat:
    """
    The Chat class.

    :var file_name: The name of the JSON file as a string.
    :var data: A dictionary.
    :var client: A AsyncClient object.
    :var personality_information: A system message as a dictionary.
    """
    def __init__(self, file_name = "./memory/memory.json"):
        self.file_name = file_name
        self.data = file_handling.open_json(file_name)
        self.client = AsyncClient()

        if self.data is not None:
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


    def is_valid(self):
        """
        Checks if chat object is valid.

        :return: True if valid, False otherwise.
        """
        if self.data is None:
            return False
        return True


    async def generate_response(self, user_input):
        """
        Generates and returns the AI's response.

        :param user_input: User input as a string.
        :return: The response if successful, an error message otherwise.
        """
        if self.is_valid():
            pass
        else:
            return "Could not generate a response as no data is available."

        user_message = {"role": "user", "content": user_input}

        messages = [self.personality_information] + self.data["recent_log"] + [user_message]

        try:
            response = await self.client.chat(self.data["model"], messages=messages)
            response_message = {"role": response["message"]["role"], "content": response["message"]["content"]}
            await self.save_chat_log(user_message, response_message)
            return response["message"]["content"]

        except Exception as e:
            print(e)
            return "Sorry, something went wrong while trying to generate a response."


    async def save_chat_log(self, user_message, response_message):
        """
        Saves up to ten most recent messages to data log.

        :param user_message: The users message as a dictionary.
        :param response_message: The AI's message as a dictionary.
        """
        self.data["recent_log"].append(user_message)
        self.data["recent_log"].append(response_message)

        while len(self.data["recent_log"]) > 10:
            self.data["recent_log"].pop(0)


    async def save_data(self):
        """
        Saves the chat data to a JSON file.

        :return: Saved message if successful, an error message otherwise.
        """
        if self.is_valid():
            pass
        else:
            return "Failed to save."

        try:
            file_handling.save_json(self.data, self.file_name)
            return "Saved!"

        except Exception as e:
            return "Sorry, something went wrong while trying to generate a response."

