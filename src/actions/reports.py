"""Report generation engine."""

from typing import List, Dict, Any
from datetime import datetime, timedelta
from src.models import Feedback, Report, TrendData
import logging
import json

logger = logging.getLogger(__name__)


class ReportGenerator:
    """Generates reports from feedback data."""
    
    def __init__(self):
        self.reports: List[Report] = []
    
    def generate_report(
        self,
        report_type: str = "weekly",
        feedback_list: List[Feedback] = None,
        trends: List[TrendData] = None
    ) -> Report:
        """
        Generate a report.
        
        Args:
            report_type: Type of report (weekly, monthly, custom)
            feedback_list: List of feedback items to include
            trends: Trend data to include
        
        Returns:
            Generated Report object
        """
        if feedback_list is None:
            feedback_list = []
        if trends is None:
            trends = []
        
        now = datetime.utcnow()
        
        # Calculate date ranges
        if report_type == "weekly":
            start_date = now - timedelta(days=7)
        elif report_type == "monthly":
            start_date = now - timedelta(days=30)
        else:
            start_date = now - timedelta(days=7)
        
        end_date = now
        
        # Filter feedback for the period
        period_feedback = [
            f for f in feedback_list
            if f.timestamp >= start_date and f.timestamp <= end_date
        ]
        
        # Calculate sentiment distribution
        sentiment_dist = {
            'positive': sum(1 for f in period_feedback if f.sentiment and f.sentiment.value == 'positive'),
            'neutral': sum(1 for f in period_feedback if f.sentiment and f.sentiment.value == 'neutral'),
            'negative': sum(1 for f in period_feedback if f.sentiment and f.sentiment.value == 'negative'),
        }
        
        # Extract top issues
        top_issues = self._extract_top_issues(period_feedback)
        
        # Generate recommendations
        recommendations = self._generate_recommendations(period_feedback, sentiment_dist)
        
        report = Report(
            id=f"report_{now.timestamp()}",
            title=f"{report_type.capitalize()} Feedback Report",
            report_type=report_type,
            start_date=start_date,
            end_date=end_date,
            total_feedback=len(period_feedback),
            sentiment_distribution=sentiment_dist,
            top_issues=top_issues,
            trends=trends,
            recommendations=recommendations
        )
        
        self.reports.append(report)
        logger.info(f"Generated {report_type} report: {report.id}")
        
        return report
    
    def _extract_top_issues(self, feedback_list: List[Feedback]) -> List[Dict[str, Any]]:
        """Extract top issues from feedback."""
        issues = {}
        
        for feedback in feedback_list:
            if feedback.category and feedback.sentiment and feedback.sentiment.value == 'negative':
                key = feedback.category
                if key not in issues:
                    issues[key] = {'count': 0, 'severity': 0, 'examples': []}
                
                issues[key]['count'] += 1
                issues[key]['severity'] += (feedback.sentiment_score or 0.5)
                
                if len(issues[key]['examples']) < 2:
                    issues[key]['examples'].append({
                        'content': feedback.content[:150],
                        'rating': feedback.rating,
                        'source': feedback.source.value
                    })
        
        # Sort by count and severity
        sorted_issues = sorted(
            issues.items(),
            key=lambda x: (x[1]['count'], x[1]['severity']),
            reverse=True
        )
        
        result = []
        for issue_type, data in sorted_issues[:10]:
            result.append({
                'type': issue_type,
                'count': data['count'],
                'average_severity': data['severity'] / data['count'] if data['count'] > 0 else 0,
                'examples': data['examples']
            })
        
        return result
    
    def _generate_recommendations(
        self,
        feedback_list: List[Feedback],
        sentiment_dist: Dict[str, int]
    ) -> List[str]:
        """Generate recommendations based on feedback."""
        recommendations = []
        
        total = len(feedback_list)
        if total == 0:
            return recommendations
        
        negative_pct = sentiment_dist['negative'] / total
        
        # Recommendation 1: High negative sentiment
        if negative_pct > 0.4:
            recommendations.append(
                "⚠️ High negative sentiment detected. Consider prioritizing customer support and issue resolution."
            )
        
        # Recommendation 2: Bug reports
        bug_count = sum(1 for f in feedback_list if f.category == 'bug_report')
        if bug_count > total * 0.2:
            recommendations.append(
                f"🐛 {bug_count} bug reports detected. Recommend QA review and prioritized fixes."
            )
        
        # Recommendation 3: Feature requests
        feature_count = sum(1 for f in feedback_list if f.category == 'feature_request')
        if feature_count > total * 0.3:
            recommendations.append(
                f"💡 {feature_count} feature requests received. Consider for product roadmap planning."
            )
        
        # Recommendation 4: Performance issues
        perf_count = sum(1 for f in feedback_list if f.category == 'performance')
        if perf_count > total * 0.15:
            recommendations.append(
                "⚡ Performance issues reported. Schedule performance optimization sprint."
            )
        
        # Recommendation 5: Positive sentiment
        positive_pct = sentiment_dist['positive'] / total
        if positive_pct > 0.7:
            recommendations.append(
                "✨ Excellent customer sentiment! Continue current strategies and gather testimonials."
            )
        
        return recommendations
    
    def export_json(self, report: Report) -> str:
        """Export report as JSON."""
        return json.dumps(report.to_dict(), indent=2, default=str)
    
    def get_report_by_id(self, report_id: str) -> Report:
        """Get report by ID."""
        for report in self.reports:
            if report.id == report_id:
                return report
        return None
