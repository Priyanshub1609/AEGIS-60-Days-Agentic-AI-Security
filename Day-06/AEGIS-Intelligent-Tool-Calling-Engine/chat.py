
from calculator import calculator
from tool_registry import ToolRegistry
from tool_executor import ToolExecutor
from llm_tool_bridge import AEGISToolBridge


def weather():
    return "Delhi weather: Cold"


# Initialize registry
registry = ToolRegistry()

# Register tools
registry.register_tool(
    name="calculator",
    description="Mathematical calculations",
    function=calculator
)

registry.register_tool(
    name="weather",
    description="Weather information",
    function=weather
)

# Initialize executor
executor = ToolExecutor(registry)

# Initialize Gemini bridge
aegis = AEGISToolBridge(registry, executor)


print("=" * 45)
print("       AEGIS INTELLIGENT ASSISTANT")
print("=" * 45)
print("Gemini LLM: Connected when API request succeeds")
print("Type 'exit' to stop AEGIS")

while True:

    user_input = input("\nYou: ").strip()

    if user_input.lower() == "exit":
        print("AEGIS: Shutting down. Goodbye!")
        break

    if not user_input:
        continue

    try:
        response = aegis.ask(user_input)
        print("\nAEGIS:", response)

    except Exception as error:
        print("\nAEGIS Error:", error)
