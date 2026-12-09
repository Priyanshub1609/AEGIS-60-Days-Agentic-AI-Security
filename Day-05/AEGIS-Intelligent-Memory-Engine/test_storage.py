
from storage_engine import StorageEngine

storage = StorageEngine()

# Display original memory
print("BEFORE UPDATE:")

memory = storage.get_memory("creator")
print(memory[1])

# Update creator memory
storage.update_memory(
    "creator",
    "The creator of AEGIS is Priyanshu Balayan."
)

# Display updated memory
print("\nAFTER UPDATE:")

updated_memory = storage.get_memory("creator")

if updated_memory:
    print(updated_memory[1])

    print("\nMemory update test passed!")
else:
    print("Memory not found!")
