
from agent_reasoning import AgentReasoning
from agent_planner import AgentPlanner
from tool_selector import ToolSelector
from agent_executor import AgentExecutor
from observation_engine import ObservationEngine


class AEGISAgent:

    def __init__(self):

        self.reasoning = AgentReasoning()
        self.planner = AgentPlanner()
        self.selector = ToolSelector()
        self.executor = AgentExecutor()
        self.observer = ObservationEngine()

    # --------------------------------
    # MAIN AGENT WORKFLOW
    # --------------------------------

    def process_goal(self, user_goal):

        print("\n===== AEGIS INTELLIGENT AGENT =====")

        # 1. REASONING
        understanding = self.reasoning.understand_goal(
            user_goal
        )

        if understanding["status"] != "SUCCESS":
            return understanding

        print("\n[REASONING]")
        print(understanding["reasoning"])

        # 2. PLANNING
        plan = self.planner.create_plan(
            understanding["understood_goal"]
        )

        print("\n[PLANNING]")

        for number, task in enumerate(
            plan["plan"], start=1
        ):
            print(f"{number}. {task}")

        # 3. TOOL SELECTION
        print("\n[TOOL SELECTION]")

        selection = self.selector.select_tool(user_goal)

        if selection["status"] != "SUCCESS":
            print("No suitable tool found.")
            return selection

        selected_tool = selection["selected_tool"]

        print("Selected Tool:", selected_tool)

        # 4. TOOL EXECUTION
        print("\n[TOOL EXECUTION]")

        execution = self.executor.execute_tool(
            selected_tool,
            user_goal
        )

        # 5. HUMAN APPROVAL HANDLING
        if execution["status"] == "PENDING_APPROVAL":

            print("\n[SECURITY APPROVAL REQUIRED]")

            print("Action:", execution["action"])
            print("Task:", execution["task"])
            print("Approval ID:", execution["approval_id"])

            decision = input(
                "\nApprove this action? (APPROVE/REJECT): "
            ).strip().upper()

            approval_result = (
                self.executor.approval_manager.decide_approval(
                    execution["approval_id"],
                    decision,
                    approver="Local Demo User"
                )
            )

            print("\n[APPROVAL DECISION]")
            print(approval_result)

            if approval_result["status"] == "APPROVED":

                execution = self.executor.execute_tool(
                    selected_tool,
                    user_goal,
                    execution["approval_id"]
                )

            else:

                execution = {
                    "status": "BLOCKED",
                    "result": "Action was not approved by the user."
                }

        print("\n[EXECUTION RESULT]")
        print(execution)

        # 6. OBSERVATION
        print("\n[OBSERVATION]")

        observation = self.observer.observe(execution)

        print("Observation:", observation["observation"])
        print("Next Action:", observation["next_action"])

        # 7. FINAL RESPONSE
        return {
            "status": execution["status"],
            "understanding": understanding,
            "execution_plan": plan,
            "tool_selection": selection,
            "execution": execution,
            "observation": observation
        }


# --------------------------------
# START AEGIS
# --------------------------------

if __name__ == "__main__":

    aegis = AEGISAgent()

    goal = input("\nWhat should AEGIS accomplish? ")

    result = aegis.process_goal(goal)

    print("\n===== FINAL RESULT =====")
    print("Status:", result["status"])
