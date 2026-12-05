
import unittest
import tempfile
from pathlib import Path

from agent_memory import AgentMemory


class TestAgentMemory(unittest.TestCase):

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.memory_file = Path(self.temp.name) / "memory.json"
        self.memory = AgentMemory(self.memory_file)

    def tearDown(self):
        self.temp.cleanup()

    def test_add_short_term_context(self):
        self.memory.add_context("goal", "Build AEGIS")
        self.assertEqual(len(self.memory.short_term_memory), 1)

    def test_save_long_term_task(self):
        self.memory.save_task(
            "Build AI agent",
            ["Create planner", "Create tools"],
            "COMPLETED"
        )
        self.assertEqual(len(self.memory.long_term_memory), 1)

    def test_memory_survives_restart(self):
        self.memory.save_task(
            "Build AEGIS",
            ["Create Agent Core"],
            "COMPLETED"
        )

        new_memory = AgentMemory(self.memory_file)

        self.assertEqual(
            new_memory.long_term_memory[0]["goal"],
            "Build AEGIS"
        )

    def test_search_memory(self):
        self.memory.save_task(
            "Marketing research",
            ["Research competitors"],
            "COMPLETED"
        )

        result = self.memory.search_memory("marketing")

        self.assertEqual(len(result), 1)

    def test_recent_tasks(self):
        self.memory.save_task("Task 1", ["Step 1"])
        self.memory.save_task("Task 2", ["Step 2"])

        result = self.memory.get_recent_tasks(1)

        self.assertEqual(len(result), 1)
        self.assertEqual(result[0]["goal"], "Task 2")

    def test_clear_session(self):
        self.memory.add_context("goal", "Temporary task")
        self.memory.save_task("Permanent task", ["Step 1"])

        self.memory.clear_session()

        self.assertEqual(len(self.memory.short_term_memory), 0)
        self.assertEqual(len(self.memory.long_term_memory), 1)

    def test_empty_goal_rejected(self):
        with self.assertRaises(ValueError):
            self.memory.save_task("", ["Step 1"])

    def test_empty_plan_rejected(self):
        with self.assertRaises(ValueError):
            self.memory.save_task("Build agent", [])

    def test_invalid_limit_rejected(self):
        with self.assertRaises(ValueError):
            self.memory.get_recent_tasks(0)

    def test_corrupted_memory_rejected(self):
        self.memory_file.write_text(
            "{invalid json",
            encoding="utf-8"
        )

        with self.assertRaises(RuntimeError):
            AgentMemory(self.memory_file)


if __name__ == "__main__":
    unittest.main(verbosity=2)
