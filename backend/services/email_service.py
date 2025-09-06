import imaplib
import email
import re
from datetime import datetime, timedelta
from typing import List, Optional
from sqlalchemy.orm import Session
from models import Email
import os
from dotenv import load_dotenv
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

load_dotenv()

class EmailService:
    def __init__(self):
        self.imap_server = os.getenv("IMAP_SERVER", "imap.gmail.com")
        self.imap_port = int(os.getenv("IMAP_PORT", "993"))
        self.smtp_server = os.getenv("SMTP_SERVER", "smtp.gmail.com")
        self.smtp_port = int(os.getenv("SMTP_PORT", "587"))
        self.email_address = os.getenv("EMAIL_ADDRESS")
        self.email_password = os.getenv("EMAIL_PASSWORD")
        
        # Keywords for filtering support emails
        self.support_keywords = [
            "support", "query", "request", "help", "issue", "problem",
            "assistance", "ticket", "complaint", "inquiry", "question"
        ]

    async def fetch_new_emails(self, db: Session) -> List[Email]:
        """Fetch new emails from the email account"""
        try:
            # Connect to IMAP server
            mail = imaplib.IMAP4_SSL(self.imap_server, self.imap_port)
            mail.login(self.email_address, self.email_password)
            mail.select("INBOX")

            # Search for emails from the last 24 hours
            since_date = (datetime.now() - timedelta(days=1)).strftime("%d-%b-%Y")
            search_criteria = f'(SINCE "{since_date}")'
            
            status, messages = mail.search(None, search_criteria)
            
            if status != "OK":
                return []

            email_ids = messages[0].split()
            new_emails = []

            for email_id in email_ids[-50:]:  # Process last 50 emails
                status, msg_data = mail.fetch(email_id, "(RFC822)")
                
                if status != "OK":
                    continue

                raw_email = msg_data[0][1]
                email_message = email.message_from_bytes(raw_email)
                
                # Check if email is support-related
                if self._is_support_email(email_message):
                    email_obj = self._parse_email(email_message)
                    
                    # Check if email already exists
                    existing_email = db.query(Email).filter(
                        Email.sender_email == email_obj.sender_email,
                        Email.subject == email_obj.subject,
                        Email.received_at == email_obj.received_at
                    ).first()
                    
                    if not existing_email:
                        db.add(email_obj)
                        new_emails.append(email_obj)

            mail.close()
            mail.logout()
            db.commit()
            
            return new_emails

        except Exception as e:
            print(f"Error fetching emails: {e}")
            return []

    def _is_support_email(self, email_message) -> bool:
        """Check if email is support-related based on subject and content"""
        subject = email_message.get("Subject", "").lower()
        body = self._get_email_body(email_message).lower()
        
        # Check subject for support keywords
        subject_match = any(keyword in subject for keyword in self.support_keywords)
        
        # Check body for support keywords
        body_match = any(keyword in body for keyword in self.support_keywords)
        
        return subject_match or body_match

    def _get_email_body(self, email_message) -> str:
        """Extract email body text"""
        body = ""
        
        if email_message.is_multipart():
            for part in email_message.walk():
                if part.get_content_type() == "text/plain":
                    body += part.get_payload(decode=True).decode("utf-8", errors="ignore")
        else:
            body = email_message.get_payload(decode=True).decode("utf-8", errors="ignore")
        
        return body

    def _parse_email(self, email_message) -> Email:
        """Parse email message into Email object"""
        sender = email_message.get("From", "")
        sender_name, sender_email = self._parse_sender(sender)
        
        subject = email_message.get("Subject", "")
        body = self._get_email_body(email_message)
        
        # Parse received date
        date_str = email_message.get("Date", "")
        received_at = self._parse_date(date_str)
        
        # Extract information
        extracted_phone = self._extract_phone(body)
        extracted_requirements = self._extract_requirements(body)
        extracted_keywords = self._extract_keywords(subject + " " + body)
        
        return Email(
            sender_email=sender_email,
            sender_name=sender_name,
            subject=subject,
            body=body,
            received_at=received_at,
            extracted_phone=extracted_phone,
            extracted_requirements=extracted_requirements,
            extracted_keywords=extracted_keywords
        )

    def _parse_sender(self, sender: str) -> tuple:
        """Parse sender name and email"""
        if "<" in sender and ">" in sender:
            name = sender.split("<")[0].strip().strip('"')
            email = sender.split("<")[1].split(">")[0].strip()
        else:
            name = None
            email = sender.strip()
        
        return name, email

    def _parse_date(self, date_str: str) -> datetime:
        """Parse email date string"""
        try:
            # Try different date formats
            for fmt in ["%a, %d %b %Y %H:%M:%S %z", "%d %b %Y %H:%M:%S %z"]:
                try:
                    return datetime.strptime(date_str, fmt)
                except ValueError:
                    continue
            return datetime.now()
        except:
            return datetime.now()

    def _extract_phone(self, text: str) -> Optional[str]:
        """Extract phone number from text"""
        phone_pattern = r'(\+?1?[-.\s]?)?\(?([0-9]{3})\)?[-.\s]?([0-9]{3})[-.\s]?([0-9]{4})'
        match = re.search(phone_pattern, text)
        return match.group(0) if match else None

    def _extract_requirements(self, text: str) -> Optional[str]:
        """Extract customer requirements from text"""
        # Simple keyword-based extraction
        requirement_keywords = ["need", "want", "require", "looking for", "seeking"]
        sentences = text.split(".")
        
        for sentence in sentences:
            if any(keyword in sentence.lower() for keyword in requirement_keywords):
                return sentence.strip()
        
        return None

    def _extract_keywords(self, text: str) -> str:
        """Extract important keywords from text"""
        # Simple keyword extraction (can be enhanced with NLP)
        words = re.findall(r'\b\w+\b', text.lower())
        important_words = [word for word in words if len(word) > 3 and word not in ["this", "that", "with", "from", "they", "have", "been", "will", "were", "said", "each", "which", "their", "time", "would", "there", "could", "other", "after", "first", "well", "also", "where", "much", "some", "very", "when", "here", "just", "into", "over", "think", "your", "work", "know", "years", "most", "make", "more", "than", "its", "now", "find", "any", "new", "way", "may", "say", "use", "man", "day", "get", "come", "made", "may", "part"]]
        
        return ", ".join(important_words[:10])  # Return top 10 keywords

    def get_emails(self, db: Session, skip: int = 0, limit: int = 50, 
                   priority: Optional[str] = None, sentiment: Optional[str] = None) -> List[Email]:
        """Get emails with optional filtering"""
        query = db.query(Email).filter(Email.is_archived == False)
        
        if priority:
            query = query.filter(Email.priority == priority)
        if sentiment:
            query = query.filter(Email.sentiment == sentiment)
        
        return query.order_by(Email.received_at.desc()).offset(skip).limit(limit).all()

    def get_email_by_id(self, db: Session, email_id: int) -> Optional[Email]:
        """Get email by ID"""
        return db.query(Email).filter(Email.id == email_id).first()

    async def send_response(self, email: Email, response_text: str, include_ai_response: bool = True):
        """Send response to an email"""
        try:
            # Create email message
            msg = MIMEMultipart()
            msg["From"] = self.email_address
            msg["To"] = email.sender_email
            msg["Subject"] = f"Re: {email.subject}"
            
            # Add response text
            if include_ai_response and email.ai_response:
                full_response = f"{response_text}\n\n--- AI Generated Response ---\n{email.ai_response}"
            else:
                full_response = response_text
            
            msg.attach(MIMEText(full_response, "plain"))
            
            # Send email
            server = smtplib.SMTP(self.smtp_server, self.smtp_port)
            server.starttls()
            server.login(self.email_address, self.email_password)
            server.send_message(msg)
            server.quit()
            
            print(f"Response sent to {email.sender_email}")
            
        except Exception as e:
            print(f"Error sending response: {e}")
            raise e
