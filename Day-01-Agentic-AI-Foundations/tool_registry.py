
"""
AEGIS Tool Registry
Day 1 - Mission 2

Register, validate and execute authorized tools.
"""


class ToolRegistry:

    def __init__(self):
        self.tools = {}

    def register_tool(self, name, function, description, risk="LOW"):

        if not name or not name.isidentifier():
            raise ValueError("Invalid tool name")

        if not callable(function):
            raise ValueError("Tool must be callable")

        if name in self.tools:
            raise ValueError("Tool already registered")

        if risk not in ["LOW", "HIGH"]:
            raise ValueError("Invalid risk level")

        self.tools[name] = {
            "function": function,
            "description": description,
            "risk": risk
        }

    def list_tools(self):

        for name, details in self.tools.items():
            print(
                f"{name} | {details['risk']} | "
                f"{details['description']}"
            )

    def execute(self, name, args=None, approved=False):

        if name not in self.tools:
            return {
                "status": "BLOCKED",
                "message": "Tool is not registered"
            }

        if args is None:
            args = {}

        if not isinstance(args, dict):
            return {
                "status": "ERROR",
                "message": "Arguments must be a dictionary"
            }

        if not isinstance(approved, bool):
            return {
                "status": "ERROR",
                "message": "Invalid approval value"
            }

        tool = self.tools[name]

        if tool["risk"] == "HIGH" and not approved:
            return {
                "status": "PENDING_APPROVAL",
                "message": "Human approval required"
            }

        try:
            result = tool["function"](**args)

            return {
                "status": "SUCCESS",
                "result": result
            }

        except (TypeError, ValueError) as error:
            return {
                "status": "ERROR",
                "message": str(error)
            }


# TOOL FUNCTIONS

def calculator(a, b):

    if isinstance(a, bool) or not isinstance(a, (int, float)):
        raise ValueError("First input must be numeric")

    if isinstance(b, bool) or not isinstance(b, (int, float)):
        raise ValueError("Second input must be numeric")

    return a * b


def word_counter(text):

    if not isinstance(text, str):
        raise ValueError("Input must be text")

    return len(text.split())


def simulate_proposal_sender(client_name, proposal):

    if not client_name.strip() or not proposal.strip():
        raise ValueError("Client details cannot be empty")

    return f"Proposal prepared for {client_name} [SIMULATION ONLY]"


# REGISTER TOOLS

if __name__ == "__main__":

    aegis = ToolRegistry()

    aegis.register_tool(
        "calculator",
        calculator,
        "Multiply two numbers",
        "LOW"
    )

    aegis.register_tool(
        "word_counter",
        word_counter,
        "Count words in text",
        "LOW"
    )

    aegis.register_tool(
        "send_proposal",
        simulate_proposal_sender,
        "Simulate client proposal sending",
        "HIGH"
    )

    print("\n===== AEGIS TOOL REGISTRY =====")

    aegis.list_tools()

    print("\n===== TOOL EXECUTION =====")

    print("\nTest 1: Calculator")
    print(aegis.execute(
        "calculator", {"a": 250, "b": 40}
    ))

    print("\nTest 2: Word Counter")
    print(aegis.execute(
        "word_counter",
        {"text": "AEGIS is our AI agency director"}
    ))

    print("\nTest 3: Proposal without approval")
    print(aegis.execute(
        "send_proposal",
        {
            "client_name": "ABC Company",
            "proposal": "AI Automation"
        }
    ))

    print("\nTest 4: Unknown tool")
    print(aegis.execute("delete_database"))

    print("\n===== MISSION FINISHED =====")
