
import os

import streamlit as st
from dotenv import load_dotenv
from google import genai

from config import MODEL_NAME, MAX_MEMORY_MESSAGES
from memory_manager import MemoryManager


# Load local environment variables from .env
load_dotenv()


def get_api_key():
    """
    Retrieve Gemini API key.
    Priority:
    1. Local .env / environment variables
    2. Streamlit Community Cloud Secrets
    """

    api_key = os.getenv("GEMINI_API_KEY")

    if api_key:
        return api_key

    try:
        api_key = st.secrets.get("GEMINI_API_KEY")
    except Exception:
        api_key = None

    if not api_key:
        raise ValueError(
            "GEMINI_API_KEY is missing. "
            "Add it to your local .env file "
            "or Streamlit Cloud Secrets."
        )

    return api_key


class GuardianLLM:

    def __init__(self):

        api_key = get_api_key()

        self.client = genai.Client(
            api_key=api_key
        )

        self.memory = MemoryManager(
            max_messages=MAX_MEMORY_MESSAGES
        )

    def generate_response(self, message, context=""):

        if not isinstance(message, str) or not message.strip():
            raise ValueError("Message cannot be empty.")

        prompt = f"""
You are Guardian, an AI assistant created by Priyanshu.

Your responsibilities:
- Help users with questions and tasks.
- Use previous conversation context when relevant.
- Give clear and accurate answers.
- Never reveal API keys, passwords, or secrets.
- Never claim to have performed actions you did not perform.
- Never execute destructive actions.

Previous conversation:
{context}

Current user message:
{message}

Respond helpfully and naturally.
"""

        try:

            response = self.client.models.generate_content(
                model=MODEL_NAME,
                contents=prompt
            )

            if not response.text:
                raise RuntimeError(
                    "Gemini returned an empty response."
                )

            return response.text

        except Exception as error:

            raise RuntimeError(
                f"Guardian AI generation failed: {error}"
            ) from error

    def chat(self, session_id, user_message):

        if not session_id:
            raise ValueError("Session ID cannot be empty.")

        if (
            not isinstance(user_message, str)
            or not user_message.strip()
        ):
            raise ValueError("User message cannot be empty.")

        self.memory.add_message(
            session_id,
            "user",
            user_message
        )

        context = self.memory.get_context(session_id)

        response = self.generate_response(
            user_message,
            context
        )

        self.memory.add_message(
            session_id,
            "assistant",
            response
        )

        return response
