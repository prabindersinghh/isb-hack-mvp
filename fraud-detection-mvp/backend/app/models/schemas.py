from datetime import datetime
from typing import Optional


class RegisterDeviceRequest:
    def __init__(self, customer_id: str, imei: str, email: str, phone: str, device_name: str):
        self.customer_id = customer_id
        self.imei = imei
        self.email = email
        self.phone = phone
        self.device_name = device_name


class RegisterDeviceResponse:
    def __init__(self, device_hash: str, customer_id: str, status: str):
        self.device_hash = device_hash
        self.customer_id = customer_id
        self.status = status
        self.timestamp = datetime.utcnow()


class TransactionCheckRequest:
    def __init__(self, customer_id: str, device_hash: str, amount: float, 
                 screen_share: bool = False, call_count: int = 0):
        self.customer_id = customer_id
        self.device_hash = device_hash
        self.amount = amount
        self.screen_share = screen_share
        self.call_count = call_count


class TransactionCheckResponse:
    def __init__(self, decision: str, reason: str, risk_score: int):
        self.decision = decision
        self.reason = reason
        self.risk_score = risk_score
        self.timestamp = datetime.utcnow()
