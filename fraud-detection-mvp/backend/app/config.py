import os
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    # App
    APP_NAME: str = "Fraud Detection MVP"
    APP_VERSION: str = "1.0.0"
    DEBUG: bool = True
    
    # Database
    DATABASE_URL: str = "sqlite:///./fraud_detection.db"
    
    # API
    API_HOST: str = "0.0.0.0"
    API_PORT: int = 8000
    
    # Blockchain
    BLOCKCHAIN_LOG_FILE: str = "blockchain_ledger.json"
    
    # Fraud Detection Thresholds
    HIGH_TRANSACTION_AMOUNT: float = 10000.0
    HIGH_CALL_COUNT_THRESHOLD: int = 5
    RISK_SCORE_BLOCK_THRESHOLD: int = 300
    RISK_SCORE_STEPUP_THRESHOLD: int = 150
    
    class Config:
        env_file = ".env"


settings = Settings()
