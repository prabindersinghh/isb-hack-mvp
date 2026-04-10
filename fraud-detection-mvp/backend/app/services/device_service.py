from sqlalchemy.orm import Session
from app.db.database import Device, User
from app.services.blockchain_service import BlockchainRegistrar
from app.utils.hash_utils import generate_device_hash, hash_customer_id


class DeviceService:
    """Handle device registration and retrieval."""
    
    @staticmethod
    def register_device(db: Session, customer_id: str, imei: str, email: str,
                       phone: str, device_name: str) -> dict:
        """
        Register a new device for a customer.
        
        Returns device_hash for future transaction checks.
        """
        # Check if customer exists
        user = db.query(User).filter(User.customer_id == customer_id).first()
        
        if not user:
            # Create new user
            user = User(customer_id=customer_id, email=email, phone=phone)
            db.add(user)
            db.commit()
        
        # Generate device hash
        device_hash, salt = generate_device_hash(imei)
        
        # Check if device already registered
        existing_device = db.query(Device).filter(Device.imei == imei).first()
        if existing_device:
            return {
                "status": "error",
                "message": "Device already registered",
                "device_hash": existing_device.device_hash
            }
        
        # Register device
        device = Device(
            customer_id=customer_id,
            device_hash=device_hash,
            salt=salt,
            imei=imei,
            device_name=device_name
        )
        db.add(device)
        db.commit()
        db.refresh(device)

        BlockchainRegistrar().append_entry(
            device_hash=device_hash,
            customer_id_hash=hash_customer_id(customer_id),
            event_type="REGISTRATION",
            decision="APPROVE",
            risk_score=None,
            transaction_id=None,
            metadata={
                "device_name": device_name,
                "device_imei_hash": device_hash[:12] + "..."
            }
        )
        
        return {
            "status": "success",
            "customer_id": customer_id,
            "device_hash": device_hash,
            "device_name": device_name,
            "message": "Device registered successfully"
        }
    
    @staticmethod
    def get_device_by_hash(db: Session, device_hash: str) -> Device:
        """Retrieve device by hash."""
        return db.query(Device).filter(Device.device_hash == device_hash).first()
    
    @staticmethod
    def get_devices_by_customer(db: Session, customer_id: str) -> list:
        """Get all devices for a customer."""
        return db.query(Device).filter(Device.customer_id == customer_id).all()
