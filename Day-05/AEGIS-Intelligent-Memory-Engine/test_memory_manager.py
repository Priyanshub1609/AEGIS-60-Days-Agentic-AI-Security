
from memory_manager import MemoryManager

# Initialize AEGIS memory system
memory = MemoryManager()

# Save a new memory
memory.remember(
    "manager_test",
    "I am building AEGIS, an advanced Agentic AI assistant."
)

# Search memories
print("\n========== MEMORY SEARCH ==========")

results = memory.search(
    "What AI assistant am I developing?"
)

for result in results:
    print("\nMemory:", result["memory_text"])
    print("Similarity:", round(result["similarity"], 4))

# Build context
print("\n========== GENERATED CONTEXT ==========")

context = memory.build_context(
    "Tell me about my AI assistant project."
)

print(context)

# Clean up test memory
memory.forget("manager_test")

print("\nMemory Manager test completed!")
