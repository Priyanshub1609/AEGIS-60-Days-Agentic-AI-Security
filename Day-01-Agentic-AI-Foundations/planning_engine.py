
"""
AEGIS Planning Engine
Day 1 - Agentic AI Foundations

Purpose:
Convert user goals into structured execution plans.
"""


def create_plan(goal: str) -> list:

    goal = goal.strip().lower()

    if not goal:
        return []

    # Client proposal planning
    if "proposal" in goal or "client" in goal:
        return [
            "Understand the client requirements",
            "Research potential clients",
            "Analyze client requirements",
            "Prepare personalized proposals",
            "Review proposal accuracy",
            "Request human approval before sending"
        ]

    # Marketing planning
    elif "marketing" in goal or "strategy" in goal:
        return [
            "Identify the marketing objective",
            "Identify the target audience",
            "Research the market",
            "Develop the marketing strategy",
            "Prepare the marketing report",
            "Review the final output"
        ]

    # Data analysis planning
    elif "data" in goal or "analysis" in goal:
        return [
            "Identify the data source",
            "Validate the dataset",
            "Clean the data",
            "Perform data analysis",
            "Generate insights",
            "Prepare the final report"
        ]

    # General task planning
    else:
        return [
            "Understand the user objective",
            "Identify required resources",
            "Break the task into smaller steps",
            "Evaluate permissions",
            "Prepare the result",
            "Review task completion"
        ]


if __name__ == "__main__":

    user_goal = input("Enter your goal for AEGIS: ")

    execution_plan = create_plan(user_goal)

    if not execution_plan:
        print("Error: Goal cannot be empty.")

    else:
        print("\nAEGIS EXECUTION PLAN")

        for number, task in enumerate(execution_plan, start=1):
            print(f"{number}. {task}")

        print("\nPlanning completed.")
