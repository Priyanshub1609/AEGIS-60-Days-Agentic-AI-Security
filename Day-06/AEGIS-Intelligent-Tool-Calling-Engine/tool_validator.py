
class ToolValidator:

    @staticmethod
    def validate_calculator(arguments):

        required = {"a", "b", "operation"}

        # Check dictionary
        if not isinstance(arguments, dict):
            raise ValueError("Arguments must be a dictionary")

        # Check required arguments
        if set(arguments.keys()) != required:
            raise ValueError(
                "Missing or unexpected arguments"
            )

        # Validate number types (reject booleans)
        if type(arguments["a"]) not in (int, float):
            raise ValueError("Invalid type for a")

        if type(arguments["b"]) not in (int, float):
            raise ValueError("Invalid type for b")

        # Validate operation
        allowed_operations = {
            "add", "subtract", "multiply", "divide"
        }

        if arguments["operation"] not in allowed_operations:
            raise ValueError("Invalid operation")

        # Validate division
        if arguments["operation"] == "divide" and arguments["b"] == 0:
            raise ValueError("Cannot divide by zero")

        return True
