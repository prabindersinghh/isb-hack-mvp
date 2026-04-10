from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.db.database import get_db
from app.services.device_service import DeviceService
from pydantic import BaseModel

router = APIRouter(prefix="/api/device", tags=["device"])


class RegisterDeviceRequest(BaseModel):
    customer_id: str
    imei: str
    email: str
    phone: str
    device_name: str


@router.post("/register")
async def register_device(
    req: RegisterDeviceRequest,
    db: Session = Depends(get_db)
):
    """Register a new device for fraud detection."""
    try:
        result = DeviceService.register_device(
            db=db,
            customer_id=req.customer_id,
            imei=req.imei,
            email=req.email,
            phone=req.phone,
            device_name=req.device_name
        )
        return result
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.get("/list/{customer_id}")
async def list_devices(customer_id: str, db: Session = Depends(get_db)):
    """List all devices for a customer."""
    devices = DeviceService.get_devices_by_customer(db, customer_id)
    return {
        "customer_id": customer_id,
        "devices": [
            {
                "device_hash": d.device_hash,
                "device_name": d.device_name,
                "created_at": d.created_at.isoformat(),
                "last_used": d.last_used.isoformat()
            }
            for d in devices
        ]
    }
