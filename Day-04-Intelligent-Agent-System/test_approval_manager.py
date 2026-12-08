
import unittest
from datetime import datetime, timedelta, timezone

from approval_manager import ApprovalManager


class TestApprovalManager(unittest.TestCase):

    def setUp(self):
        self.manager = ApprovalManager()

        self.action = "delete_file"
        self.task = "DEMO: Delete important file"
        self.approver = "Local Demo User"

    # Test 1: Low-risk auto approval
    def test_low_risk_action(self):

        result = self.manager.request_approval(
            "calculate",
            "Calculate 10 plus 20"
        )

        self.assertEqual(result["status"], "AUTO_APPROVED")

    # Test 2: High-risk action requires approval
    def test_high_risk_action(self):

        result = self.manager.request_approval(
            self.action,
            self.task
        )

        self.assertEqual(result["status"], "PENDING")
        self.assertEqual(result["action"], self.action)
        self.assertEqual(result["task"], self.task)

    # Test 3: Successful approval
    def test_approval_success(self):

        request = self.manager.request_approval(
            self.action,
            self.task
        )

        result = self.manager.decide_approval(
            request["approval_id"],
            "APPROVE",
            self.approver
        )

        self.assertEqual(result["status"], "APPROVED")
        self.assertEqual(result["approver"], self.approver)

    # Test 4: Duplicate approval prevention
    def test_duplicate_approval(self):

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

        result = self.manager.decide_approval(
            approval_id,
            "APPROVE",
            self.approver
        )

        self.assertEqual(result["status"], "FAILED")

    # Test 5: Invalid decision
    def test_invalid_decision(self):

        request = self.manager.request_approval(
            self.action,
            self.task
        )

        result = self.manager.decide_approval(
            request["approval_id"],
            "MAYBE",
            self.approver
        )

        self.assertEqual(result["status"], "FAILED")

    # Test 6: Expired approval
    def test_expired_approval(self):

        request = self.manager.request_approval(
            self.action,
            self.task
        )

        approval_id = request["approval_id"]

        # Simulate an expired request
        self.manager.pending_approvals[approval_id]["expires_at"] = (
            datetime.now(timezone.utc) - timedelta(minutes=1)
        ).isoformat()

        result = self.manager.decide_approval(
            approval_id,
            "APPROVE",
            self.approver
        )

        self.assertEqual(result["status"], "EXPIRED")

    # Test 7: Rejection
    def test_rejected_action(self):

        request = self.manager.request_approval(
            self.action,
            self.task
        )

        result = self.manager.decide_approval(
            request["approval_id"],
            "REJECT",
            self.approver
        )

        self.assertEqual(result["status"], "REJECTED")

    # Test 8: Successful approval consumption
    def test_approval_consumption(self):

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

        result = self.manager.consume_approval(
            approval_id,
            self.action,
            self.task
        )

        self.assertEqual(result["status"], "APPROVED")

    # Test 9: Task mismatch prevention
    def test_task_mismatch(self):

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

        result = self.manager.consume_approval(
            approval_id,
            self.action,
            "DEMO: Delete another file"
        )

        self.assertEqual(result["status"], "BLOCKED")

    # Test 10: Approval replay prevention
    def test_approval_replay(self):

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

        first_result = self.manager.consume_approval(
            approval_id,
            self.action,
            self.task
        )

        second_result = self.manager.consume_approval(
            approval_id,
            self.action,
            self.task
        )

        self.assertEqual(first_result["status"], "APPROVED")
        self.assertEqual(second_result["status"], "BLOCKED")


if __name__ == "__main__":

    unittest.main(verbosity=2)
