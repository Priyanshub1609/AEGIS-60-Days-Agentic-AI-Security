class AgentReasoning:

    def understand_goal(self,user_goal):

        if not user_goal or not user_goal.strip():
            return {
                "status": "REJECTED",
                "reason": "Empty goal provided"
            }

        goal = user_goal.strip()

        return {
            "status": "SUCCESS",
            "original_goal": goal,
            "understood_goal": goal.lower(),
            "reasoning": "Goal successfully understood"
        }

if __name__ == "__main__":
    aegis = AgentReasoning()

    result = aegis.understand_goal(
        "Create a marketing strategy"
    )

    print(result)