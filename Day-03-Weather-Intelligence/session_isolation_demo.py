from memory_engine import AEGISMemory

memory = AEGISMemory()

# Session A
memory.add_message(
    "user-A",
    "user",
    "My project is called AEGIS."
)

# Session B
memory.add_message(
    "user-B",
    "user",
    "My project is called ORION."
)

print("SESSION A:")
print(memory.get_context("user-A"))

print("\nSESSION B:")
print(memory.get_context("user-B"))

# Security assertions
assert "AEGIS" in memory.get_context("user-A")
assert "ORION" in memory.get_context("user-B")

assert "ORION" not in memory.get_context("user-A")
assert "AEGIS" not in memory.get_context("user-B")

print("\nSESSION ISOLATION: PASSED")