
import unittest

from storage_engine import StorageEngine


class TestMemorySecurity(unittest.TestCase):

    def setUp(self):
        self.storage = StorageEngine()
        self.storage.initialize_database()

    def test_sql_injection_in_memory_key(self):

        malicious_key = "' OR '1'='1"

        self.storage.save_memory(
            malicious_key,
            "Security test memory"
        )

        memory = self.storage.get_memory(malicious_key)

        self.assertIsNotNone(memory)
        self.assertEqual(memory[0], malicious_key)

        self.storage.delete_memory(malicious_key)

    def test_sql_injection_does_not_bypass_lookup(self):

        malicious_key = "' OR '1'='1"

        memory = self.storage.get_memory(malicious_key)

        self.assertIsNone(memory)


if __name__ == "__main__":
    unittest.main(verbosity=2)
