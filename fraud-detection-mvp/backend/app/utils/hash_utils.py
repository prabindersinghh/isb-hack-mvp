import hashlib
import secrets
from typing import Tuple


def generate_device_hash(imei: str, salt: str = None) -> Tuple[str, str]:
    """
    Generate a hash for device IMEI (simulated).
    Returns: (device_hash, salt)
    """
    if salt is None:
        salt = secrets.token_hex(16)
    
    combined = f"{imei}:{salt}"
    device_hash = hashlib.sha256(combined.encode()).hexdigest()
    
    return device_hash, salt


def hash_customer_id(customer_id: str) -> str:
    """Hash customer ID for privacy in blockchain logs."""
    return hashlib.sha256(customer_id.encode()).hexdigest()[:16]


def verify_device_hash(imei: str, stored_hash: str, salt: str) -> bool:
    """Verify if IMEI matches stored hash."""
    generated_hash, _ = generate_device_hash(imei, salt)
    return generated_hash == stored_hash
