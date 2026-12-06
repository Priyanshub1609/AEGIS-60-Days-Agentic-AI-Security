
from api_client import AEGISAPIClient
from response_handler import AEGISResponseHandler
from config import AEGIS_NAME, AEGIS_VERSION


class AEGISAssistant:

    def __init__(self):
        self.name = AEGIS_NAME
        self.version = AEGIS_VERSION
        self.status = "Online"

        self.api_client = AEGISAPIClient()
        self.response_handler = AEGISResponseHandler()

    def introduce(self):
        return (
            f"I am {self.name}, "
            f"version {self.version}. "
            f"Status: {self.status}"
        )

    def process_command(self, command):

        command = command.lower().strip()

        if command == "hello":
            return "Hello! How can I assist you today?"

        elif command == "status":
            return self.introduce()

        elif command == "help":
            return (
                "Available commands:\n"
                "hello\n"
                "status\n"
                "help\n"
                "fetch post <id>\n"
                "exit"
            )

        elif command.startswith("fetch post "):

            post_id = command.replace("fetch post ", "", 1).strip()

            if not post_id.isdigit():
                return "Invalid post ID. Please enter a number."

            url = (
                "https://jsonplaceholder.typicode.com/posts/"
                + post_id
            )

            result = self.api_client.get(url)

            if not result["success"]:
                return "API request failed: " + result["error"]

            return self.response_handler.format_post(
                result["data"]
            )

        else:
            return "Command not recognized. Type 'help'."
