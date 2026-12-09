
import unittest

from memory_manager import MemoryManager


class TestMemoryManager(unittest.TestCase):

    def setUp(self):
        self.manager = MemoryManager()

        self.test_key = "unit_test_ai_memory"

        self.test_text = (
            "I am developing an intelligent AI assistant."
        )

    def tearDown(self):
        self.manager.forget(self.test_key)

    def test_remember(self):
        result = self.manager.remember(
            self.test_key,
            self.test_text
        )

        memory = self.manager.storage.get_memory(
            self.test_key
        )

        self.assertTrue(result)
        self.assertIsNotNone(memory)
        self.assertEqual(memory[1], self.test_text)
        self.assertIsNotNone(memory[2])

    def test_semantic_search(self):
        self.manager.remember(
            self.test_key,
            self.test_text
        )

        results = self.manager.search(
            "Tell me about my AI assistant."
        )

        self.assertGreater(len(results), 0)

        self.assertEqual(
            results[0]["memory_key"],
            self.test_key
        )

    def test_context_generation(self):
        self.manager.remember(
            self.test_key,
            self.test_text
        )

        context = self.manager.build_context(
            "What AI assistant am I developing?"
        )

        self.assertIn(self.test_text, context)

    def test_forget(self):
        self.manager.remember(
            self.test_key,
            self.test_text
        )

        result = self.manager.forget(self.test_key)

        memory = self.manager.storage.get_memory(
            self.test_key
        )

        self.assertTrue(result)
        self.assertIsNone(memory)


if __name__ == "__main__":
    unittest.main(verbosity=2)
