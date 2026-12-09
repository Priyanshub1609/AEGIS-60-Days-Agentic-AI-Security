
import unittest

from storage_engine import StorageEngine


class TestMemoryPrivacy(unittest.TestCase):

    def setUp(self):
        self.storage = StorageEngine()
        self.storage.initialize_database()

    def tearDown(self):
        self.storage.delete_memory("privacy_test_a")
        self.storage.delete_memory("privacy_test_b")

    def test_exact_key_access(self):

        self.storage.save_memory(
            "privacy_test_a",
            "Private information A."
        )

        self.storage.save_memory(
            "privacy_test_b",
            "Private information B."
        )

        memory = self.storage.get_memory("privacy_test_a")

        self.assertIsNotNone(memory)
        self.assertEqual(memory[1], "Private information A.")

        # Exact-key retrieval must not return another record.
        self.assertNotEqual(memory[1], "Private information B.")

    def test_deleted_memory_is_not_retrievable(self):

        self.storage.save_memory(
            "privacy_test_a",
            "Temporary private information."
        )

        self.storage.delete_memory("privacy_test_a")

        memory = self.storage.get_memory("privacy_test_a")

        self.assertIsNone(memory)


if __name__ == "__main__":
    unittest.main(verbosity=2)
