from pydantic import BaseModel, EmailStr
from typing import Optional, List
from datetime import datetime

class EmailBase(BaseModel):
    sender_email: str
    sender_name: Optional[str] = None
    subject: str
    body: str
    received_at: datetime

class EmailCreate(EmailBase):
    pass

class EmailResponse(BaseModel):
    id: int
    sender_email: str
    sender_name: Optional[str]
    subject: str
    body: str
    received_at: datetime
    priority: str
    sentiment: str
    category: str
    confidence_score: float
    ai_response: Optional[str]
    status: str
    responded_at: Optional[datetime]
    extracted_phone: Optional[str]
    extracted_requirements: Optional[str]
    extracted_keywords: Optional[str]
    is_read: bool
    is_archived: bool
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True

class EmailListResponse(BaseModel):
    emails: List[EmailResponse]
    total: int

class SendEmailRequest(BaseModel):
    response_text: str
    include_ai_response: bool = True

class AnalyticsResponse(BaseModel):
    total_emails_24h: int
    urgent_emails: int
    responded_emails: int
    pending_emails: int
    sentiment_distribution: dict
    priority_distribution: dict
    avg_response_time: float
    response_rate: float

class EmailFilter(BaseModel):
    priority: Optional[str] = None
    sentiment: Optional[str] = None
    category: Optional[str] = None
    date_from: Optional[datetime] = None
    date_to: Optional[datetime] = None
