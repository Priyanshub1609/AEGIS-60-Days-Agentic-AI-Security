class AgentPlanner:

    def create_plan(self,goal):

        goal = goal.lower()

        if "marketing" in goal:
            tasks = [
                "Research target market",
                "Identify the target Customers",
                "Analyze Competitors",
                "Select Marketing channels",
                "Prepare marketing strategy"
            ]

        elif "research" in goal:
            tasks = [
                "Identfy research topic",
                "Collect information",
                "Analyze collected information",
                "Prepare research report"
            ]

        elif "data" in goal or "analysis" in goal:
            tasks = [
                "Undersatand the datasets",
                "Clean the data",
                "Perform data analysis",
                "Generate the insights",
                "Prepare final report"
            ]

        else:
            tasks = [
                "Understand the objective",
                "Identify the required resources",
                "Determine execution steps",
                "Prepare final report"
            ]

        return{
            "goal": goal,
            "total_tasks": len(tasks),
            "plan": tasks
        }


if __name__=="__main__":
    planner = AgentPlanner()

    result = planner.create_plan(
        "Research cybersecurity threats"
    )

    print("AEGIS EXECUTION PLAN")
    print("--------------------")

    for number, task in enumerate(result["plan"], start=1):
        print(f"{number}. {task}")

    print("--------------------")
    print("Total Tasks: ",result["total_tasks"])