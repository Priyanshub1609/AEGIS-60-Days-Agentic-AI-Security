
from context_builder import ContextBuilder

builder = ContextBuilder()

query = "What are my AI engineering goals?"

context = builder.build_context(query)

print("\n========== AEGIS GENERATED CONTEXT ==========")
print(context)

if context and context != "No relevant memories found.":
    print("\nContext building test passed!")
else:
    print("\nNo relevant context available.")

