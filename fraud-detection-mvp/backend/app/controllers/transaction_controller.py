from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.db.database import get_db, Transaction
from app.services.fraud_detection_service import FraudDetectionService
from pydantic import BaseModel

router = APIRouter(prefix="/api/transaction", tags=["transaction"])


class TransactionCheckRequest(BaseModel):
    customer_id: str
    device_hash: str
    amount: float
    screen_share: bool = False
    call_count: int = 0


@router.post("/check")
async def check_transaction(
    req: TransactionCheckRequest,
    db: Session = Depends(get_db)
):
    """
    Check transaction for fraud using multi-path detection.
    
    Paths:
    1. FAST PATH: Hash mismatch → BLOCK
    2. Telecom signals (screen_share, call_count)
    3. Risk scoring
    """
    try:
        service = FraudDetectionService(db)
        
        # Run fraud check
        result = service.check_transaction(
            customer_id=req.customer_id,
            provided_device_hash=req.device_hash,
            amount=req.amount,
            screen_share=req.screen_share,
            call_count=req.call_count
        )
        
        # Log to blockchain
        service.log_transaction(
            customer_id=req.customer_id,
            device_hash=req.device_hash,
            amount=req.amount,
            decision=result["decision"],
            reason=result["reason"],
            risk_score=result["risk_score"]
        )
        
        return result
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.get("/history/{customer_id}")
async def get_transaction_history(customer_id: str, db: Session = Depends(get_db)):
    """Get transaction history for a customer."""
    transactions = db.query(Transaction).filter(
        Transaction.customer_id == customer_id
    ).order_by(Transaction.created_at.desc()).limit(50).all()
    
    return {
        "customer_id": customer_id,
        "total": len(transactions),
        "transactions": [
            {
                "id": t.id,
                "amount": t.amount,
                "decision": t.decision,
                "reason": t.reason,
                "risk_score": t.risk_score,
                "created_at": t.created_at.isoformat()
            }
            for t in transactions
        ]
    }
