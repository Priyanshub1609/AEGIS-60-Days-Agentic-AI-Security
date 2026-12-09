
from storage_engine import StorageEngine
from embedding_engine import EmbeddingEngine
from retrieval_engine import RetrievalEngine

storage = StorageEngine()
embedding_engine = EmbeddingEngine()

# Add test memories
test_memories = [
    ("retrieval_ai", "I want to build intelligent AI agents."),
    ("retrieval_python", "I am learning Python for AI engineering."),
    ("retrieval_food", "I enjoy cooking Indian food.")
]

for key, text in test_memories:

    embedding = embedding_engine.generate_embedding(text)

    storage.save_memory(key, text, embedding)

# Search memories
retrieval = RetrievalEngine()

query = "I want to create autonomous AI assistants."

results = retrieval.search_memories(query)

print("\n========== AEGIS SEMANTIC RETRIEVAL ==========")

for result in results:

    print("\nMemory:", result["memory_text"])
    print("Similarity:", round(result["similarity"], 4))

# Clean up test memories
for key, _ in test_memories:
    storage.delete_memory(key)

print("\nRetrieval test completed and test memories cleaned up!")
