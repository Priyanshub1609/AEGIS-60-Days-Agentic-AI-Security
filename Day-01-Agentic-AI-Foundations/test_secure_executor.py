
from tool_registry import (
    ToolRegistry,
    calculator,
    word_counter,
    simulate_proposal_sender
)

from approval_manager import ApprovalManager
from secure_executor import SecureExecutor


registry = ToolRegistry()

registry.register_tool(
    "calculator", calculator, "Multiply numbers", "LOW"
)

registry.register_tool(
    "word_counter", word_counter, "Count words", "LOW"
)

registry.register_tool(
    "send_proposal",
    simulate_proposal_sender,
    "Send proposal simulation",
    "HIGH"
)

manager = ApprovalManager(
    authorized_approvers={"agency_owner"},
    ttl_seconds=300
)

executor = SecureExecutor(registry, manager)


print("\n===== AEGIS INTEGRATION TESTS =====")

# Test 1: LOW risk execution
print("\nTest 1: LOW risk tool")

print(
    executor.request_execution(
        "calculator",
        {"a": 250, "b": 40}
    )
)

# Test 2: HIGH risk request
print("\nTest 2: HIGH risk request")

request = executor.request_execution(
    "send_proposal",
    {
        "client_name": "ABC Company",
        "proposal": "AI Automation"
    }
)

print(request)

# Test 3: Unauthorized approver
print("\nTest 3: Unauthorized approver")

print(
    executor.approve_and_execute(
        request["request_id"],
        "attacker"
    )
)

# Test 4: Authorized approver
print("\nTest 4: Authorized approval")

result = executor.approve_and_execute(
    request["request_id"],
    "agency_owner"
)

print(result)

# Test 5: Replay attempt
print("\nTest 5: Replay attempt")

print(
    executor.approve_and_execute(
        request["request_id"],
        "agency_owner"
    )
)

# Test 6: Unknown tool
print("\nTest 6: Unknown tool")

print(
    executor.request_execution("delete_database")
)

print("\n===== INTEGRATION TESTS FINISHED =====")
