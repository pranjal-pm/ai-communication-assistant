import os
from typing import Optional
from models import Email
from dotenv import load_dotenv
import re
import json
import requests
from transformers import pipeline
import torch

load_dotenv()

class AIService:
    def __init__(self):
        # Use free Hugging Face API instead of OpenAI
        self.hf_api_url = "https://api-inference.huggingface.co/models/microsoft/DialoGPT-medium"
        self.hf_headers = {"Authorization": f"Bearer hf_demo"}  # Free demo token
        
        # Initialize sentiment analysis model (local)
        try:
            self.sentiment_analyzer = pipeline(
                "sentiment-analysis",
                model="cardiffnlp/twitter-roberta-base-sentiment-latest",
                return_all_scores=True
            )
        except:
            # Fallback to a simpler model if the above fails
            self.sentiment_analyzer = pipeline(
                "sentiment-analysis",
                model="distilbert-base-uncased-finetuned-sst-2-english",
                return_all_scores=True
            )
        
        # Priority keywords
        self.urgent_keywords = [
            "urgent", "asap", "immediately", "critical", "emergency", "cannot access",
            "broken", "down", "not working", "error", "failed", "issue", "problem",
            "help", "support", "ticket", "complaint", "frustrated", "angry"
        ]
        
        self.high_priority_keywords = [
            "important", "priority", "soon", "today", "need help", "question",
            "inquiry", "request", "assistance", "guidance"
        ]

    def analyze_sentiment(self, email: Email) -> str:
        """Analyze sentiment of email content"""
        try:
            # Combine subject and body for analysis
            text = f"{email.subject} {email.body}"
            
            # Truncate text if too long
            if len(text) > 512:
                text = text[:512]
            
            # Get sentiment scores
            results = self.sentiment_analyzer(text)
            
            # Find the highest scoring sentiment
            best_sentiment = max(results[0], key=lambda x: x['score'])
            sentiment_label = best_sentiment['label'].lower()
            
            # Map to our sentiment categories
            if sentiment_label in ['negative', 'anger', 'fear', 'sadness']:
                return "negative"
            elif sentiment_label in ['positive', 'joy', 'love', 'optimism']:
                return "positive"
            else:
                return "neutral"
                
        except Exception as e:
            print(f"Error in sentiment analysis: {e}")
            return "neutral"

    def determine_priority(self, email: Email) -> str:
        """Determine priority level of email"""
        try:
            text = f"{email.subject} {email.body}".lower()
            
            # Check for urgent keywords
            urgent_count = sum(1 for keyword in self.urgent_keywords if keyword in text)
            high_priority_count = sum(1 for keyword in self.high_priority_keywords if keyword in text)
            
            # Check for multiple exclamation marks or caps
            exclamation_count = text.count('!')
            caps_ratio = sum(1 for c in text if c.isupper()) / len(text) if text else 0
            
            # Determine priority
            if urgent_count >= 2 or exclamation_count >= 3 or caps_ratio > 0.3:
                return "urgent"
            elif urgent_count >= 1 or high_priority_count >= 2 or exclamation_count >= 2:
                return "high"
            elif high_priority_count >= 1:
                return "normal"
            else:
                return "low"
                
        except Exception as e:
            print(f"Error in priority determination: {e}")
            return "normal"

    def categorize_email(self, email: Email) -> str:
        """Categorize email based on content"""
        try:
            text = f"{email.subject} {email.body}".lower()
            
            # Define category keywords
            categories = {
                "technical": ["error", "bug", "not working", "broken", "issue", "problem", "technical"],
                "billing": ["payment", "billing", "invoice", "charge", "refund", "money", "cost"],
                "account": ["account", "login", "password", "access", "profile", "settings"],
                "feature": ["feature", "request", "suggestion", "enhancement", "new", "add"],
                "general": ["question", "inquiry", "help", "information", "support"]
            }
            
            # Count keyword matches for each category
            category_scores = {}
            for category, keywords in categories.items():
                score = sum(1 for keyword in keywords if keyword in text)
                category_scores[category] = score
            
            # Return category with highest score
            if category_scores:
                best_category = max(category_scores, key=category_scores.get)
                return best_category if category_scores[best_category] > 0 else "general"
            
            return "general"
            
        except Exception as e:
            print(f"Error in email categorization: {e}")
            return "general"

    async def generate_response(self, email: Email) -> str:
        """Generate AI-powered response for email"""
        try:
            # Create context-aware prompt
            prompt = self._create_response_prompt(email)
            
            # Generate response using OpenAI
            response = await self._generate_openai_response(prompt, email)
            
            return response
            
        except Exception as e:
            print(f"Error generating AI response: {e}")
            return self._generate_fallback_response(email)

    def _create_response_prompt(self, email: Email) -> str:
        """Create context-aware prompt for response generation"""
        
        # Base prompt
        base_prompt = f"""
You are a professional customer support representative. Generate a helpful, empathetic, and contextually appropriate response to the following customer email.

Email Details:
- From: {email.sender_name or email.sender_email}
- Subject: {email.subject}
- Priority: {email.priority}
- Sentiment: {email.sentiment}
- Category: {email.category}

Email Content:
{email.body}

Guidelines:
1. Be professional and friendly
2. Acknowledge the customer's concern
3. Provide helpful information or next steps
4. If the sentiment is negative, show empathy and understanding
5. If urgent, prioritize immediate assistance
6. Keep the response concise but comprehensive
7. End with a clear call-to-action or next steps

Generate a response that addresses the customer's needs while maintaining a positive tone:
"""

        return base_prompt

    async def _generate_openai_response(self, prompt: str, email: Email) -> str:
        """Generate response using free Hugging Face API"""
        try:
            # Use Hugging Face free API for text generation
            response = requests.post(
                self.hf_api_url,
                headers=self.hf_headers,
                json={"inputs": prompt[:500]}  # Limit input length
            )
            
            if response.status_code == 200:
                result = response.json()
                if isinstance(result, list) and len(result) > 0:
                    generated_text = result[0].get("generated_text", "")
                    # Clean up the response
                    if generated_text:
                        # Remove the original prompt from the response
                        if prompt in generated_text:
                            generated_text = generated_text.replace(prompt, "").strip()
                        return generated_text[:500]  # Limit response length
            
            # If API fails, use fallback
            return self._generate_fallback_response(email)
            
        except Exception as e:
            print(f"Hugging Face API error: {e}")
            return self._generate_fallback_response(email)

    def _generate_fallback_response(self, email: Email) -> str:
        """Generate fallback response when AI service is unavailable"""
        
        # Template-based responses based on category and sentiment
        templates = {
            "technical": {
                "positive": "Thank you for reaching out! I understand you're experiencing a technical issue. Our technical team will investigate this matter and get back to you with a solution soon.",
                "negative": "I apologize for the technical difficulties you're experiencing. I understand how frustrating this must be. Let me escalate this to our technical team immediately for priority resolution.",
                "neutral": "Thank you for reporting this technical issue. Our team will look into this and provide you with an update shortly."
            },
            "billing": {
                "positive": "Thank you for your inquiry regarding billing. I'll review your account and provide you with the information you need.",
                "negative": "I apologize for any confusion with your billing. Let me investigate this matter and resolve it for you right away.",
                "neutral": "Thank you for contacting us about your billing inquiry. I'll look into this and get back to you with details."
            },
            "account": {
                "positive": "Thank you for reaching out about your account. I'll help you resolve this matter quickly.",
                "negative": "I apologize for the account issues you're experiencing. Let me assist you in resolving this immediately.",
                "neutral": "Thank you for your account inquiry. I'll investigate this and provide you with assistance."
            },
            "general": {
                "positive": "Thank you for your message! I'm here to help and will provide you with the information you need.",
                "negative": "I apologize for any inconvenience. I understand your concern and will do everything I can to help resolve this matter.",
                "neutral": "Thank you for contacting us. I'll review your inquiry and provide you with assistance."
            }
        }
        
        category = email.category if email.category in templates else "general"
        sentiment = email.sentiment if email.sentiment in templates[category] else "neutral"
        
        base_response = templates[category][sentiment]
        
        # Add urgency handling
        if email.priority == "urgent":
            base_response += " This has been marked as urgent and will be prioritized."
        
        # Add next steps
        base_response += " Please don't hesitate to reach out if you have any other questions."
        
        return base_response

    def extract_key_insights(self, email: Email) -> dict:
        """Extract key insights from email for analytics"""
        try:
            insights = {
                "word_count": len(email.body.split()),
                "has_phone": bool(email.extracted_phone),
                "has_requirements": bool(email.extracted_requirements),
                "urgency_indicators": sum(1 for keyword in self.urgent_keywords if keyword in email.body.lower()),
                "sentiment_score": self._calculate_sentiment_score(email),
                "response_time_needed": email.priority in ["urgent", "high"]
            }
            
            return insights
            
        except Exception as e:
            print(f"Error extracting insights: {e}")
            return {}

    def _calculate_sentiment_score(self, email: Email) -> float:
        """Calculate numerical sentiment score"""
        sentiment_scores = {"positive": 1.0, "neutral": 0.0, "negative": -1.0}
        return sentiment_scores.get(email.sentiment, 0.0)
