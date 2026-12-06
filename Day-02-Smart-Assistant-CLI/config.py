
import os
from dotenv import load_dotenv

load_dotenv()

AEGIS_NAME = os.getenv("AEGIS_NAME", "AEGIS")

AEGIS_VERSION = os.getenv("AEGIS_VERSION", "1.0")

DEBUG_MODE = os.getenv("DEBUG_MODE", "False").lower() == "true"

API_TIMEOUT = int(os.getenv("API_TIMEOUT", "10"))


def display_config():
    print("---- AEGIS CONFIGURATION ----")
    print("Name:", AEGIS_NAME)
    print("Version:", AEGIS_VERSION)
    print("Debug Mode:", DEBUG_MODE)
    print("API Timeout:", API_TIMEOUT)


if __name__ == "__main__":
    display_config()
