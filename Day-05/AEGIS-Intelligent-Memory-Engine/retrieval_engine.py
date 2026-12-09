
import numpy as np

from storage_engine import StorageEngine
from embedding_engine import EmbeddingEngine

from config import MAX_RETRIEVED_MEMORIES


class RetrievalEngine:

    def __init__(self):
        self.storage = StorageEngine()
        self.embedding_engine = EmbeddingEngine()

        print("AEGIS Retrieval Engine initialized!")

    def search_memories(self, query, top_k=None):
        """Find memories relevant to a natural-language query."""

        if top_k is None:
            top_k = MAX_RETRIEVED_MEMORIES

        # Generate query embedding
        query_embedding = self.embedding_engine.generate_embedding(
            query
        )

        # Retrieve all stored memories
        memories = self.storage.get_all_memories()

        valid_memories = []
        memory_embeddings = []

        # Extract stored embeddings
        for memory in memories:

            if memory[5] is None:
                continue

            embedding = np.frombuffer(
                memory[5],
                dtype=np.float32
            )

            if len(embedding) != self.embedding_engine.get_dimensions():
                continue

            valid_memories.append(memory)
            memory_embeddings.append(embedding)

        if not valid_memories:
            return []

        # Calculate semantic similarity
        scores = self.embedding_engine.calculate_similarity(
            query_embedding,
            memory_embeddings
        )

        # Combine memories with their scores
        results = []

        for memory, score in zip(valid_memories, scores):

            results.append({
                "memory_key": memory[1],
                "memory_text": memory[2],
                "similarity": float(score)
            })

        # Sort from highest similarity to lowest
        results.sort(
            key=lambda item: item["similarity"],
            reverse=True
        )

        return results[:top_k]
