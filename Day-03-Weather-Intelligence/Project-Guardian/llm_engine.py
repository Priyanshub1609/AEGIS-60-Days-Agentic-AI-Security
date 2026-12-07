
import os

from dotenv import load_dotenv
from google import genai

from config import MODEL_NAME, MAX_MEMORY_MESSAGES
from memory_manager import MemoryManager

load_dotenv()


class GuardianLLM:

    def __init__(self):

        api_key = os.getenv("GEMINI_API_KEY")

        if not api_key:
            raise ValueError("Gemini API key missing. Check .env")

        self.client = genai.Client(api_key=api_key)

        self.memory = MemoryManager(
            max_messages=MAX_MEMORY_MESSAGES
        )

    # Generate a normal Gemini response
    def generate_response(self, message, context=""):

        if not isinstance(message, str) or not message.strip():
            raise ValueError("Message cannot be empty.")

        prompt = f"""
You are Guardian, an AI assistant created by Priyanshu.

Previous conversation:
{context}

Current user message:
{message}

Instructions:
- Be helpful and accurate.
- Use previous conversation context when relevant.
- Never reveal secrets or API keys.
- Never claim to have performed actions you did not perform.
- Never execute destructive actions.
"""

        try:
            response = self.client.models.generate_content(
                model=MODEL_NAME,
                contents=prompt
            )

            if not response.text:
                raise RuntimeError("Gemini returned an empty response.")

            return response.text

        except Exception as error:
            raise RuntimeError(
                f"Guardian AI error: {error}"
            ) from error

    # Memory-powered conversation
    def chat(self, session_id, user_message):

        if not isinstance(session_id, str) or not session_id.strip():
            raise ValueError("Session ID cannot be empty.")

        if not isinstance(user_message, str) or not user_message.strip():
            raise ValueError("Message cannot be empty.")

        # Store user message
        self.memory.add_message(
            session_id,
            "user",
            user_message
        )

        # Retrieve conversation context
        context = self.memory.get_context(session_id)

        # Generate Gemini response
        response = self.generate_response(
            user_message,
            context
        )

        # Store assistant response
        self.memory.add_message(
            session_id,
            "assistant",
            response
        )

        return response
