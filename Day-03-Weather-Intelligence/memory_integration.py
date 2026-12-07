
from llm_engine import AEGISLLMEngine


aegis = AEGISLLMEngine()

session_id = "priyanshu-test-session"

print("\n===== AEGIS MEMORY INTEGRATION =====")

response1 = aegis.chat_with_memory(
    session_id,
    "My name is Priyanshu."
)

print("\nAEGIS:", response1)

response2 = aegis.chat_with_memory(
    session_id,
    "What is my name?"
)

print("\nAEGIS:", response2)

print("\n===== STORED CONVERSATION =====")

print(aegis.memory.get_context(session_id))
