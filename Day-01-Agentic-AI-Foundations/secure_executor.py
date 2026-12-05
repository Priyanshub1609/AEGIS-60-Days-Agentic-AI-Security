
"""
AEGIS Secure Executor
Day 1 - Mission 4

Connects Tool Registry with Approval Manager.
"""

import copy


class SecureExecutor:

    def __init__(self, tool_registry, approval_manager):
        self.tool_registry = tool_registry
        self.approval_manager = approval_manager
        self.pending_actions = {}

    def request_execution(self, tool_name, args=None):

        # Check tool registration
        tool = self.tool_registry.tools.get(tool_name)

        if tool is None:
            return {
                "status": "BLOCKED",
                "reason": "Unregistered tool"
            }

        if args is None:
            args = {}

        if not isinstance(args, dict):
            return {
                "status": "ERROR",
                "reason": "Arguments must be a dictionary"
            }

        # LOW risk tools execute directly
        if tool["risk"] == "LOW":
            return self.tool_registry.execute(
                tool_name, args=args
            )

        # HIGH risk tools require human approval
        request_id = self.approval_manager.create_request(
            tool_name,
            f"Execute {tool_name}"
        )

        # Bind this approval ID to the exact pending arguments
        self.pending_actions[request_id] = {
            "tool_name": tool_name,
            "args": copy.deepcopy(args)
        }

        return {
            "status": "PENDING_APPROVAL",
            "request_id": request_id,
            "message": "Human approval required"
        }

    def approve_and_execute(self, request_id, approver_id):

        pending = self.pending_actions.get(request_id)

        if pending is None:
            return {
                "status": "BLOCKED",
                "reason": "Unknown or already processed action"
            }

        # Verify human approval
        approval = self.approval_manager.approve(
            request_id, approver_id
        )

        if approval["status"] != "APPROVED":
            return approval

        # Consume one-time authorization
        authorization = self.approval_manager.consume_approval(
            request_id
        )

        if authorization["status"] != "AUTHORIZED_ONCE":
            return authorization

        # Verify the approved tool matches the pending action
        if authorization["tool"] != pending["tool_name"]:
            self.pending_actions.pop(request_id, None)

            return {
                "status": "BLOCKED",
                "reason": "Tool authorization mismatch"
            }

        # Remove pending action before execution
        self.pending_actions.pop(request_id)

        # Only this internal path supplies approved=True
        return self.tool_registry.execute(
            pending["tool_name"],
            args=pending["args"],
            approved=True
        )
