from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.db.database import get_db
from app.services.blockchain_service import BlockchainRegistrar

router = APIRouter(prefix="/api/blockchain", tags=["blockchain"])


@router.get("/history/{device_hash}")
async def get_device_history(device_hash: str, db: Session = Depends(get_db)):
    """Get blockchain history for a device (immutable ledger)."""
    blockchain = BlockchainRegistrar()
    history = blockchain.get_device_history(device_hash)
    
    return {
        "device_hash": device_hash[:16] + "...",
        "total_entries": len(history),
        "entries": history
    }


@router.get("/ledger")
async def get_full_ledger(db: Session = Depends(get_db)):
    """Get full blockchain ledger (immutable, append-only)."""
    blockchain = BlockchainRegistrar()
    entries = blockchain.get_all_entries()
    
    return {
        "total_entries": len(entries),
        "entries": entries
    }
