
from memory_engine import AEGISMemory

memory = AEGISMemory()

session_id = "priyanshu-session"

# Conversation 1
memory.add_message(
    session_id,
    "user",
    "My name is Priyanshu."
)

memory.add_message(
    session_id,
    "assistant",
    "Hello Priyanshu! Nice to meet you."
)

# Conversation 2
memory.add_message(
    session_id,
    "user",
    "What is my name?"
)

print("\n===== AEGIS MEMORY DEMO =====")

print(memory.get_context(session_id))
