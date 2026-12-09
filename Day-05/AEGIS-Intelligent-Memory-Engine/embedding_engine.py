from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity

from config import(
    EMBEDDING_MODEL,
    EMBEDDING_DIMENSIONS
)

class EmbeddingEngine:

    def __init__(self):
        """Initialize the embedding model."""

        self.model = SentenceTransformer(EMBEDDING_MODEL)

        print("AEGIS Embedding Engine initialized!")

    def generate_embedding(self,text):
        """Convert text into a numerical vector."""

        embedding = self.model.encode(text)

        return embedding

    def calculate_similarity(self, query_embedding, memory_embeddings):
        """Calculate the similarity between the stored memories."""

        scores = cosine_similarity(
            [query_embedding],
            memory_embeddings
        ) [0]

        return scores

    def get_dimensions(self):
        "Return embedding vector dimensions."

        return EMBEDDING_DIMENSIONS