
import unittest

from tool_registry import (
    ToolRegistry,
    calculator,
    word_counter,
    simulate_proposal_sender
)


class TestToolRegistry(unittest.TestCase):

    def setUp(self):

        self.registry = ToolRegistry()

        self.registry.register_tool(
            "calculator",
            calculator,
            "Multiply numbers",
            "LOW"
        )

        self.registry.register_tool(
            "word_counter",
            word_counter,
            "Count words",
            "LOW"
        )

        self.registry.register_tool(
            "send_proposal",
            simulate_proposal_sender,
            "Simulated proposal sender",
            "HIGH"
        )

    def test_calculator(self):
        result = self.registry.execute(
            "calculator",
            {"a": 250, "b": 40}
        )
        self.assertEqual(result["result"], 10000)

    def test_word_counter(self):
        result = self.registry.execute(
            "word_counter",
            {"text": "AEGIS is our AI agency director"}
        )
        self.assertEqual(result["result"], 6)

    def test_unknown_tool_blocked(self):
        result = self.registry.execute("delete_database")
        self.assertEqual(result["status"], "BLOCKED")

    def test_high_risk_requires_approval(self):
        result = self.registry.execute(
            "send_proposal",
            {"client_name": "ABC", "proposal": "AI"}
        )
        self.assertEqual(
            result["status"], "PENDING_APPROVAL"
        )

    def test_approved_simulated_proposal(self):
        result = self.registry.execute(
            "send_proposal",
            {"client_name": "ABC", "proposal": "AI"},
            approved=True
        )
        self.assertEqual(result["status"], "SUCCESS")

    def test_invalid_arguments(self):
        result = self.registry.execute(
            "calculator", "invalid"
        )
        self.assertEqual(result["status"], "ERROR")

    def test_duplicate_registration(self):
        with self.assertRaises(ValueError):
            self.registry.register_tool(
                "calculator", calculator, "Duplicate", "LOW"
            )

    def test_invalid_risk_level(self):
        with self.assertRaises(ValueError):
            self.registry.register_tool(
                "dangerous_tool",
                calculator,
                "Invalid risk",
                "CRITICAL"
            )

    def test_non_callable_tool(self):
        with self.assertRaises(ValueError):
            self.registry.register_tool(
                "bad_tool",
                "not_a_function",
                "Invalid function",
                "LOW"
            )

    def test_invalid_calculator_input(self):
        result = self.registry.execute(
            "calculator",
            {"a": "hello", "b": 10}
        )
        self.assertEqual(result["status"], "ERROR")


if __name__ == "__main__":
    unittest.main(verbosity=2)
