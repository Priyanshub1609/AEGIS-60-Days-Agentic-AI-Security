
import unittest
from calculator import calculator
from tool_registry import ToolRegistry


class TestToolRegistry(unittest.TestCase):

    def setUp(self):
        self.registry = ToolRegistry()

    def test_register_tool(self):
        self.registry.register_tool(
            "calculator",
            "Math calculations",
            calculator
        )
        self.assertTrue(
            self.registry.tool_exists("calculator")
        )

    def test_get_tool(self):
        self.registry.register_tool(
            "calculator",
            "Math calculations",
            calculator
        )
        tool = self.registry.get_tool("calculator")
        self.assertIsNotNone(tool)
        self.assertIs(tool["function"], calculator)

    def test_list_tools(self):
        self.registry.register_tool(
            "calculator", "Math calculations", calculator
        )
        self.assertIn("calculator", self.registry.list_tools())

    def test_duplicate_registration(self):
        self.registry.register_tool(
            "calculator", "Math calculations", calculator
        )
        with self.assertRaises(ValueError):
            self.registry.register_tool(
                "calculator", "Duplicate", calculator
            )

    def test_unknown_tool(self):
        self.assertFalse(
            self.registry.tool_exists("unknown")
        )


if __name__ == "__main__":
    unittest.main()
