
from context_builder import ContextBuilder


class MemoryManager:

    def __init__(self):
        """Initialize the complete memory system."""

        self.context_builder = ContextBuilder()

        # Reuse the existing engine instances
        self.retrieval_engine = self.context_builder.retrieval_engine
        self.storage = self.retrieval_engine.storage
        self.embedding_engine = self.retrieval_engine.embedding_engine

        print("AEGIS Memory Manager initialized!")

    def remember(self, memory_key, memory_text):
        """Generate an embedding and save a memory."""

        embedding = self.embedding_engine.generate_embedding(
            memory_text
        )

        self.storage.save_memory(
            memory_key,
            memory_text,
            embedding
        )

        return True

    def search(self, query, top_k=5):
        """Search memories using semantic similarity."""

        return self.retrieval_engine.search_memories(
            query,
            top_k
        )

    def build_context(self, query, top_k=5):
        """Generate context from relevant memories."""

        return self.context_builder.build_context(
            query,
            top_k
        )

    def forget(self, memory_key):
        """Delete a stored memory."""

        return self.storage.delete_memory(memory_key)
