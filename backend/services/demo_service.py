"""
Demo service that provides sample data without requiring API keys
"""

import random
from datetime import datetime, timedelta
from typing import List
from models import Email

class DemoService:
    def __init__(self):
        self.sample_emails = [
            {
                "sender_email": "customer1@example.com",
                "sender_name": "John Smith",
                "subject": "URGENT: Cannot access my account - HELP NEEDED!",
                "body": "I'm extremely frustrated! I cannot log into my account and I have an important meeting in 2 hours. This is critical and I need immediate assistance. Please help me resolve this issue ASAP!",
                "priority": "urgent",
                "sentiment": "negative",
                "category": "account"
            },
            {
                "sender_email": "customer2@example.com",
                "sender_name": "Sarah Johnson",
                "subject": "Question about billing",
                "body": "Hi, I have a question about my recent bill. I noticed a charge that I don't recognize. Could you please help me understand what this charge is for? Thank you!",
                "priority": "normal",
                "sentiment": "neutral",
                "category": "billing"
            },
            {
                "sender_email": "customer3@example.com",
                "sender_name": "Mike Wilson",
                "subject": "Feature request for mobile app",
                "body": "I love using your service! I was wondering if you could add a dark mode feature to the mobile app? It would be really helpful for night-time usage. Keep up the great work!",
                "priority": "low",
                "sentiment": "positive",
                "category": "feature"
            },
            {
                "sender_email": "customer4@example.com",
                "sender_name": "Emily Davis",
                "subject": "Technical issue with login",
                "body": "I'm having trouble logging into the website. It keeps showing an error message. Can you please help me fix this?",
                "priority": "high",
                "sentiment": "negative",
                "category": "technical"
            },
            {
                "sender_email": "customer5@example.com",
                "sender_name": "David Brown",
                "subject": "Thank you for the great service",
                "body": "I just wanted to say thank you for the excellent customer service. Your team has been very helpful and responsive. Keep up the great work!",
                "priority": "low",
                "sentiment": "positive",
                "category": "general"
            }
        ]

    def generate_demo_emails(self, count: int = 10) -> List[Email]:
        """Generate demo emails for testing"""
        emails = []
        
        for i in range(count):
            # Pick a random sample email
            sample = random.choice(self.sample_emails)
            
            # Create variations
            email = Email(
                sender_email=sample["sender_email"],
                sender_name=sample["sender_name"],
                subject=sample["subject"],
                body=sample["body"],
                received_at=datetime.now() - timedelta(hours=random.randint(1, 48)),
                priority=sample["priority"],
                sentiment=sample["sentiment"],
                category=sample["category"],
                confidence_score=random.uniform(0.7, 0.95),
                ai_response=self._generate_demo_response(sample),
                status=random.choice(["pending", "responded", "pending"]),
                extracted_phone=self._generate_phone() if random.random() > 0.5 else None,
                extracted_requirements=self._generate_requirements(sample["category"]),
                extracted_keywords=self._generate_keywords(sample["body"]),
                is_read=random.choice([True, False]),
                is_archived=False
            )
            
            emails.append(email)
        
        return emails

    def _generate_demo_response(self, sample: dict) -> str:
        """Generate demo AI responses"""
        responses = {
            "urgent": {
                "account": "I understand this is urgent and I apologize for the inconvenience. Let me help you regain access to your account immediately. I'll need to verify your identity first, then I can reset your access. Please provide your account email and I'll get this sorted within the next 10 minutes.",
                "technical": "I understand how frustrating this technical issue must be. Let me escalate this to our technical team immediately for priority resolution. I'll personally monitor this case and ensure you get a solution as soon as possible.",
                "billing": "I understand this billing issue is urgent. Let me investigate this matter immediately and resolve it for you right away. I'll need to review your account details to provide you with a quick solution."
            },
            "high": {
                "technical": "Thank you for reporting this technical issue. Our team will look into this and provide you with an update shortly. I'll make sure this gets the attention it deserves.",
                "account": "I'll help you resolve this account issue quickly. Let me investigate what's causing the problem and get back to you with a solution.",
                "billing": "I'll investigate this billing matter for you right away. Let me review your account and provide you with a clear explanation of the charge."
            },
            "normal": {
                "billing": "Thank you for your billing inquiry. I'll look into this and get back to you with details about the charge you're asking about.",
                "general": "Thank you for contacting us. I'll review your inquiry and provide you with assistance.",
                "feature": "Thank you for the great suggestion! I'll pass this feedback along to our development team and add your request to our feature roadmap."
            },
            "low": {
                "feature": "Thank you for the excellent suggestion! I love that you brought this up. I'll pass this feedback along to our development team and add your request to our feature roadmap.",
                "general": "Thank you for the kind words! I'm thrilled to hear that you're enjoying our service. We really appreciate customers like you who help us improve our product."
            }
        }
        
        priority = sample["priority"]
        category = sample["category"]
        
        if priority in responses and category in responses[priority]:
            return responses[priority][category]
        elif category in responses.get("normal", {}):
            return responses["normal"][category]
        else:
            return "Thank you for contacting us. I'll review your inquiry and provide you with assistance."

    def _generate_phone(self) -> str:
        """Generate a random phone number"""
        return f"+1-{random.randint(100, 999)}-{random.randint(100, 999)}-{random.randint(1000, 9999)}"

    def _generate_requirements(self, category: str) -> str:
        """Generate demo requirements based on category"""
        requirements = {
            "technical": "Need immediate resolution for login issues",
            "billing": "Require explanation of unknown charges",
            "account": "Need account access restored urgently",
            "feature": "Request dark mode feature for mobile app",
            "general": "Seeking information about services"
        }
        return requirements.get(category, "General inquiry about services")

    def _generate_keywords(self, body: str) -> str:
        """Extract keywords from email body"""
        words = body.lower().split()
        keywords = [word for word in words if len(word) > 4 and word not in ["this", "that", "with", "from", "they", "have", "been", "will", "were", "said", "each", "which", "their", "time", "would", "there", "could", "other", "after", "first", "well", "also", "where", "much", "some", "very", "when", "here", "just", "into", "over", "think", "your", "work", "know", "years", "most", "make", "more", "than", "its", "now", "find", "any", "new", "way", "may", "say", "use", "man", "day", "get", "come", "made"]]
        return ", ".join(keywords[:5])  # Return top 5 keywords

    def get_demo_analytics(self) -> dict:
        """Generate demo analytics data"""
        return {
            "total_emails_24h": 47,
            "urgent_emails": 8,
            "responded_emails": 35,
            "pending_emails": 12,
            "sentiment_distribution": {
                "positive": 15,
                "negative": 12,
                "neutral": 20
            },
            "priority_distribution": {
                "urgent": 8,
                "high": 12,
                "normal": 20,
                "low": 7
            },
            "category_distribution": {
                "technical": 15,
                "billing": 10,
                "account": 8,
                "feature": 7,
                "general": 7
            },
            "avg_response_time": 2.3,
            "response_rate": 74.5,
            "hourly_distribution": {
                "00:00": 1, "01:00": 0, "02:00": 0, "03:00": 0, "04:00": 0, "05:00": 0,
                "06:00": 1, "07:00": 2, "08:00": 4, "09:00": 6, "10:00": 8, "11:00": 7,
                "12:00": 5, "13:00": 6, "14:00": 7, "15:00": 8, "16:00": 6, "17:00": 4,
                "18:00": 3, "19:00": 2, "20:00": 1, "21:00": 1, "22:00": 1, "23:00": 1
            },
            "top_senders": [
                {"email": "customer1@example.com", "name": "John Smith", "count": 5},
                {"email": "customer2@example.com", "name": "Sarah Johnson", "count": 4},
                {"email": "customer3@example.com", "name": "Mike Wilson", "count": 3}
            ],
            "trends": {
                "daily_counts": [
                    {"date": "2024-01-01", "count": 42},
                    {"date": "2024-01-02", "count": 38},
                    {"date": "2024-01-03", "count": 45},
                    {"date": "2024-01-04", "count": 52},
                    {"date": "2024-01-05", "count": 47},
                    {"date": "2024-01-06", "count": 41},
                    {"date": "2024-01-07", "count": 39}
                ],
                "trend_direction": "stable"
            },
            "timestamp": datetime.now().isoformat()
        }
