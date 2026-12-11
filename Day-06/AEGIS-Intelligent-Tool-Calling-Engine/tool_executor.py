
from tool_validator import ToolValidator


class ToolExecutor:

    def __init__(self, registry):
        self.registry = registry

    def execute(self, tool_name, arguments):

        # Step 1: Check tool registration
        tool = self.registry.get_tool(tool_name)

        if tool is None:
            return {
                "success": False,
                "tool": tool_name,
                "error": "Tool not found"
            }

        # Step 2: Check function
        function = tool["function"]

        if not callable(function):
            return {
                "success": False,
                "tool": tool_name,
                "error": "Invalid tool function"
            }

        try:
            # Step 3: Validate arguments
            if tool_name == "calculator":
                ToolValidator.validate_calculator(arguments)

            elif not isinstance(arguments, dict):
                raise ValueError(
                    "Arguments must be a dictionary"
                )

            # Step 4: Execute tool
            result = function(**arguments)

            return {
                "success": True,
                "tool": tool_name,
                "result": result
            }

        except Exception as error:
            return {
                "success": False,
                "tool": tool_name,
                "error": str(error)
            }
