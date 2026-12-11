
import unittest
from calculator import calculator
from tool_registry import ToolRegistry
from tool_executor import ToolExecutor


class TestToolExecutor(unittest.TestCase):

    def setUp(self):
        self.registry = ToolRegistry()

        self.registry.register_tool(
            "calculator",
            "Mathematical calculations",
            calculator
        )

        self.executor = ToolExecutor(self.registry)

    def test_successful_execution(self):
        result = self.executor.execute(
            "calculator",
            {"a": 250, "b": 4, "operation": "multiply"}
        )
        self.assertTrue(result["success"])
        self.assertEqual(result["result"], 1000)

    def test_division_by_zero(self):
        result = self.executor.execute(
            "calculator",
            {"a": 100, "b": 0, "operation": "divide"}
        )
        self.assertFalse(result["success"])

    def test_unknown_tool(self):
        result = self.executor.execute("unknown", {})
        self.assertFalse(result["success"])

    def test_invalid_argument_type(self):
        result = self.executor.execute(
            "calculator",
            {
                "a": "malicious_input",
                "b": 5,
                "operation": "multiply"
            }
        )
        self.assertFalse(result["success"])

    def test_missing_argument(self):
        result = self.executor.execute(
            "calculator",
            {"a": 100, "b": 5}
        )
        self.assertFalse(result["success"])

    def test_invalid_operation(self):
        result = self.executor.execute(
            "calculator",
            {"a": 10, "b": 5, "operation": "hack"}
        )
        self.assertFalse(result["success"])


if __name__ == "__main__":
    unittest.main()
