from agent_core import classify_risk
from planning_engine import create_plan

def run_aegis():

    print("\n======= Welocome to AEGIS SYSTEM =======")

    # Step 1 : get user goal

    goal = input("\nWat should AEGIS accomplish? ").strip()

    if not goal:
        print("Error: Goal cannot be empty.")
        return

    # Step 2 : create execution plan
    execution_plan = create_plan(goal)

    print("\n[PLANNING ENGINE]")

    for number, task in enumerate(execution_plan, start=1):
        print(f"{number}. {task}")

    # step 3 : Identify requested action
    action = input(
        "\nWhat final action is required? "
    ).strip()

    if not action:
        print("Error: Action cannot be empty.")
        return

    # Step 4 : Classify risk of action
    risk = classify_risk(action)

    print("\n[SECURITY ENGINE]")
    print("Requested action: ", action)
    print("Risk level: ", risk)

    # Step 5: Apply approval policy

    if risk == "UNKNOWN":
        print("BLOCKED: Unknown action")
        return

    if risk == "HIGH":
        print("\n [HUMAN APPROVAL REQUIRED]")

        approval = input("Type Approve to authorize the simulated action: ").strip()

        if approval != "APPROVE":
            print("Action rejected or approval not granted.")
            return

        print("Approval recorded.")

    # Report outcome
    print("\n[AEGIS ORCHESTRATOR]")
    print("Plan prepared successfully.")
    print("Action passed the current policy checks.")
    print("Execution readiness: SIMULATION only")
    print("\n======= AEGIS FINISHED ======")

if __name__ == "__main__":
    run_aegis()