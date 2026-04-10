from sqlalchemy import create_engine, Column, Integer, String, Float, DateTime, Boolean, ForeignKey
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker, Session
from datetime import datetime
from app.config import settings

# Database setup
engine = create_engine(
    settings.DATABASE_URL,
    connect_args={"check_same_thread": False} if "sqlite" in settings.DATABASE_URL else {},
)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()


# Models
class User(Base):
    __tablename__ = "users"
    
    id = Column(Integer, primary_key=True, index=True)
    customer_id = Column(String, unique=True, index=True)
    email = Column(String, unique=True, index=True)
    phone = Column(String)
    created_at = Column(DateTime, default=datetime.utcnow)


class Device(Base):
    __tablename__ = "devices"
    
    id = Column(Integer, primary_key=True, index=True)
    customer_id = Column(String, ForeignKey("users.customer_id"), index=True)
    device_hash = Column(String, unique=True, index=True)
    salt = Column(String)
    imei = Column(String, unique=True, index=True)
    device_name = Column(String)
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    last_used = Column(DateTime, default=datetime.utcnow)


class Transaction(Base):
    __tablename__ = "transactions"
    
    id = Column(Integer, primary_key=True, index=True)
    customer_id = Column(String, ForeignKey("users.customer_id"), index=True)
    device_hash = Column(String, index=True)
    amount = Column(Float)
    decision = Column(String)  # APPROVE, BLOCK, STEP_UP
    reason = Column(String)
    risk_score = Column(Integer)
    created_at = Column(DateTime, default=datetime.utcnow)


class BlockchainLog(Base):
    __tablename__ = "blockchain_log"
    
    id = Column(Integer, primary_key=True, index=True)
    device_hash = Column(String, index=True)
    customer_id_hash = Column(String)
    event_type = Column(String)  # REGISTRATION, TRANSACTION, FRAUD_ALERT
    transaction_id = Column(String, nullable=True)
    risk_score = Column(Integer, nullable=True)
    decision = Column(String)
    timestamp = Column(DateTime, default=datetime.utcnow, index=True)
    metadata_json = Column(String, nullable=True)  # JSON


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


def init_db():
    """Initialize database tables."""
    Base.metadata.create_all(bind=engine)
