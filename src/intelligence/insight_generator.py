"""Insight generation engine."""

from typing import List, Dict, Any
from src.models import Feedback, AnalysisResult
import logging

logger = logging.getLogger(__name__)


class InsightGenerator:
    """Generates actionable insights from feedback data."""
    
    def __init__(self):
        pass
    
    def generate_insights(self, feedback_list: List[Feedback]) -> Dict[str, Any]:
        """
        Generate comprehensive insights from feedback.
        
        Args:
            feedback_list: List of analyzed feedback items
        
        Returns:
            Dictionary containing insights
        """
        if not feedback_list:
            return {}
        
        insights = {
            'summary': self._generate_summary(feedback_list),
            'key_findings': self._extract_key_findings(feedback_list),
            'recommendations': self._generate_recommendations(feedback_list),
            'urgent_issues': self._identify_urgent_issues(feedback_list),
            'sentiment_distribution': self._calculate_sentiment_distribution(feedback_list),
            'top_categories': self._get_top_categories(feedback_list),
            'satisfaction_score': self._calculate_satisfaction_score(feedback_list)
        }
        
        return insights
    
    def _generate_summary(self, feedback_list: List[Feedback]) -> str:
        """Generate a text summary of the feedback."""
        total = len(feedback_list)
        positive = sum(1 for f in feedback_list if f.sentiment and f.sentiment.value == 'positive')
        negative = sum(1 for f in feedback_list if f.sentiment and f.sentiment.value == 'negative')
        
        positive_pct = (positive / total * 100) if total > 0 else 0
        negative_pct = (negative / total * 100) if total > 0 else 0
        
        return f"Analyzed {total} feedback items. {positive_pct:.1f}% positive, {negative_pct:.1f}% negative."
    
    def _extract_key_findings(self, feedback_list: List[Feedback]) -> List[str]:
        """Extract key findings from feedback."""
        findings = []
        
        # Categorize feedback
        categories = {}
        for feedback in feedback_list:
            if feedback.category:
                if feedback.category not in categories:
                    categories[feedback.category] = []
                categories[feedback.category].append(feedback)
        
        # Find most common issues
        for category, items in sorted(categories.items(), key=lambda x: len(x[1]), reverse=True)[:3]:
            count = len(items)
            negative_count = sum(1 for f in items if f.sentiment and f.sentiment.value == 'negative')
            
            if count > 0:
                finding = f"{category.replace('_', ' ').title()}: {count} mentions ({negative_count} negative)"
                findings.append(finding)
        
        return findings
    
    def _generate_recommendations(self, feedback_list: List[Feedback]) -> List[str]:
        """Generate actionable recommendations."""
        recommendations = []
        
        # Check for high negative sentiment
        negative_count = sum(1 for f in feedback_list if f.sentiment and f.sentiment.value == 'negative')
        total = len(feedback_list)
        if negative_count > total * 0.3:
            recommendations.append("Consider conducting user research to understand negative sentiment drivers")
        
        # Check for bugs
        bug_feedback = [f for f in feedback_list if f.category == 'bug_report']
        if len(bug_feedback) > total * 0.1:
            recommendations.append(f"Priority: Address {len(bug_feedback)} reported bugs immediately")
        
        # Check for feature requests
        feature_feedback = [f for f in feedback_list if f.category == 'feature_request']
        if len(feature_feedback) > total * 0.2:
            recommendations.append(f"Analyze top {len(feature_feedback)} feature requests for product roadmap")
        
        return recommendations
    
    def _identify_urgent_issues(self, feedback_list: List[Feedback]) -> List[Dict[str, Any]]:
        """Identify urgent issues that need immediate attention."""
        urgent = []
        
        # High priority + negative sentiment
        for feedback in feedback_list:
            if (feedback.category == 'bug_report' or feedback.category == 'security') and \
               feedback.sentiment and feedback.sentiment.value == 'negative':
                urgent.append({
                    'issue': feedback.category,
                    'content': feedback.content[:100],
                    'rating': feedback.rating or 'N/A'
                })
        
        return urgent[:10]  # Top 10 urgent issues
    
    def _calculate_sentiment_distribution(self, feedback_list: List[Feedback]) -> Dict[str, int]:
        """Calculate sentiment distribution."""
        distribution = {
            'positive': 0,
            'neutral': 0,
            'negative': 0
        }
        
        for feedback in feedback_list:
            if feedback.sentiment:
                distribution[feedback.sentiment.value] += 1
        
        return distribution
    
    def _get_top_categories(self, feedback_list: List[Feedback]) -> List[Dict[str, Any]]:
        """Get top feedback categories."""
        categories = {}
        for feedback in feedback_list:
            if feedback.category:
                if feedback.category not in categories:
                    categories[feedback.category] = 0
                categories[feedback.category] += 1
        
        sorted_categories = sorted(categories.items(), key=lambda x: x[1], reverse=True)
        return [
            {'name': cat, 'count': count}
            for cat, count in sorted_categories[:5]
        ]
    
    def _calculate_satisfaction_score(self, feedback_list: List[Feedback]) -> float:
        """Calculate overall satisfaction score (0-100)."""
        if not feedback_list:
            return 0.0
        
        # Use ratings if available, otherwise use sentiment
        ratings = [f.rating for f in feedback_list if f.rating]
        if ratings:
            avg_rating = sum(ratings) / len(ratings)
            return min(100, (avg_rating / 5) * 100)
        
        # Fallback to sentiment scores
        sentiment_scores = [f.sentiment_score or 0.5 for f in feedback_list if f.sentiment_score]
        if sentiment_scores:
            avg_score = sum(sentiment_scores) / len(sentiment_scores)
            return avg_score * 100
        
        return 50.0  # Default
