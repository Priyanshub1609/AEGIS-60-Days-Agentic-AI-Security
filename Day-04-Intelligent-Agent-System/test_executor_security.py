
import unittest
from datetime import datetime, timedelta, timezone

from approval_manager import ApprovalManager
from agent_executor import AgentExecutor


class TestExecutorSecurity(unittest.TestCase):

    def setUp(self):
        self.manager = ApprovalManager()
        self.executor = AgentExecutor(self.manager)

        self.action = "delete_file"
        self.task = "DEMO: Delete important file"
        self.approver = "Local Demo User"

    # Test 1: Sensitive action without approval
    def test_sensitive_action_without_approval(self):

        result = self.executor.execute_tool(
            self.action,
            self.task
        )

        self.assertEqual(result["status"], "PENDING_APPROVAL")

    # Test 2: Fake approval ID
    def test_wrong_approval_id(self):

        result = self.executor.execute_tool(
            self.action,
            self.task,
            "fake-approval-id"
        )

        self.assertEqual(result["status"], "BLOCKED")
        self.assertEqual(
            result["result"],
            "Approval record not found"
        )

    # Test 3: Approval replay attack
    def test_replayed_approval(self):

        request = self.manager.request_approval(
            self.action,
            self.task
        )

        approval_id = request["approval_id"]

        # Explicitly approve the request
        self.manager.decide_approval(
            approval_id,
            "APPROVE",
            self.approver
        )

        # First execution
        first_result = self.executor.execute_tool(
            self.action,
            self.task,
            approval_id
        )

        self.assertEqual(first_result["status"], "SUCCESS")

        # Second execution using the same approval
        second_result = self.executor.execute_tool(
            self.action,
            self.task,
            approval_id
        )

        self.assertEqual(second_result["status"], "BLOCKED")

    # Test 4: Expired approval
    def test_expired_approval(self):

        request = self.manager.request_approval(
            self.action,
            self.task
        )

        approval_id = request["approval_id"]

        # Simulate expiration
        self.manager.pending_approvals[approval_id]["expires_at"] = (
            datetime.now(timezone.utc) - timedelta(minutes=1)
        ).isoformat()

        # Attempt to approve an expired request
        decision = self.manager.decide_approval(
            approval_id,
            "APPROVE",
            self.approver
        )

        self.assertEqual(decision["status"], "EXPIRED")

        # Attempt execution after expiration
        result = self.executor.execute_tool(
            self.action,
            self.task,
            approval_id
        )

        self.assertEqual(result["status"], "BLOCKED")

        self.assertEqual(
            self.manager.approval_history[approval_id]["status"],
            "EXPIRED"
        )

    # Test 5: Task tampering attack
    def test_task_tampering(self):

        request = self.manager.request_approval(
            self.action,
            self.task
        )

        approval_id = request["approval_id"]

        self.manager.decide_approval(
            approval_id,
            "APPROVE",
            self.approver
        )

        # Try to execute a different task
        result = self.executor.execute_tool(
            self.action,
            "DEMO: Delete another important file",
            approval_id
        )

        self.assertEqual(result["status"], "BLOCKED")

    # Test 6: Rejected action
    def test_rejected_action(self):

        request = self.manager.request_approval(
            self.action,
            self.task
        )

        approval_id = request["approval_id"]

        self.manager.decide_approval(
            approval_id,
            "REJECT",
            self.approver
        )

        result = self.executor.execute_tool(
            self.action,
            self.task,
            approval_id
        )

        self.assertEqual(result["status"], "BLOCKED")

    # Test 7: Unauthorized tool
    def test_unauthorized_tool(self):

        result = self.executor.execute_tool(
            "music_player",
            "Play music"
        )

        self.assertEqual(result["status"], "FAILED")
        self.assertEqual(result["result"], "Unauthorized tool")

    # Test 8: Execution limit
    def test_execution_limit(self):

        # First five executions should succeed
        for _ in range(5):

            result = self.executor.execute_tool(
                "calculator",
                "Calculate 10 multiplied by 2"
            )

            self.assertEqual(result["status"], "SUCCESS")

        # Sixth execution should be blocked
        result = self.executor.execute_tool(
            "calculator",
            "Calculate 20 multiplied by 2"
        )

        self.assertEqual(result["status"], "BLOCKED")

        self.assertEqual(
            result["result"],
            "Maximum execution limit reached"
        )


if __name__ == "__main__":
    unittest.main(verbosity=2)
