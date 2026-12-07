from llm_engine import GuardianLLM

guardian = GuardianLLM()

session = "priyanshu-session"

print(guardian.chat(
    session,
    "My name is Priyanshu."
))

print(guardian.chat(
    session,
    "What is my name?"
))

print("\n===== GUARDIAN MEMORY =====")
print(guardian.memory.get_context(session))