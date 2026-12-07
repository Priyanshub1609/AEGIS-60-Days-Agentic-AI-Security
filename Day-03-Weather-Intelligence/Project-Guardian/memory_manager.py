
class MemoryManager:

    def __init__(self, max_messages=20):
        self.sessions = {}
        self.max_messages = max_messages

    # Store a message
    def add_message(self, session_id, role, content):

        if not session_id:
            raise ValueError("Session ID cannot be empty.")

        if role not in ["user", "assistant"]:
            raise ValueError("Invalid message role.")

        if not isinstance(content, str) or not content.strip():
            raise ValueError("Message cannot be empty.")

        if session_id not in self.sessions:
            self.sessions[session_id] = []

        message = {
            "role": role,
            "content": content
        }

        self.sessions[session_id].append(message)

        # Keep only the latest messages
        self.sessions[session_id] = (
            self.sessions[session_id][-self.max_messages:]
        )

    # Retrieve conversation history
    def get_history(self, session_id):

        return self.sessions.get(session_id, [])

    # Clear a session
    def clear_session(self, session_id):

        self.sessions.pop(session_id, None)

    # Generate readable conversation context
    def get_context(self, session_id):

        history = self.get_history(session_id)

        context = ""

        for message in history:
            context += (
                f"{message['role']}: {message['content']}\n"
            )

        return context
