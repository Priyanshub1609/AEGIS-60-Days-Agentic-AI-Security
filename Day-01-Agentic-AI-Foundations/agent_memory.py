
"""
AEGIS Agent Memory Engine
Day 1 - Mission 3

Short-term and long-term memory.
"""

import json
from pathlib import Path
from datetime import datetime, timezone


class AgentMemory:

    def __init__(self, file_path="aegis_task_memory.json"):

        self.file_path = Path(file_path)

        # Temporary memory
        self.short_term_memory = []

        # Persistent memory
        self.long_term_memory = self.load_memory()

    def load_memory(self):

        if not self.file_path.exists():
            return []

        try:
            with self.file_path.open("r", encoding="utf-8") as file:
                data = json.load(file)

            if not isinstance(data, list):
                raise ValueError("Memory file must contain a list.")

            return data

        except (json.JSONDecodeError, OSError) as error:
            raise RuntimeError(
                f"Could not safely load memory: {error}"
            ) from error

    def save_memory(self):

        with self.file_path.open("w", encoding="utf-8") as file:
            json.dump(
                self.long_term_memory,
                file,
                indent=4
            )

    def add_context(self, category, content):

        if not category or not content:
            raise ValueError("Category and content are required.")

        entry = {
            "category": category,
            "content": content,
            "timestamp": datetime.now(
                timezone.utc
            ).isoformat()
        }

        self.short_term_memory.append(entry)

        return entry

    def save_task(self, goal, plan, status="PLANNED"):

        if not isinstance(goal, str) or not goal.strip():
            raise ValueError("A valid goal is required.")

        if not isinstance(plan, list) or not plan:
            raise ValueError("A non-empty task plan is required.")

        task = {
            "goal": goal,
            "plan": plan,
            "status": status,
            "created_at": datetime.now(
                timezone.utc
            ).isoformat()
        }

        self.long_term_memory.append(task)

        self.save_memory()

        return task

    def get_recent_tasks(self, limit=5):

        if not isinstance(limit, int) or limit < 1:
            raise ValueError("Limit must be a positive integer.")

        return self.long_term_memory[-limit:]

    def search_memory(self, keyword):

        if not keyword or not keyword.strip():
            return []

        keyword = keyword.lower()

        return [
            task for task in self.long_term_memory
            if keyword in task["goal"].lower()
            or any(
                keyword in step.lower()
                for step in task["plan"]
            )
        ]

    def clear_session(self):

        self.short_term_memory.clear()


# ==============================
# AEGIS MEMORY TEST
# ==============================

if __name__ == "__main__":

    memory = AgentMemory()

    print("\n===== AEGIS MEMORY ENGINE =====")

    # Test 1: Short-term memory
    memory.add_context(
        "user_goal",
        "Create an AI marketing strategy"
    )

    memory.add_context(
        "selected_tool",
        "research"
    )

    print("\nShort-term Memory:")
    print(memory.short_term_memory)

    # Test 2: Long-term memory
    memory.save_task(
        "Create an AI marketing strategy",
        [
            "Identify target audience",
            "Research competitors",
            "Prepare marketing strategy"
        ],
        "COMPLETED"
    )

    print("\nLong-term Memory:")
    print(memory.get_recent_tasks())

    # Test 3: Memory search
    print("\nSearching for marketing:")
    print(memory.search_memory("marketing"))

    # Test 4: Clear temporary memory
    memory.clear_session()

    print("\nShort-term memory after clearing:")
    print(memory.short_term_memory)

    print("\nAEGIS MEMORY TEST FINISHED")
