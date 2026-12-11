
from calculator import calculator
from tool_registry import ToolRegistry
from tool_executor import ToolExecutor


# Step 1: Define weather tool
def weather():
    return "Delhi weather: Cold"


# Step 2: Initialize registry
registry = ToolRegistry()


# Step 3: Register tools
registry.register_tool(
    name="calculator",
    description="Performs mathematical calculations",
    function=calculator
)

registry.register_tool(
    name="weather",
    description="Provides weather information",
    function=weather
)


# Step 4: Initialize executor BEFORE using it
executor = ToolExecutor(registry)


# Step 5: Display registered tools
print("Available AEGIS Tools:")
print(registry.list_tools())


# Step 6: Run security and execution tests

print("\nTEST 1: Multiplication")
print(executor.execute(
    "calculator",
    {"a": 250, "b": 4, "operation": "multiply"}
))


print("\nTEST 2: Division by zero")
print(executor.execute(
    "calculator",
    {"a": 100, "b": 0, "operation": "divide"}
))


print("\nTEST 3: Unknown tool")
print(executor.execute("pdf_analyze", {}))


print("\nTEST 4: Invalid argument")
print(executor.execute(
    "calculator",
    {"a": "malicious_input", "b": 5, "operation": "multiply"}
))


print("\nTEST 5: Missing argument")
print(executor.execute(
    "calculator",
    {"a": 100, "b": 5}
))


print("\nTEST 6: Weather")
print(executor.execute("weather", {}))
