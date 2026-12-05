
"""
AEGIS Security Policy Engine
Day 1 - Afternoon Mission 2

Default-deny security policy.
"""

TOOL_POLICIES = {
    "calculator": {
        "risk": "LOW",
        "allowed": True,
        "requires_approval": False
    },
    "word_counter": {
        "risk": "LOW",
        "allowed": True,
        "requires_approval": False
    },
    "send_proposal": {
        "risk": "HIGH",
        "allowed": True,
        "requires_approval": True
    }
}


def evaluate_tool(tool_name, registered_tools):

    # Validate input
    if not isinstance(tool_name, str) or not tool_name.strip():
        return {
            "decision": "BLOCK",
            "reason": "Invalid tool name"
        }

    if not isinstance(registered_tools, dict):
        return {
            "decision": "BLOCK",
            "reason": "Invalid tool registry"
        }

    tool_name = tool_name.strip()

    # Verify registration
    if tool_name not in registered_tools:
        return {
            "decision": "BLOCK",
            "reason": "Tool is not registered"
        }

    # Verify security policy
    policy = TOOL_POLICIES.get(tool_name)

    if not policy:
        return {
            "decision": "BLOCK",
            "reason": "No security policy exists"
        }

    registered_risk = registered_tools[tool_name].get("risk")

    if registered_risk != policy["risk"]:
        return {
            "decision": "BLOCK",
            "reason": "Risk policy mismatch"
        }

    if not policy["allowed"]:
        return {
            "decision": "BLOCK",
            "reason": "Tool is not permitted"
        }

    # Approval decision
    if policy["requires_approval"]:
        return {
            "decision": "PENDING_APPROVAL",
            "reason": "Human approval required"
        }

    return {
        "decision": "ALLOW",
        "reason": "Policy checks passed"
    }


if __name__ == "__main__":

    # Simulated registered tools for testing
    registered_tools = {
        "calculator": {"risk": "LOW"},
        "word_counter": {"risk": "LOW"},
        "send_proposal": {"risk": "HIGH"}
    }

    test_cases = [
        "calculator",
        "word_counter",
        "send_proposal",
        "delete_database"
    ]

    print("\n===== AEGIS SECURITY POLICY ENGINE =====")

    for tool in test_cases:

        result = evaluate_tool(tool, registered_tools)

        print(f"\nTool: {tool}")
        print("Decision:", result["decision"])
        print("Reason:", result["reason"])

    print("\n===== SECURITY CHECK COMPLETE =====")
