
import unittest

from storage_engine import StorageEngine


class TestStorageEngine(unittest.TestCase):

    def setUp(self):
        self.storage = StorageEngine()
        self.storage.initialize_database()

    def test_save_and_retrieve_memory(self):
        self.storage.save_memory(
            "test_save",
            "Testing AEGIS memory storage."
        )

        memory = self.storage.get_memory("test_save")

        self.assertIsNotNone(memory)
        self.assertEqual(memory[1], "Testing AEGIS memory storage.")

        self.storage.delete_memory("test_save")

    def test_update_memory(self):
        self.storage.save_memory(
            "test_update",
            "Original memory"
        )

        result = self.storage.update_memory(
            "test_update",
            "Updated memory"
        )

        memory = self.storage.get_memory("test_update")

        self.assertTrue(result)
        self.assertEqual(memory[1], "Updated memory")

        self.storage.delete_memory("test_update")

    def test_delete_memory(self):
        self.storage.save_memory(
            "test_delete",
            "Temporary memory"
        )

        result = self.storage.delete_memory("test_delete")

        memory = self.storage.get_memory("test_delete")

        self.assertTrue(result)
        self.assertIsNone(memory)

    def test_get_all_memories(self):
        memories = self.storage.get_all_memories()

        self.assertIsInstance(memories, list)


if __name__ == "__main__":
    unittest.main(verbosity=2)
