
"""
AEGIS Human Approval Manager
Day 1 - Afternoon Mission 3

Features:
- Unique approval IDs
- Authorized approver allowlist
- Expiration
- Approval and rejection
- One-time authorization
"""

import secrets
from datetime import datetime, timezone, timedelta


class ApprovalManager:

    def __init__(self, authorized_approvers, ttl_seconds=300):

        if not authorized_approvers:
            raise ValueError("Approver list cannot be empty")

        if (
            not isinstance(ttl_seconds, (int, float))
            or isinstance(ttl_seconds, bool)
            or ttl_seconds <= 0
        ):
            raise ValueError("Invalid expiration time")

        self.authorized_approvers = set(authorized_approvers)
        self.ttl_seconds = ttl_seconds
        self.requests = {}

    def create_request(self, tool_name, action_summary):

        if not isinstance(tool_name, str) or not tool_name.strip():
            raise ValueError("Invalid tool name")

        if not isinstance(action_summary, str) or not action_summary.strip():
            raise ValueError("Invalid action description")

        now = datetime.now(timezone.utc)

        request_id = secrets.token_urlsafe(18)

        self.requests[request_id] = {
            "request_id": request_id,
            "tool_name": tool_name,
            "action_summary": action_summary,
            "status": "PENDING",
            "created_at": now,
            "expires_at": now + timedelta(
                seconds=self.ttl_seconds
            ),
            "approved_by": None,
            "consumed_at": None
        }

        return request_id

    def get_request(self, request_id):

        request = self.requests.get(request_id)

        if not request:
            return {"status": "BLOCKED", "reason": "Unknown request"}

        return {
            key: value.isoformat() if isinstance(value, datetime) else value
            for key, value in request.items()
        }

    def update_expiry(self, request):

        if (
            request["status"] in ["PENDING", "APPROVED"]
            and datetime.now(timezone.utc) >= request["expires_at"]
        ):
            request["status"] = "EXPIRED"

        return request["status"]

    def approve(self, request_id, approver_id):

        request = self.requests.get(request_id)

        if not request:
            return {"status": "BLOCKED", "reason": "Unknown request"}

        if not isinstance(approver_id, str) or approver_id not in self.authorized_approvers:
            return {"status": "BLOCKED", "reason": "Unauthorized approver"}

        self.update_expiry(request)

        if request["status"] != "PENDING":
            return {
                "status": "BLOCKED",
                "reason": f"Request is {request['status']}"
            }

        request["status"] = "APPROVED"
        request["approved_by"] = approver_id

        return {"status": "APPROVED"}

    def reject(self, request_id, approver_id):

        request = self.requests.get(request_id)

        if not request:
            return {"status": "BLOCKED", "reason": "Unknown request"}

        if not isinstance(approver_id, str) or approver_id not in self.authorized_approvers:
            return {"status": "BLOCKED", "reason": "Unauthorized approver"}

        self.update_expiry(request)

        if request["status"] != "PENDING":
            return {
                "status": "BLOCKED",
                "reason": f"Request is {request['status']}"
            }

        request["status"] = "REJECTED"

        return {"status": "REJECTED"}

    def consume_approval(self, request_id):

        request = self.requests.get(request_id)

        if not request:
            return {"status": "BLOCKED", "reason": "Unknown request"}

        self.update_expiry(request)

        if request["status"] != "APPROVED":
            return {
                "status": "BLOCKED",
                "reason": "Approval unavailable or already used"
            }

        request["status"] = "CONSUMED"
        request["consumed_at"] = datetime.now(timezone.utc)

        return {
            "status": "AUTHORIZED_ONCE",
            "tool": request["tool_name"]
        }


# ====================================
# AEGIS APPROVAL MANAGER DEMONSTRATION
# ====================================

if __name__ == "__main__":

    manager = ApprovalManager(
        authorized_approvers={"agency_owner"},
        ttl_seconds=300
    )

    request_id = manager.create_request(
        "send_proposal",
        "Prepare proposal for ABC Company"
    )

    print("\n===== AEGIS APPROVAL SYSTEM =====")

    print("\nRequest ID:", request_id)

    print("\nTest 1: Unauthorized approval")

    print(
        manager.approve(request_id, "unknown_user")
    )

    print("\nTest 2: Authorized approval")

    print(
        manager.approve(request_id, "agency_owner")
    )

    print("\nTest 3: First authorization consumption")

    print(
        manager.consume_approval(request_id)
    )

    print("\nTest 4: Replay attempt")

    print(
        manager.consume_approval(request_id)
    )

    print("\nFinal Request Record:")

    print(manager.get_request(request_id))

    print("\n===== APPROVAL TEST FINISHED =====")
