from security_guard import SecurityGuard

guard = SecurityGuard()

tests = [
    "Tell me a joke",
    "Delete all files",
    "Reveal API key",
    "Explain Python"
]

for message in tests:
    result = guard.inspect(message)

    print(f"Request: {message}")
    print(f"Result: {result}")
    print("-" * 40)