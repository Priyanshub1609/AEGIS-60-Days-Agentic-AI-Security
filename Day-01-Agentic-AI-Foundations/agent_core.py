# AEGIS Agent Core
# Day 1 - Agentic AI Foundations

ACTION_POLICIES = {
    "analyze": "LOW",
    "research": "LOW",
    "draft": "LOW",
    "send": "HIGH",
    "delete": "HIGH",
    "publish": "HIGH",
    "purchase": "HIGH"
}

def classify_risk(action):
    action = action.lower().strip()

    if action not in ACTION_POLICIES:
        return "UNKNOWN"

    return ACTION_POLICIES[action]

if __name__ == "__main__":
    action = input("Enter an action: ")


    risk = classify_risk(action)

    print(f"Action: {action}")
    print(f"Risk Level: {risk}")