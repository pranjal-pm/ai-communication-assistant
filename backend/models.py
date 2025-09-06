from sqlalchemy import Column, Integer, String, Text, DateTime, Boolean, Float, ForeignKey
from sqlalchemy.orm import relationship
from database import Base
from datetime import datetime

class Email(Base):
    __tablename__ = "emails"
    
    id = Column(Integer, primary_key=True, index=True)
    sender_email = Column(String, index=True)
    sender_name = Column(String)
    subject = Column(String, index=True)
    body = Column(Text)
    received_at = Column(DateTime, default=datetime.utcnow)
    
    # AI Analysis
    priority = Column(String, default="normal")  # urgent, high, normal, low
    sentiment = Column(String, default="neutral")  # positive, negative, neutral
    category = Column(String, default="general")  # support, query, request, help
    confidence_score = Column(Float, default=0.0)
    
    # Response
    ai_response = Column(Text)
    status = Column(String, default="pending")  # pending, responded, resolved
    responded_at = Column(DateTime)
    
    # Extracted Information
    extracted_phone = Column(String)
    extracted_requirements = Column(Text)
    extracted_keywords = Column(Text)
    
    # Metadata
    is_read = Column(Boolean, default=False)
    is_archived = Column(Boolean, default=False)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

class EmailResponse(Base):
    __tablename__ = "email_responses"
    
    id = Column(Integer, primary_key=True, index=True)
    email_id = Column(Integer, ForeignKey("emails.id"))
    response_text = Column(Text)
    is_ai_generated = Column(Boolean, default=True)
    sent_at = Column(DateTime, default=datetime.utcnow)
    
    # Relationship
    email = relationship("Email", back_populates="responses")

# Add relationship to Email model
Email.responses = relationship("EmailResponse", back_populates="email")

class Analytics(Base):
    __tablename__ = "analytics"
    
    id = Column(Integer, primary_key=True, index=True)
    date = Column(DateTime, default=datetime.utcnow)
    total_emails = Column(Integer, default=0)
    urgent_emails = Column(Integer, default=0)
    positive_sentiment = Column(Integer, default=0)
    negative_sentiment = Column(Integer, default=0)
    neutral_sentiment = Column(Integer, default=0)
    responded_emails = Column(Integer, default=0)
    pending_emails = Column(Integer, default=0)
    avg_response_time = Column(Float, default=0.0)
