
from approval_manager import ApprovalManager


class AgentExecutor:

    def __init__(self, approval_manager=None):

        self.execution_count = 0
        self.max_executions = 5

        self.approval_manager = (
            approval_manager or ApprovalManager()
        )

        self.available_tools = {
            "calculator": self.calculator,
            "data_analyzer": self.data_analyzer,
            "research_tool": self.research_tool,
            "weather_tool": self.weather_tool,
            "delete_file": self.delete_file
        }

        self.sensitive_tools = {
            "delete_file": "delete_file"
        }

    # -------------------------------
    # AVAILABLE TOOLS
    # -------------------------------

    def calculator(self, task):

        numbers = [
            int(word)
            for word in task.split()
            if word.isdigit()
        ]

        if len(numbers) < 2:
            return "Please provide at least two numbers."

        task = task.lower()

        if "multiply" in task or "multiplied" in task:
            return numbers[0] * numbers[1]

        elif "subtract" in task:
            return numbers[0] - numbers[1]

        elif "average" in task:
            return sum(numbers) / len(numbers)

        elif "addition" in task or "add" in task:
            return sum(numbers)

        return "Calculation operation not recognized."

    def data_analyzer(self, task):
        return "Data Analyzer executed successfully."

    def research_tool(self, task):
        return "Research Tool executed successfully."

    def weather_tool(self, task):
        return "Weather Tool executed successfully."

    # Safe demonstration only: no real file is deleted
    def delete_file(self, task):
        return "DEMO: Delete action approved. No file was deleted."

    # -------------------------------
    # SECURE TOOL EXECUTION
    # -------------------------------

    def execute_tool(
        self,
        selected_tool,
        task,
        approval_id=None
    ):

        # 1. Validate tool
        if selected_tool not in self.available_tools:
            return {
                "status": "FAILED",
                "result": "Unauthorized tool"
            }

        # 2. Validate task
        if not isinstance(task, str) or not task.strip():
            return {
                "status": "FAILED",
                "result": "Invalid or empty task"
            }

        task = task.strip()

        # 3. Enforce execution limit
        if self.execution_count >= self.max_executions:
            return {
                "status": "BLOCKED",
                "result": "Maximum execution limit reached"
            }

        # 4. Handle sensitive actions
        if selected_tool in self.sensitive_tools:

            required_action = self.sensitive_tools[selected_tool]

            # Create request; never approve automatically
            if not approval_id:

                request = self.approval_manager.request_approval(
                    required_action,
                    task
                )

                if request["status"] != "PENDING":
                    return {
                        "status": "BLOCKED",
                        "result": "Could not create approval request"
                    }

                return {
                    "status": "PENDING_APPROVAL",
                    "approval_id": request["approval_id"],
                    "action": required_action,
                    "task": task,
                    "message": "Explicit user approval required"
                }

            # Verify and consume an already approved request
            authorization = self.approval_manager.consume_approval(
                approval_id,
                required_action,
                task
            )

            if authorization["status"] != "APPROVED":
                return {
                    "status": "BLOCKED",
                    "result": authorization["reason"]
                }

        # 5. Execute tool only after authorization
        try:

            self.execution_count += 1

            tool_function = self.available_tools[selected_tool]

            result = tool_function(task)

            return {
                "status": "SUCCESS",
                "tool": selected_tool,
                "result": result,
                "execution_number": self.execution_count
            }

        except Exception as error:

            return {
                "status": "FAILED",
                "tool": selected_tool,
                "result": str(error)
            }


# -------------------------------
# INTEGRATION DEMONSTRATION
# -------------------------------

if __name__ == "__main__":

    manager = ApprovalManager()
    executor = AgentExecutor(manager)

    print("\n===== AEGIS SECURE EXECUTOR =====")

    # TEST 1: Normal calculator execution
    print("\nTEST 1: Calculator")

    result = executor.execute_tool(
        "calculator",
        "Calculate 50 multiplied by 2"
    )

    print(result)

    # TEST 2: Request sensitive action
    print("\nTEST 2: Request Delete Approval")

    task = "DEMO: Delete important file"

    request = executor.execute_tool(
        "delete_file",
        task
    )

    print(request)

    # TEST 3: Explicit user decision
    print("\nTEST 3: Human Approval Decision")

    if request["status"] == "PENDING_APPROVAL":

        decision = input(
            "\nApprove this action? (APPROVE/REJECT): "
        ).strip().upper()

        approval_result = manager.decide_approval(
            request["approval_id"],
            decision,
            approver="Local Demo User"
        )

        print(approval_result)

        # TEST 4: Execute only after approval
        print("\nTEST 4: Authorized Execution")

        result = executor.execute_tool(
            "delete_file",
            task,
            request["approval_id"]
        )

        print(result)

    print("\n===== INTEGRATION COMPLETED =====")
