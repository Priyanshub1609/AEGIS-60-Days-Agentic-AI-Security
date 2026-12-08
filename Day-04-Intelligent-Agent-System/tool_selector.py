
class ToolSelector:

    def __init__(self):

        # TOOL REGISTRY
        self.tools = {

            # Sensitive tool
            "delete_file": [
                "delete file",
                "delete important file",
                "remove file"
            ],

            "calculator": [
                "calculate",
                "average",
                "multiply",
                "addition",
                "subtract"
            ],

            "data_analyzer": [
                "data",
                "dataset",
                "csv",
                "analysis"
            ],

            "research_tool": [
                "research",
                "search",
                "information",
                "investigate"
            ],

            "weather_tool": [
                "weather",
                "temperature",
                "forecast"
            ]
        }

    # TOOL SELECTION ENGINE
    def select_tool(self, task):

        # 1. Validate task
        if not isinstance(task, str) or not task.strip():

            return {
                "status": "FAILED",
                "selected_tool": None,
                "reason": "Invalid or empty task"
            }

        task = task.lower().strip()

        # 2. Search registered tools
        for tool_name, keywords in self.tools.items():

            for keyword in keywords:

                if keyword in task:

                    return {
                        "status": "SUCCESS",
                        "selected_tool": tool_name,
                        "matched_keyword": keyword
                    }

        # 3. No matching tool
        return {
            "status": "FAILED",
            "selected_tool": None,
            "reason": "No suitable tool found"
        }


# TESTING
if __name__ == "__main__":

    selector = ToolSelector()

    print("\n===== AEGIS TOOL SELECTION ENGINE =====")

    test_tasks = [
        "Calculate 50 multiplied by 2",
        "Delete important file",
        "Research AI security",
        "Check weather forecast"
    ]

    for task in test_tasks:

        result = selector.select_tool(task)

        print("\nTask:", task)
        print("Result:", result)

    print("\n===== TESTING COMPLETED =====")
