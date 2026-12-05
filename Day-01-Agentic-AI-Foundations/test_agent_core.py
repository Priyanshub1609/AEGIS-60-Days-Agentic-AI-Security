
"""
AEGIS Automated Tests
Day 1 - Morning Session

Tests the Agent Core risk classifier.
"""

import unittest
from agent_core import classify_risk


class TestAgentCore(unittest.TestCase):

    def test_analyze_is_low_risk(self):
        self.assertEqual(classify_risk("analyze"), "LOW")

    def test_research_is_low_risk(self):
        self.assertEqual(classify_risk("research"), "LOW")

    def test_draft_is_low_risk(self):
        self.assertEqual(classify_risk("draft"), "LOW")

    def test_send_is_high_risk(self):
        self.assertEqual(classify_risk("send"), "HIGH")

    def test_delete_is_high_risk(self):
        self.assertEqual(classify_risk("delete"), "HIGH")

    def test_publish_is_high_risk(self):
        self.assertEqual(classify_risk("publish"), "HIGH")

    def test_unknown_action_is_unknown(self):
        self.assertEqual(
            classify_risk("unknown_action"), "UNKNOWN"
        )

    def test_uppercase_action(self):
        self.assertEqual(classify_risk("SEND"), "HIGH")

    def test_whitespace_action(self):
        self.assertEqual(classify_risk(" research "), "LOW")

    def test_empty_action(self):
        self.assertEqual(classify_risk(""), "UNKNOWN")


if __name__ == "__main__":
    unittest.main(verbosity=2)
