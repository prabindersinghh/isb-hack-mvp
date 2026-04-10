import json
from datetime import datetime
from typing import List, Dict, Any
from app.config import settings


class BlockchainRegistrar:
    """Mock blockchain ledger for immutable fraud detection logs."""
    
    def __init__(self, log_file: str = settings.BLOCKCHAIN_LOG_FILE):
        self.log_file = log_file
        self._ensure_log_file()
    
    def _ensure_log_file(self):
        """Ensure log file exists."""
        try:
            with open(self.log_file, 'r') as f:
                json.load(f)
        except (FileNotFoundError, json.JSONDecodeError):
            with open(self.log_file, 'w') as f:
                json.dump({"entries": []}, f)
    
    def append_entry(self, device_hash: str, customer_id_hash: str, event_type: str,
                     decision: str, risk_score: int = None, transaction_id: str = None,
                     metadata: Dict[str, Any] = None) -> Dict[str, Any]:
        """
        Append an immutable entry to blockchain ledger.
        
        Args:
            device_hash: Hash of device IMEI
            customer_id_hash: Hashed customer ID
            event_type: REGISTRATION, TRANSACTION, FRAUD_ALERT
            decision: APPROVE, BLOCK, STEP_UP
            risk_score: Risk assessment score
            transaction_id: Reference to transaction
            metadata: Additional context
        
        Returns:
            Entry ID and confirmation
        """
        with open(self.log_file, 'r') as f:
            ledger = json.load(f)
        
        entry_id = len(ledger["entries"]) + 1
        entry = {
            "entry_id": entry_id,
            "device_hash": device_hash,
            "customer_id_hash": customer_id_hash,
            "event_type": event_type,
            "decision": decision,
            "risk_score": risk_score,
            "transaction_id": transaction_id,
            "timestamp": datetime.utcnow().isoformat(),
            "metadata": metadata or {}
        }
        
        ledger["entries"].append(entry)
        
        with open(self.log_file, 'w') as f:
            json.dump(ledger, f, indent=2)
        
        return entry
    
    def get_device_history(self, device_hash: str) -> List[Dict[str, Any]]:
        """Get all blockchain entries for a device."""
        with open(self.log_file, 'r') as f:
            ledger = json.load(f)
        
        return [e for e in ledger["entries"] if e["device_hash"] == device_hash]
    
    def get_all_entries(self) -> List[Dict[str, Any]]:
        """Get all blockchain entries."""
        with open(self.log_file, 'r') as f:
            ledger = json.load(f)
        return ledger["entries"]


class MismatchDetector:
    """Detect device hash mismatches (FAST PATH)."""
    
    @staticmethod
    def check_hash_mismatch(stored_hash: str, provided_hash: str) -> bool:
        """
        CRITICAL: Fast-path hash mismatch detection.
        
        If hashes don't match → IMMEDIATE BLOCK
        This is the primary fraud detection mechanism.
        """
        return stored_hash != provided_hash
