import sqlite3
from config import DATABASE_PATH
from datetime import datetime

class StorageEngine:

    def __init__(self):
        self.database_path = DATABASE_PATH

    def connect(self):
        """Create and return a database connection."""
        connection = sqlite3.connect(self.database_path)
        return connection

    def initialize_database(self):
        """Create the memories table if it does not exists."""

        connection = self.connect()

        try:
            cursor = connection.cursor()

            cursor.execute("""
            CREATE TABLE IF NOT EXISTS memories(
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                memory_key TEXT NOT NULL UNIQUE,
                memory_text TEXT NOT NULL,
                embedding BLOB,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
            """)
            connection.commit()

            print("AEGIS memory table initialized successfully!")

        finally:
            connection.close()

    def save_memory(self, memory_key, memory_text,embedding=None):
        """Save a new memory aor update an existing memory"""

        connection = self.connect()

        try:
            cursor = connection.cursor()

            embedding_data = None

            if embedding is not None:
                import numpy as np
                embedding_data = np.asarray(
                    embedding,
                    dtype=np.float32
                ).tobytes()

            cursor.execute("""
            INSERT INTO memories (
                memory_key,
                memory_text,
                embedding
            )
            VALUES (?,?,?)
            ON CONFLICT(memory_key)
            DO UPDATE SET
                memory_text = excluded.memory_text,
                embedding = excluded.embedding,
                updated_at = CURRENT_TIMESTAMP
            """, (memory_key,memory_text,embedding_data))

            connection.commit()
            print(f"Memory saved successfully : {memory_key}")

        finally:
            connection.close()

    def get_memory(self,memory_key):
        """Retrieve a memory using its unique key."""

        connection = self.connect()

        try:
            cursor = connection.cursor()

            cursor.execute("""
            SELECT memory_key, memory_text, embedding
            FROM memories
            where memory_key = ?
            """, (memory_key,))

            memory = cursor.fetchone()

            return memory
        finally:
            connection.close()

    def get_all_memories(self):
        """Retrieve all stored memories."""

        connection = self.connect()


        try:
            cursor =  connection.cursor()

            cursor.execute("""
            SELECT id, memory_key, memory_text, created_at, updated_at, embedding
            FROM memories
            ORDER BY id ASC
            """)

            memories = cursor.fetchall()

            return memories

        finally:
            connection.close()

    def delete_memory(self, memory_key):
        """Delete a memory using its uniwue key."""

        connection = self.connect()

        try:
            cursor = connection.cursor()

            cursor.execute("""
            DELETE FROM memories
            WHERE memory_key = ?
            """,(memory_key,))

            connection.commit()

            if cursor.rowcount > 0:
                print(f"Memory delted successfully: {memory_key}")
                return True

            print(f"Memory not found: {memory_key}")
            return False
        finally:
            connection.close()


    def update_memory(self, memory_key, new_memory_text, embedding=None):
        """Update an existing memory."""

        connection = self.connect()

        try:
            cursor = connection.cursor()

            embedding_data = None

            if embedding is not None:
                import numpy as np
                embedding_data = np.asarray(
                    embedding,
                    data = np.float32
                ).tobytes()

            if embedding is not None:
                cursor.execute("""
                UPDATE memories
                SET memory_text = ?,
                    embedding = ?,
                    updated_at = CURRENT_TIMESTAMP
                WHERE memory_key = ?
                """, (new_memory_text,embedding_data,memory_key))

            else:
                cursor.execute("""
                UPDATE memories
                SET memory_text = ?,
                    updated_at = CURRENT_TIMESTAMP
                WHERE memory_key = ?
                """,(new_memory_text,memory_key))

            connection.commit()

            if cursor.rowcount > 0:
                print(f"Memory updated successfully: {memory_key}")
                return True

            print(f"Memory not found: {memory_key}")
            return False

        finally:
            connection.close()