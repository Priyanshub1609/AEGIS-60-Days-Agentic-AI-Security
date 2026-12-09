from storage_engine import StorageEngine
from embedding_engine import EmbeddingEngine

storage = StorageEngine()
embedding = EmbeddingEngine()

# Sample memory
memory_key = "ai_goal"
memory_text = "I want to become an Agentic AI Engineer."

# Generate Embedding
embedding = embedding.generate_embedding(memory_text)

# save memory and embedding
storage.save_memory(
    memory_key,
    memory_text,
    embedding
)

# retrieve stored memory
memory = storage.get_memory(memory_key)

print("\n======== AEGIS MEMORY STORAGE TEST ========")

if memory:
    print("Memory Key:", memory[0])
    print("Memory Text:",memory[1])
    print("Embedding stored:", memory[2] is not None)

    print("\nMemory and embedding storage test passed!")

else:
    print("Memory not found!")