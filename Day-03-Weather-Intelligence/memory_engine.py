
from datetime import datetime


class AEGISMemory:

    def __init__(self, max_messages=20):
        self.sessions = {}
        self.max_messages = max_messages

    def create_session(self, session_id):
        if session_id not in self.sessions:
            self.sessions[session_id] = []

    def add_message(self, session_id, role, content):

        if role not in ["user", "assistant"]:
            raise ValueError("Invalid message role")

        if not isinstance(content, str) or not content.strip():
            raise ValueError("Message cannot be empty")

        self.create_session(session_id)

        message = {
            "role": role,
            "content": content,
            "timestamp": datetime.now().isoformat()
        }

        self.sessions[session_id].append(message)

        self.sessions[session_id] = (
            self.sessions[session_id][-self.max_messages:]
        )

    def get_history(self, session_id):
        return self.sessions.get(session_id, [])

    def clear_session(self, session_id):
        self.sessions.pop(session_id, None)

    def get_context(self, session_id):
        history = self.get_history(session_id)

        return "\n".join(
            f"{message['role']}: {message['content']}"
            for message in history
        )
