from fastapi import FastAPI, HTTPException, Depends, BackgroundTasks
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
import uvicorn
import os
from dotenv import load_dotenv
from sqlalchemy.orm import Session
from datetime import datetime, timedelta
import asyncio
from typing import List, Optional

from database import get_db, init_db
from models import Email, EmailResponse, Analytics
from services.email_service import EmailService
from services.ai_service import AIService
from services.analytics_service import AnalyticsService
from services.demo_service import DemoService
from schemas import (
    EmailResponse as EmailResponseSchema,
    EmailListResponse,
    AnalyticsResponse,
    SendEmailRequest
)

# Load environment variables
load_dotenv()

app = FastAPI(
    title="AI Communication Assistant",
    description="AI-Powered Email Management System",
    version="1.0.0"
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://127.0.0.1:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize services
email_service = EmailService()
ai_service = AIService()
analytics_service = AnalyticsService()
demo_service = DemoService()

# Check if we're in demo mode (no API keys provided)
DEMO_MODE = not os.getenv("OPENAI_API_KEY") or os.getenv("OPENAI_API_KEY") == "not-needed"

@app.on_event("startup")
async def startup_event():
    """Initialize database and start background tasks"""
    init_db()
    # Start background email processing
    asyncio.create_task(process_emails_background())

@app.get("/")
async def root():
    return {"message": "AI Communication Assistant API"}

@app.get("/health")
async def health_check():
    return {"status": "healthy", "timestamp": datetime.now()}

@app.get("/emails", response_model=EmailListResponse)
async def get_emails(
    skip: int = 0,
    limit: int = 50,
    priority: Optional[str] = None,
    sentiment: Optional[str] = None,
    db: Session = Depends(get_db)
):
    """Get filtered emails with optional filtering"""
    try:
        emails = email_service.get_emails(
            db=db,
            skip=skip,
            limit=limit,
            priority=priority,
            sentiment=sentiment
        )
        return EmailListResponse(emails=emails, total=len(emails))
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/emails/{email_id}")
async def get_email_details(email_id: int, db: Session = Depends(get_db)):
    """Get detailed information about a specific email"""
    try:
        email = email_service.get_email_by_id(db, email_id)
        if not email:
            raise HTTPException(status_code=404, detail="Email not found")
        
        # Generate AI response if not already generated
        if not email.ai_response:
            ai_response = await ai_service.generate_response(email)
            email.ai_response = ai_response
            db.commit()
        
        return email
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/emails/{email_id}/respond")
async def send_email_response(
    email_id: int,
    request: SendEmailRequest,
    background_tasks: BackgroundTasks,
    db: Session = Depends(get_db)
):
    """Send a response to an email"""
    try:
        email = email_service.get_email_by_id(db, email_id)
        if not email:
            raise HTTPException(status_code=404, detail="Email not found")
        
        # Send email in background
        background_tasks.add_task(
            email_service.send_response,
            email,
            request.response_text,
            request.include_ai_response
        )
        
        # Update email status
        email.status = "responded"
        email.responded_at = datetime.now()
        db.commit()
        
        return {"message": "Response sent successfully"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/analytics", response_model=AnalyticsResponse)
async def get_analytics(db: Session = Depends(get_db)):
    """Get analytics and statistics"""
    try:
        analytics = analytics_service.get_analytics(db)
        return analytics
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/emails/refresh")
async def refresh_emails(background_tasks: BackgroundTasks):
    """Manually trigger email refresh"""
    try:
        background_tasks.add_task(process_emails_background)
        return {"message": "Email refresh initiated"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

async def process_emails_background():
    """Background task to process emails"""
    while True:
        try:
            # Process emails every 5 minutes
            await asyncio.sleep(300)
            
            # Get database session
            db = next(get_db())
            
            # Fetch new emails
            new_emails = await email_service.fetch_new_emails(db)
            
            # Process each email
            for email in new_emails:
                # Categorize and prioritize
                email.priority = ai_service.determine_priority(email)
                email.sentiment = ai_service.analyze_sentiment(email)
                email.category = ai_service.categorize_email(email)
                
                # Generate AI response
                email.ai_response = await ai_service.generate_response(email)
                
                db.commit()
                
        except Exception as e:
            print(f"Error in background email processing: {e}")
            continue

if __name__ == "__main__":
    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=8000,
        reload=True
    )
