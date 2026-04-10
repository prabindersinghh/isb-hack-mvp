from sqlalchemy.orm import Session
from app.db.database import Device, Transaction as TransactionModel
from app.services.blockchain_service import BlockchainRegistrar, MismatchDetector
from app.utils.hash_utils import hash_customer_id
from app.config import settings


class FraudDetectionService:
    """
    Three-path fraud detection system:
    1. FAST PATH: Hash mismatch → BLOCK
    2. TELECOM SIGNALS: Screen share / high call volume
    3. RISK SCORING: Basic ML-like scoring
    """
    
    def __init__(self, db: Session):
        self.db = db
        self.blockchain = BlockchainRegistrar()
        self.mismatch_detector = MismatchDetector()
    
    def check_transaction(self, customer_id: str, provided_device_hash: str, 
                         amount: float, screen_share: bool = False,
                         call_count: int = 0) -> dict:
        """
        Multi-path fraud detection.
        Returns: {decision, reason, risk_score, details}
        """
        
        # PATH 1: FAST PATH - Hash Mismatch Detection (CRITICAL)
        devices = self.db.query(Device).filter(Device.customer_id == customer_id).all()
        
        if not devices:
            return self._create_response("BLOCK", "NO_DEVICE_REGISTERED", 500)
        
        registered_device = self.db.query(Device).filter(
            Device.customer_id == customer_id,
            Device.device_hash == provided_device_hash
        ).first()
        
        if not registered_device:
            return self._create_response(
                "BLOCK",
                "HASH_MISMATCH",
                400,
                details={
                    "provided_hash": provided_device_hash[:16] + "...",
                    "known_device_count": len(devices),
                    "fraud_type": "SIM_SWAP_SUSPECTED"
                }
            )
        
        device = registered_device
        
        # PATH 2: Telecom Signals (simulated)
        if screen_share:
            return self._create_response("BLOCK", "SCREEN_SHARE_DETECTED", 350,
                                        details={"signal": "screen_share_true"})
        
        if call_count > settings.HIGH_CALL_COUNT_THRESHOLD:
            return self._create_response("STEP_UP", "ABNORMAL_CALL_VOLUME", 200,
                                        details={"call_count": call_count})
        
        # PATH 3: Risk Scoring
        risk_score = self._calculate_risk_score(amount, device)
        
        if risk_score >= settings.RISK_SCORE_BLOCK_THRESHOLD:
            decision = "BLOCK"
            reason = "HIGH_RISK_SCORE"
        elif risk_score >= settings.RISK_SCORE_STEPUP_THRESHOLD:
            decision = "STEP_UP"
            reason = "MEDIUM_RISK_SCORE"
        else:
            decision = "APPROVE"
            reason = "LOW_RISK"
        
        return self._create_response(decision, reason, risk_score)
    
    def _calculate_risk_score(self, amount: float, device: Device) -> int:
        """
        Basic risk scoring logic:
        - Start at 0
        - +200 if amount > HIGH_TRANSACTION_AMOUNT
        - +100 if device is new (created < 1 hour ago)
        - +50 if device hasn't been used in 30 days
        """
        score = 0
        
        # High transaction amount
        if amount > settings.HIGH_TRANSACTION_AMOUNT:
            score += 200
        
        # New device (created recently)
        from datetime import datetime, timedelta
        if (datetime.utcnow() - device.created_at) < timedelta(hours=1):
            score += 100
        
        # Device not used recently
        if (datetime.utcnow() - device.last_used) > timedelta(days=30):
            score += 50
        
        return score
    
    def _create_response(self, decision: str, reason: str, risk_score: int,
                        details: dict = None) -> dict:
        """Create standardized response."""
        return {
            "decision": decision,
            "reason": reason,
            "risk_score": risk_score,
            "details": details or {}
        }
    
    def log_transaction(self, customer_id: str, device_hash: str, amount: float,
                       decision: str, reason: str, risk_score: int):
        """Log transaction to database and blockchain."""
        # Database log
        transaction = TransactionModel(
            customer_id=customer_id,
            device_hash=device_hash,
            amount=amount,
            decision=decision,
            reason=reason,
            risk_score=risk_score
        )
        self.db.add(transaction)
        self.db.commit()
        self.db.refresh(transaction)
        
        # Blockchain log
        self.blockchain.append_entry(
            device_hash=device_hash,
            customer_id_hash=hash_customer_id(customer_id),
            event_type="TRANSACTION",
            decision=decision,
            risk_score=risk_score,
            transaction_id=str(transaction.id),
            metadata={
                "amount": amount,
                "reason": reason
            }
        )
        
        return transaction
