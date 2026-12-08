
import uuid
from datetime import datetime, timedelta, timezone


class ApprovalManager:

    def __init__(self):
        self.pending_approvals = {}
        self.approval_history = {}

        self.sensitive_actions = [
            "delete_file",
            "send_email",
            "execute_command",
            "modify_system",
            "transfer_money"
        ]

        self.approval_expiry_minutes = 5

    # 1. RISK CLASSIFICATION
    def classify_risk(self, action):
        if action in self.sensitive_actions:
            return "HIGH"

        return "LOW"

    # 2. CREATE APPROVAL REQUEST
    def request_approval(self, action, task):

        risk = self.classify_risk(action)

        if risk == "LOW":
            return {
                "status": "AUTO_APPROVED",
                "action": action,
                "task": task,
                "risk": risk
            }

        if not isinstance(task, str) or not task.strip():
            return {
                "status": "FAILED",
                "reason": "A valid task is required"
            }

        approval_id = str(uuid.uuid4())
        current_time = datetime.now(timezone.utc)

        approval = {
            "approval_id": approval_id,
            "action": action,
            "task": task.strip(),
            "risk": risk,
            "status": "PENDING",
            "approver": None,
            "created_at": current_time.isoformat(),
            "expires_at": (
                current_time + timedelta(
                    minutes=self.approval_expiry_minutes
                )
            ).isoformat()
        }

        self.pending_approvals[approval_id] = approval

        return approval.copy()

    # 3. EXPLICIT APPROVAL DECISION
    def decide_approval(self, approval_id, decision, approver):

        approval = self.pending_approvals.get(approval_id)

        if approval is None:
            return {
                "status": "FAILED",
                "reason": "Approval request not found"
            }

        if not isinstance(approver, str) or not approver.strip():
            return {
                "status": "FAILED",
                "reason": "Approver identity is required"
            }

        if decision not in ["APPROVE", "REJECT"]:
            return {
                "status": "FAILED",
                "reason": "Invalid approval decision"
            }

        current_time = datetime.now(timezone.utc)
        expiry_time = datetime.fromisoformat(
            approval["expires_at"]
        )

        if current_time >= expiry_time:
            approval["status"] = "EXPIRED"
            self.approval_history[approval_id] = approval.copy()
            del self.pending_approvals[approval_id]

            return {
                "status": "EXPIRED",
                "reason": "Approval request expired"
            }

        approval["status"] = (
            "APPROVED" if decision == "APPROVE" else "REJECTED"
        )
        approval["approver"] = approver.strip()
        approval["decided_at"] = current_time.isoformat()

        self.approval_history[approval_id] = approval.copy()
        del self.pending_approvals[approval_id]

        return {
            "status": approval["status"],
            "approval_id": approval_id,
            "action": approval["action"],
            "task": approval["task"],
            "approver": approval["approver"]
        }

    # 4. VERIFY AND CONSUME APPROVAL
    def consume_approval(self, approval_id, action, task):

        approval = self.approval_history.get(approval_id)

        if approval is None:
            return {
                "status": "BLOCKED",
                "reason": "Approval record not found"
            }

        if approval["status"] != "APPROVED":
            return {
                "status": "BLOCKED",
                "reason": "Approval is not available for execution"
            }

        if approval["action"] != action or approval["task"] != task.strip():
            return {
                "status": "BLOCKED",
                "reason": "Action or task does not match approval"
            }

        current_time = datetime.now(timezone.utc)
        expiry_time = datetime.fromisoformat(
            approval["expires_at"]
        )

        if current_time >= expiry_time:
            approval["status"] = "EXPIRED"

            return {
                "status": "BLOCKED",
                "reason": "Approval has expired"
            }

        # One-time use: mark consumed before returning success.
        approval["status"] = "CONSUMED"
        approval["consumed_at"] = current_time.isoformat()

        return {
            "status": "APPROVED",
            "approval_id": approval_id,
            "action": action,
            "task": task,
            "approver": approval["approver"]
        }


# 5. BASIC DEMONSTRATION
if __name__ == "__main__":

    manager = ApprovalManager()

    print("\n===== AEGIS SECURE APPROVAL DEMO =====")

    request = manager.request_approval(
        "delete_file",
        "DEMO: delete temporary_report.txt"
    )

    print("\nApproval request:")
    print(request)

    if request["status"] == "PENDING":

        decision = input(
            "\nApprove this action? (APPROVE/REJECT): "
        ).strip().upper()

        result = manager.decide_approval(
            request["approval_id"],
            decision,
            approver="Local Demo User"
        )

        print("\nDecision:")
        print(result)

        if result["status"] == "APPROVED":

            execution_check = manager.consume_approval(
                request["approval_id"],
                "delete_file",
                "DEMO: delete temporary_report.txt"
            )

            print("\nExecution authorization:")
            print(execution_check)

    print("\n===== DEMO COMPLETED =====")
