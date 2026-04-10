import os
from fastapi.testclient import TestClient
from app.db.database import init_db

DB_FILE = "fraud_detection.db"
LEDGER_FILE = "blockchain_ledger.json"


def reset_files():
    if os.path.exists(DB_FILE):
        os.remove(DB_FILE)
    if os.path.exists(LEDGER_FILE):
        os.remove(LEDGER_FILE)


def run_tests():
    reset_files()
    init_db()
    from app.main import app
    client = TestClient(app)

    print("[1] Register device")
    register_resp = client.post(
        "/api/device/register",
        json={
            "customer_id": "TESTUSER01",
            "imei": "999999999999999",
            "email": "tester@example.com",
            "phone": "+15555550000",
            "device_name": "Test Device"
        }
    )
    assert register_resp.status_code == 200, register_resp.text
    data = register_resp.json()
    assert data["status"] == "success"
    device_hash = data["device_hash"]
    print("  ✓ device_hash created", device_hash[:16], "...")

    print("[2] Same device transaction approves")
    approve_resp = client.post(
        "/api/transaction/check",
        json={
            "customer_id": "TESTUSER01",
            "device_hash": device_hash,
            "amount": 1000,
            "screen_share": False,
            "call_count": 0
        }
    )
    assert approve_resp.status_code == 200, approve_resp.text
    approve_data = approve_resp.json()
    assert approve_data["decision"] == "APPROVE"
    print("  ✓ APPROVE path OK")

    print("[3] Hash mismatch blocks transaction")
    mismatch_resp = client.post(
        "/api/transaction/check",
        json={
            "customer_id": "TESTUSER01",
            "device_hash": "0000000000000000000000000000000000000000000000000000000000000000",
            "amount": 1000,
            "screen_share": False,
            "call_count": 0
        }
    )
    assert mismatch_resp.status_code == 200, mismatch_resp.text
    mismatch_data = mismatch_resp.json()
    assert mismatch_data["decision"] == "BLOCK"
    assert mismatch_data["reason"] == "HASH_MISMATCH"
    print("  ✓ BLOCK on hash mismatch")

    print("[4] Screen-share blocks transaction")
    screen_resp = client.post(
        "/api/transaction/check",
        json={
            "customer_id": "TESTUSER01",
            "device_hash": device_hash,
            "amount": 1000,
            "screen_share": True,
            "call_count": 0
        }
    )
    assert screen_resp.status_code == 200, screen_resp.text
    screen_data = screen_resp.json()
    assert screen_data["decision"] == "BLOCK"
    assert screen_data["reason"] == "SCREEN_SHARE_DETECTED"
    print("  ✓ BLOCK on screen_share")

    print("[5] High call count triggers step-up")
    stepup_resp = client.post(
        "/api/transaction/check",
        json={
            "customer_id": "TESTUSER01",
            "device_hash": device_hash,
            "amount": 1000,
            "screen_share": False,
            "call_count": 10
        }
    )
    assert stepup_resp.status_code == 200, stepup_resp.text
    stepup_data = stepup_resp.json()
    assert stepup_data["decision"] == "STEP_UP"
    print("  ✓ STEP_UP on call_count")

    print("[6] Transaction history returns entries")
    history_resp = client.get("/api/transaction/history/TESTUSER01")
    assert history_resp.status_code == 200, history_resp.text
    history_data = history_resp.json()
    assert history_data["total"] >= 4
    print("  ✓ history contains transactions")

    print("[7] Blockchain ledger contains entries")
    ledger_resp = client.get("/api/blockchain/ledger")
    assert ledger_resp.status_code == 200, ledger_resp.text
    ledger_data = ledger_resp.json()
    assert ledger_data["total_entries"] >= 5
    print("  ✓ blockchain ledger filled")

    print("All backend API tests passed successfully.")


if __name__ == "__main__":
    run_tests()
