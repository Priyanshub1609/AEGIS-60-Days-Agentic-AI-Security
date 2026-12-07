from llm_engine import GuardianLLM

guardian = GuardianLLM()

answer = guardian.generate_response(
    "Introduce yourself."
)

print("GUARDIAN:", answer)