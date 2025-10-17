from sqlalchemy import Column, Integer, String, DateTime, Text, Boolean, Float, JSON
from datetime import datetime
import uuid
from .database import Base

def generate_uuid():
    return str(uuid.uuid4())

class SupportRequest(Base):
    __tablename__ = "support_requests"
    
    id = Column(String, primary_key=True, default=generate_uuid)
    client_id = Column(String, nullable=False)  # Which API client made request
    customer_id = Column(String, nullable=False)
    query = Column(Text, nullable=False)
    category = Column(String)  # billing, technical, general, etc.
    priority = Column(String, default="medium")
    
    # AI Response fields
    ai_response = Column(Text)
    model_used = Column(String)
    response_time = Column(Float)
    tokens_used = Column(Integer)
    confidence_score = Column(Float)
    
    # Metadata
    created_at = Column(DateTime, default=datetime.utcnow)
    ip_address = Column(String)
    user_agent = Column(String)

class Conversation(Base):
    __tablename__ = "conversations"
    
    id = Column(String, primary_key=True, default=generate_uuid)
    request_id = Column(String, nullable=False)
    role = Column(String)  # user, assistant, system
    content = Column(Text)
    timestamp = Column(DateTime, default=datetime.utcnow)

class APIUsage(Base):
    __tablename__ = "api_usage"
    
    id = Column(String, primary_key=True, default=generate_uuid)
    client_id = Column(String, nullable=False)
    endpoint = Column(String)
    tokens_used = Column(Integer)
    response_time = Column(Float)
    timestamp = Column(DateTime, default=datetime.utcnow)