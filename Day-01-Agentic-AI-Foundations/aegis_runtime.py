
"""
AEGIS Integrated Runtime
Day 1 - Mission 4

Integrates:
1. Agent Core
2. Planning Engine
3. Tool Registry
4. Agent Memory
"""

from agent_core import classify_risk
from planning_engine import create_plan
from tool_registry import (
    ToolRegistry,
    calculator,
    word_counter,
    simulate_proposal_sender
)
from agent_memory import AgentMemory


def build_registry():

    registry = ToolRegistry()

    registry.register_tool(
        "calculator",
        calculator,
        "Multiply two numbers",
        "LOW"
    )

    registry.register_tool(
        "word_counter",
        word_counter,
        "Count words in text",
        "LOW"
    )

    registry.register_tool(
        "send_proposal",
        simulate_proposal_sender,
        "Simulate sending a client proposal",
        "HIGH"
    )

    return registry


def get_tool_arguments(tool_name):

    if tool_name == "calculator":

        a = float(input("First number: "))
        b = float(input("Second number: "))

        return {"a": a, "b": b}

    if tool_name == "word_counter":

        text = input("Enter your text: ")

        return {"text": text}

    if tool_name == "send_proposal":

        client = input("Client name: ")
        proposal = input("Proposal details: ")

        return {
            "client_name": client,
            "proposal": proposal
        }

    return {}


def run_aegis():

    print("\n========== AEGIS RUNTIME ==========")

    registry = build_registry()
    memory = AgentMemory()

    # 1. Receive goal
    goal = input("\nEnter your goal: ").strip()

    if not goal:
        print("ERROR: Goal cannot be empty.")
        return

    # 2. Generate plan
    plan = create_plan(goal)

    print("\n[PLANNING ENGINE]")

    for number, task in enumerate(plan, start=1):
        print(f"{number}. {task}")

    # 3. Record memory
    memory.add_context("goal", goal)

    task_record = memory.save_task(
        goal,
        plan,
        "PLANNED"
    )

    # 4. Show available tools
    print("\n[AVAILABLE TOOLS]")
    registry.list_tools()

    # 5. Select tool
    tool_name = input("\nSelect a tool: ").strip()

    if tool_name not in registry.tools:

        result = registry.execute(tool_name)

    else:

        # Connect the risk classifier to tool policies
        action_mapping = {
            "calculator": "analyze",
            "word_counter": "analyze",
            "send_proposal": "send"
        }

        action_risk = classify_risk(
            action_mapping[tool_name]
        )

        tool_risk = registry.tools[tool_name]["risk"]

        # Fail closed if policies disagree
        if action_risk != tool_risk:

            result = {
                "status": "BLOCKED",
                "message": "Risk policy mismatch."
            }

        else:

            try:
                arguments = get_tool_arguments(tool_name)

                approved = False

                if tool_risk == "HIGH":

                    print("\n[HUMAN APPROVAL REQUIRED]")

                    approval = input(
                        "Type APPROVE to continue: "
                    ).strip()

                    approved = approval == "APPROVE"

                result = registry.execute(
                    tool_name,
                    arguments,
                    approved
                )

            except (ValueError, TypeError) as error:

                result = {
                    "status": "ERROR",
                    "message": str(error)
                }

    # 6. Update persistent memory
    if result["status"] == "SUCCESS":

        if tool_name == "send_proposal":
            task_record["status"] = "SIMULATED"
        else:
            task_record["status"] = "COMPLETED"

    else:
        task_record["status"] = result["status"]

    memory.save_memory()

    # 7. Report
    print("\n[AEGIS RESULT]")
    print(result)

    print("\n[MEMORY]")
    print("Task status:", task_record["status"])
    print("Task history:", len(memory.long_term_memory))

    print("\n========== AEGIS FINISHED ==========")


if __name__ == "__main__":
    run_aegis()
