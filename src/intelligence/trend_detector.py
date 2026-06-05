"""Trend detection and analysis engine."""

from typing import List, Dict, Tuple
from datetime import datetime, timedelta
from src.models import Feedback, TrendData
import logging

logger = logging.getLogger(__name__)


class TrendDetector:
    """Detects trends and patterns in feedback."""
    
    def __init__(self, lookback_days: int = 30):
        """
        Initialize trend detector.
        
        Args:
            lookback_days: Number of days to analyze for trends
        """
        self.lookback_days = lookback_days
    
    def detect_trends(self, feedback_list: List[Feedback]) -> List[TrendData]:
        """
        Detect trends in feedback data.
        
        Args:
            feedback_list: List of feedback items
        
        Returns:
            List of TrendData objects
        """
        if not feedback_list:
            return []
        
        # Group feedback by date
        feedback_by_date = self._group_by_date(feedback_list)
        
        trends = []
        for date, daily_feedback in sorted(feedback_by_date.items()):
            trend = self._analyze_daily_trend(date, daily_feedback)
            trends.append(trend)
        
        return trends
    
    def _group_by_date(self, feedback_list: List[Feedback]) -> Dict[str, List[Feedback]]:
        """Group feedback by date."""
        grouped = {}
        for feedback in feedback_list:
            date = feedback.timestamp.date().isoformat()
            if date not in grouped:
                grouped[date] = []
            grouped[date].append(feedback)
        return grouped
    
    def _analyze_daily_trend(self, date: str, feedback_list: List[Feedback]) -> TrendData:
        """Analyze trend for a specific day."""
        total = len(feedback_list)
        positive = sum(1 for f in feedback_list if f.sentiment and f.sentiment.value == 'positive')
        neutral = sum(1 for f in feedback_list if f.sentiment and f.sentiment.value == 'neutral')
        negative = sum(1 for f in feedback_list if f.sentiment and f.sentiment.value == 'negative')
        
        ratings = [f.rating for f in feedback_list if f.rating]
        avg_rating = sum(ratings) / len(ratings) if ratings else 3.0
        
        # Extract trending topics
        topics = self._extract_topics(feedback_list)
        
        # Identify top issues
        issues = self._identify_issues(feedback_list)
        
        return TrendData(
            period='daily',
            date=date,
            total_feedback=total,
            positive_count=positive,
            neutral_count=neutral,
            negative_count=negative,
            average_rating=avg_rating,
            trending_topics=topics[:5],
            top_issues=issues[:5]
        )
    
    def _extract_topics(self, feedback_list: List[Feedback]) -> List[str]:
        """Extract trending topics from feedback."""
        topics = {}
        for feedback in feedback_list:
            if feedback.category:
                topics[feedback.category] = topics.get(feedback.category, 0) + 1
        
        # Sort by frequency
        sorted_topics = sorted(topics.items(), key=lambda x: x[1], reverse=True)
        return [topic for topic, count in sorted_topics]
    
    def _identify_issues(self, feedback_list: List[Feedback]) -> List[Dict]:
        """Identify critical issues from feedback."""
        issues = {}
        for feedback in feedback_list:
            if feedback.category and feedback.sentiment and feedback.sentiment.value == 'negative':
                key = feedback.category
                if key not in issues:
                    issues[key] = {'count': 0, 'examples': []}
                issues[key]['count'] += 1
                if len(issues[key]['examples']) < 3:
                    issues[key]['examples'].append(feedback.content[:100])
        
        # Convert to list and sort by count
        issue_list = [
            {
                'type': k,
                'count': v['count'],
                'examples': v['examples']
            }
            for k, v in issues.items()
        ]
        return sorted(issue_list, key=lambda x: x['count'], reverse=True)
    
    def calculate_sentiment_change(
        self,
        current_period: List[Feedback],
        previous_period: List[Feedback]
    ) -> float:
        """
        Calculate sentiment change between two periods.
        
        Args:
            current_period: Current period feedback
            previous_period: Previous period feedback
        
        Returns:
            Percentage change (positive = improvement, negative = decline)
        """
        def calc_avg_sentiment(feedback_list):
            sentiments = [f.sentiment_score or 0.5 for f in feedback_list if f.sentiment_score]
            return sum(sentiments) / len(sentiments) if sentiments else 0.5
        
        current_avg = calc_avg_sentiment(current_period)
        previous_avg = calc_avg_sentiment(previous_period)
        
        if previous_avg == 0:
            return 0.0
        
        change = ((current_avg - previous_avg) / previous_avg) * 100
        return round(change, 2)
