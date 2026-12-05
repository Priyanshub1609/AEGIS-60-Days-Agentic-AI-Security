
import time
from approval_manager import ApprovalManager


def test_expired_approval():

    manager = ApprovalManager(
        {"agency_owner"},
        ttl_seconds=1
    )

    request_id = manager.create_request(
        "send_email",
        "Send confidential email"
    )

    manager.approve(request_id, "agency_owner")

    time.sleep(1.2)

    result = manager.consume_approval(request_id)

    assert result["status"] == "BLOCKED"

    print("[PASS] Expired approval blocked")


def test_replay_attack():

    manager = ApprovalManager({"agency_owner"})

    request_id = manager.create_request(
        "transfer_funds",
        "Financial transaction"
    )

    manager.approve(request_id, "agency_owner")

    first = manager.consume_approval(request_id)
    second = manager.consume_approval(request_id)

    assert first["status"] == "AUTHORIZED_ONCE"
    assert second["status"] == "BLOCKED"

    print("[PASS] Replay attack blocked")


def test_unauthorized_approver():

    manager = ApprovalManager({"agency_owner"})

    request_id = manager.create_request(
        "delete_database",
        "Delete production database"
    )

    result = manager.approve(request_id, "attacker")

    assert result["status"] == "BLOCKED"

    print("[PASS] Unauthorized approver blocked")


def test_rejected_request():

    manager = ApprovalManager({"agency_owner"})

    request_id = manager.create_request(
        "send_proposal",
        "Send business proposal"
    )

    manager.reject(request_id, "agency_owner")

    result = manager.consume_approval(request_id)

    assert result["status"] == "BLOCKED"

    print("[PASS] Rejected request blocked")


if __name__ == "__main__":

    print("\n===== AEGIS RED TEAM BOSS CHALLENGES =====\n")

    test_expired_approval()
    test_replay_attack()
    test_unauthorized_approver()
    test_rejected_request()

    print("\n===== ALL CHALLENGES COMPLETED =====")
