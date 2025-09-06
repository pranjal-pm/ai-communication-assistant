from sqlalchemy.orm import Session
from sqlalchemy import func, and_
from models import Email, Analytics
from datetime import datetime, timedelta
from typing import Dict, Any
import json

class AnalyticsService:
    def __init__(self):
        pass

    def get_analytics(self, db: Session) -> Dict[str, Any]:
        """Get comprehensive analytics for the dashboard"""
        try:
            # Time ranges
            now = datetime.utcnow()
            last_24h = now - timedelta(hours=24)
            last_7d = now - timedelta(days=7)
            
            # Basic counts
            total_emails_24h = db.query(Email).filter(
                Email.received_at >= last_24h
            ).count()
            
            urgent_emails = db.query(Email).filter(
                and_(
                    Email.received_at >= last_24h,
                    Email.priority == "urgent"
                )
            ).count()
            
            responded_emails = db.query(Email).filter(
                and_(
                    Email.received_at >= last_24h,
                    Email.status == "responded"
                )
            ).count()
            
            pending_emails = db.query(Email).filter(
                and_(
                    Email.received_at >= last_24h,
                    Email.status == "pending"
                )
            ).count()
            
            # Sentiment distribution
            sentiment_distribution = self._get_sentiment_distribution(db, last_24h)
            
            # Priority distribution
            priority_distribution = self._get_priority_distribution(db, last_24h)
            
            # Average response time
            avg_response_time = self._calculate_avg_response_time(db, last_7d)
            
            # Response rate
            response_rate = self._calculate_response_rate(db, last_24h)
            
            # Category distribution
            category_distribution = self._get_category_distribution(db, last_24h)
            
            # Hourly email distribution for the last 24 hours
            hourly_distribution = self._get_hourly_distribution(db, last_24h)
            
            # Top senders
            top_senders = self._get_top_senders(db, last_7d)
            
            # Recent trends
            trends = self._get_trends(db, last_7d)
            
            return {
                "total_emails_24h": total_emails_24h,
                "urgent_emails": urgent_emails,
                "responded_emails": responded_emails,
                "pending_emails": pending_emails,
                "sentiment_distribution": sentiment_distribution,
                "priority_distribution": priority_distribution,
                "category_distribution": category_distribution,
                "avg_response_time": avg_response_time,
                "response_rate": response_rate,
                "hourly_distribution": hourly_distribution,
                "top_senders": top_senders,
                "trends": trends,
                "timestamp": now.isoformat()
            }
            
        except Exception as e:
            print(f"Error getting analytics: {e}")
            return self._get_empty_analytics()

    def _get_sentiment_distribution(self, db: Session, since: datetime) -> Dict[str, int]:
        """Get sentiment distribution"""
        try:
            results = db.query(
                Email.sentiment,
                func.count(Email.id).label('count')
            ).filter(
                Email.received_at >= since
            ).group_by(Email.sentiment).all()
            
            distribution = {result.sentiment: result.count for result in results}
            
            # Ensure all sentiments are present
            for sentiment in ["positive", "negative", "neutral"]:
                if sentiment not in distribution:
                    distribution[sentiment] = 0
            
            return distribution
            
        except Exception as e:
            print(f"Error getting sentiment distribution: {e}")
            return {"positive": 0, "negative": 0, "neutral": 0}

    def _get_priority_distribution(self, db: Session, since: datetime) -> Dict[str, int]:
        """Get priority distribution"""
        try:
            results = db.query(
                Email.priority,
                func.count(Email.id).label('count')
            ).filter(
                Email.received_at >= since
            ).group_by(Email.priority).all()
            
            distribution = {result.priority: result.count for result in results}
            
            # Ensure all priorities are present
            for priority in ["urgent", "high", "normal", "low"]:
                if priority not in distribution:
                    distribution[priority] = 0
            
            return distribution
            
        except Exception as e:
            print(f"Error getting priority distribution: {e}")
            return {"urgent": 0, "high": 0, "normal": 0, "low": 0}

    def _get_category_distribution(self, db: Session, since: datetime) -> Dict[str, int]:
        """Get category distribution"""
        try:
            results = db.query(
                Email.category,
                func.count(Email.id).label('count')
            ).filter(
                Email.received_at >= since
            ).group_by(Email.category).all()
            
            return {result.category: result.count for result in results}
            
        except Exception as e:
            print(f"Error getting category distribution: {e}")
            return {}

    def _calculate_avg_response_time(self, db: Session, since: datetime) -> float:
        """Calculate average response time in hours"""
        try:
            results = db.query(Email).filter(
                and_(
                    Email.received_at >= since,
                    Email.responded_at.isnot(None)
                )
            ).all()
            
            if not results:
                return 0.0
            
            total_time = 0
            for email in results:
                if email.responded_at:
                    response_time = (email.responded_at - email.received_at).total_seconds() / 3600
                    total_time += response_time
            
            return round(total_time / len(results), 2)
            
        except Exception as e:
            print(f"Error calculating average response time: {e}")
            return 0.0

    def _calculate_response_rate(self, db: Session, since: datetime) -> float:
        """Calculate response rate percentage"""
        try:
            total_emails = db.query(Email).filter(
                Email.received_at >= since
            ).count()
            
            if total_emails == 0:
                return 0.0
            
            responded_emails = db.query(Email).filter(
                and_(
                    Email.received_at >= since,
                    Email.status == "responded"
                )
            ).count()
            
            return round((responded_emails / total_emails) * 100, 2)
            
        except Exception as e:
            print(f"Error calculating response rate: {e}")
            return 0.0

    def _get_hourly_distribution(self, db: Session, since: datetime) -> Dict[str, int]:
        """Get hourly email distribution for the last 24 hours"""
        try:
            results = db.query(
                func.extract('hour', Email.received_at).label('hour'),
                func.count(Email.id).label('count')
            ).filter(
                Email.received_at >= since
            ).group_by(
                func.extract('hour', Email.received_at)
            ).all()
            
            # Create hourly distribution
            hourly_dist = {}
            for hour in range(24):
                hourly_dist[f"{hour:02d}:00"] = 0
            
            for result in results:
                hour_key = f"{int(result.hour):02d}:00"
                hourly_dist[hour_key] = result.count
            
            return hourly_dist
            
        except Exception as e:
            print(f"Error getting hourly distribution: {e}")
            return {}

    def _get_top_senders(self, db: Session, since: datetime, limit: int = 5) -> list:
        """Get top senders by email count"""
        try:
            results = db.query(
                Email.sender_email,
                Email.sender_name,
                func.count(Email.id).label('count')
            ).filter(
                Email.received_at >= since
            ).group_by(
                Email.sender_email,
                Email.sender_name
            ).order_by(
                func.count(Email.id).desc()
            ).limit(limit).all()
            
            return [
                {
                    "email": result.sender_email,
                    "name": result.sender_name,
                    "count": result.count
                }
                for result in results
            ]
            
        except Exception as e:
            print(f"Error getting top senders: {e}")
            return []

    def _get_trends(self, db: Session, since: datetime) -> Dict[str, Any]:
        """Get trends over the last 7 days"""
        try:
            # Get daily counts for the last 7 days
            daily_counts = []
            for i in range(7):
                day_start = since + timedelta(days=i)
                day_end = day_start + timedelta(days=1)
                
                count = db.query(Email).filter(
                    and_(
                        Email.received_at >= day_start,
                        Email.received_at < day_end
                    )
                ).count()
                
                daily_counts.append({
                    "date": day_start.strftime("%Y-%m-%d"),
                    "count": count
                })
            
            # Calculate trend direction
            if len(daily_counts) >= 2:
                recent_avg = sum(daily_counts[-3:]) / 3 if len(daily_counts) >= 3 else daily_counts[-1]["count"]
                older_avg = sum(daily_counts[:-3]) / (len(daily_counts) - 3) if len(daily_counts) > 3 else daily_counts[0]["count"]
                
                if recent_avg > older_avg * 1.1:
                    trend_direction = "increasing"
                elif recent_avg < older_avg * 0.9:
                    trend_direction = "decreasing"
                else:
                    trend_direction = "stable"
            else:
                trend_direction = "stable"
            
            return {
                "daily_counts": daily_counts,
                "trend_direction": trend_direction
            }
            
        except Exception as e:
            print(f"Error getting trends: {e}")
            return {"daily_counts": [], "trend_direction": "stable"}

    def _get_empty_analytics(self) -> Dict[str, Any]:
        """Return empty analytics when there's an error"""
        return {
            "total_emails_24h": 0,
            "urgent_emails": 0,
            "responded_emails": 0,
            "pending_emails": 0,
            "sentiment_distribution": {"positive": 0, "negative": 0, "neutral": 0},
            "priority_distribution": {"urgent": 0, "high": 0, "normal": 0, "low": 0},
            "category_distribution": {},
            "avg_response_time": 0.0,
            "response_rate": 0.0,
            "hourly_distribution": {},
            "top_senders": [],
            "trends": {"daily_counts": [], "trend_direction": "stable"},
            "timestamp": datetime.utcnow().isoformat()
        }

    def save_analytics_snapshot(self, db: Session, analytics: Dict[str, Any]):
        """Save analytics snapshot to database"""
        try:
            snapshot = Analytics(
                total_emails=analytics.get("total_emails_24h", 0),
                urgent_emails=analytics.get("urgent_emails", 0),
                positive_sentiment=analytics.get("sentiment_distribution", {}).get("positive", 0),
                negative_sentiment=analytics.get("sentiment_distribution", {}).get("negative", 0),
                neutral_sentiment=analytics.get("sentiment_distribution", {}).get("neutral", 0),
                responded_emails=analytics.get("responded_emails", 0),
                pending_emails=analytics.get("pending_emails", 0),
                avg_response_time=analytics.get("avg_response_time", 0.0)
            )
            
            db.add(snapshot)
            db.commit()
            
        except Exception as e:
            print(f"Error saving analytics snapshot: {e}")
            db.rollback()
