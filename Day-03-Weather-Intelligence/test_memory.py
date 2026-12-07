import unittest
from memory_engine import AEGISMemory


class TestAEGISMemory(unittest.TestCase):

    def setUp(self):
        self.memory = AEGISMemory(max_messages=5)
        self.session = "test-session"

    def test_create_session(self):
        self.memory.create_session(self.session)
        self.assertIn(self.session, self.memory.sessions)

    def test_add_user_message(self):
        self.memory.add_message(
            self.session, "user", "Hello AEGIS"
        )
        history = self.memory.get_history(self.session)
        self.assertEqual(len(history), 1)
        self.assertEqual(history[0]["content"], "Hello AEGIS")

    def test_add_assistant_message(self):
        self.memory.add_message(
            self.session, "assistant", "Hello! How can I help?"
        )
        history = self.memory.get_history(self.session)
        self.assertEqual(history[0]["role"], "assistant")

    def test_multiple_messages(self):
        self.memory.add_message(self.session, "user", "Hello")
        self.memory.add_message(self.session, "assistant", "Hi")
        self.assertEqual(len(self.memory.get_history(self.session)), 2)

    def test_message_limit(self):
        for i in range(7):
            self.memory.add_message(self.session, "user", f"Message {i}")

        history = self.memory.get_history(self.session)
        self.assertEqual(len(history), 5)
        self.assertEqual(history[0]["content"], "Message 2")

    def test_invalid_role(self):
        with self.assertRaises(ValueError):
            self.memory.add_message(self.session, "admin", "Hello")

    def test_empty_message(self):
        with self.assertRaises(ValueError):
            self.memory.add_message(self.session, "user", " ")

    def test_clear_session(self):
        self.memory.add_message(self.session, "user", "Hello")
        self.memory.clear_session(self.session)
        self.assertEqual(self.memory.get_history(self.session), [])

    def test_get_context(self):
        self.memory.add_message(self.session, "user", "My name is Alex")
        self.memory.add_message(self.session, "assistant", "Hello Alex")

        context = self.memory.get_context(self.session)

        self.assertIn("user: My name is Alex", context)
        self.assertIn("assistant: Hello Alex", context)

    def test_separate_sessions(self):
        self.memory.add_message("session-1", "user", "Message one")
        self.memory.add_message("session-2", "user", "Message two")

        self.assertEqual(
            self.memory.get_history("session-1")[0]["content"],
            "Message one"
        )
        self.assertEqual(
            self.memory.get_history("session-2")[0]["content"],
            "Message two"
        )


if __name__ == "__main__":
    unittest.main(verbosity=2)