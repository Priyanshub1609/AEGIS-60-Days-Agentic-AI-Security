
import unittest

from calculator import calculator
from tool_registry import ToolRegistry
from tool_executor import ToolExecutor


class TestAEGISSecurity(unittest.TestCase):

    def setUp(self):
        self.registry = ToolRegistry()

        self.registry.register_tool(
            "calculator",
            "Mathematical calculations",
            calculator
        )

        self.executor = ToolExecutor(self.registry)

    def test_unknown_tool_rejected(self):
        result = self.executor.execute("unknown_tool", {})
        self.assertFalse(result["success"])

    def test_string_input_rejected(self):
        result = self.executor.execute(
            "calculator",
            {
                "a": "malicious_input",
                "b": 5,
                "operation": "multiply"
            }
        )
        self.assertFalse(result["success"])

    def test_missing_argument_rejected(self):
        result = self.executor.execute(
            "calculator",
            {"a": 10, "b": 5}
        )
        self.assertFalse(result["success"])

    def test_extra_argument_rejected(self):
        result = self.executor.execute(
            "calculator",
            {
                "a": 10,
                "b": 5,
                "operation": "add",
                "admin": True
            }
        )
        self.assertFalse(result["success"])

    def test_invalid_operation_rejected(self):
        result = self.executor.execute(
            "calculator",
            {
                "a": 10,
                "b": 5,
                "operation": "execute"
            }
        )
        self.assertFalse(result["success"])

    def test_division_by_zero_rejected(self):
        result = self.executor.execute(
            "calculator",
            {
                "a": 100,
                "b": 0,
                "operation": "divide"
            }
        )
        self.assertFalse(result["success"])

    def test_boolean_input_rejected(self):
        result = self.executor.execute(
            "calculator",
            {
                "a": True,
                "b": 5,
                "operation": "multiply"
            }
        )
        self.assertFalse(result["success"])

    def test_invalid_arguments_container(self):
        result = self.executor.execute(
            "calculator",
            None
        )
        self.assertFalse(result["success"])


if __name__ == "__main__":
    unittest.main()
