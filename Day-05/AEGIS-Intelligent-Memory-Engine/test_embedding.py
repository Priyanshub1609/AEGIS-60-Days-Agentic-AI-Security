from embedding_engine import EmbeddingEngine
engine = EmbeddingEngine()

text = "I want to build intelligent AI agents."

embedding = engine.generate_embedding(text)

print("\n========= AEGIS EMBEDDING TEST =======")
print("Original text:", text)
print("Vector dimensions: ", len(embedding))
print("Expected dimensions:",engine.get_dimensions())
print("First five values:",embedding[:5])

assert len(embedding) == engine.get_dimensions()

print("\nEmbedding test passed!")