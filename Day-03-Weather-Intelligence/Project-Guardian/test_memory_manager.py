
from memory_manager import MemoryManager


# Create memory manager
memory = MemoryManager(max_messages=20)

print("\n===== GUARDIAN MEMORY TEST =====")

# SESSION 1: Conversation storage
session_1 = "session_1"

memory.add_message(
    session_1,
    "user",
    "My name is Priyanshu."
)

memory.add_message(
    session_1,
    "assistant",
    "Hello Priyanshu!"
)

memory.add_message(
    session_1,
    "user",
    "What is my name?"
)

# Display stored messages
print("\n===== STORED MESSAGES =====")
print(memory.get_history(session_1))


# Retrieve conversation
print("\n===== CONVERSATION HISTORY =====")

for message in memory.get_history(session_1):
    print(message["role"], ":", message["content"])


# Generate context
print("\n===== GUARDIAN MEMORY CONTEXT =====")
print(memory.get_context(session_1))


# SESSION 2: Test memory limit
print("\n===== MEMORY LIMIT TEST =====")

limited_memory = MemoryManager(max_messages=3)

for i in range(1, 5):
    limited_memory.add_message(
        "session_2",
        "user",
        f"Message {i}"
    )

print(limited_memory.get_history("session_2"))


# SESSION 3: Test clearing memory
print("\n===== CLEAR SESSION TEST =====")

memory.add_message(
    "session_3",
    "user",
    "Temporary message"
)

memory.clear_session("session_3")

print("After clearing:", memory.get_history("session_3"))


# Final verification
assert len(memory.get_history(session_1)) == 3

assert len(
    limited_memory.get_history("session_2")
) == 3

assert limited_memory.get_history("session_2")[0]["content"] == "Message 2"

assert memory.get_history("session_3") == []

assert "My name is Priyanshu." in memory.get_context(session_1)

print("\nALL MEMORY CHECKS PASSED!")


from memory_manager import MemoryManager

memory = MemoryManager(max_messages=3)

memory.add_message("test", "user", "Message 1")
memory.add_message("test", "assistant", "Reply 1")
memory.add_message("test", "user", "Message 2")
memory.add_message("test", "assistant", "Reply 2")

history = memory.get_history("test")

print("Stored messages:", len(history))
print("History:", history)

assert len(history) == 3
print("MEMORY LIMIT TEST PASSED")