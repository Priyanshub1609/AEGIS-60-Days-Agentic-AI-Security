
import unittest

from assistant import AEGISAssistant


class TestAEGISAssistant(unittest.TestCase):

    def setUp(self):
        self.assistant = AEGISAssistant()

    def test_assistant_name(self):
        self.assertEqual(self.assistant.name, "AEGIS")

    def test_assistant_version(self):
        self.assertEqual(self.assistant.version, "1.0")

    def test_hello_command(self):
        result = self.assistant.process_command("hello")
        self.assertIn("Hello", result)

    def test_status_command(self):
        result = self.assistant.process_command("status")
        self.assertIn("AEGIS", result)

    def test_help_command(self):
        result = self.assistant.process_command("help")
        self.assertIn("hello", result)

    def test_unknown_command(self):
        result = self.assistant.process_command("unknown")
        self.assertIn("not recognized", result)

    def test_case_insensitivity(self):
        result = self.assistant.process_command("HELLO")
        self.assertIn("Hello", result)

    def test_whitespace_handling(self):
        result = self.assistant.process_command("  hello  ")
        self.assertIn("Hello", result)


if __name__ == "__main__":
    unittest.main()
