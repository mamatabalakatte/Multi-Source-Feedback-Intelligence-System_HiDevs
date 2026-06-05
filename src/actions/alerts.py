"""Alert management system."""

from typing import List, Dict, Any
from datetime import datetime
from src.models import Feedback, Alert
import logging

logger = logging.getLogger(__name__)


class AlertManager:
    """Manages alerts for critical feedback."""
    
    def __init__(self):
        self.alerts: List[Alert] = []
    
    def check_and_create_alerts(self, feedback_list: List[Feedback]) -> List[Alert]:
        """
        Check feedback and create alerts if needed.
        
        Args:
            feedback_list: List of analyzed feedback
        
        Returns:
            List of created alerts
        """
        alerts_to_create = []
        
        # Check for critical issues
        critical_feedback = self._find_critical_feedback(feedback_list)
        if critical_feedback:
            alert = self._create_alert('critical', critical_feedback)
            alerts_to_create.append(alert)
        
        # Check for high-priority issues
        high_priority_feedback = self._find_high_priority_feedback(feedback_list)
        if high_priority_feedback:
            alert = self._create_alert('high', high_priority_feedback)
            alerts_to_create.append(alert)
        
        # Check for sentiment spikes
        sentiment_spike_feedback = self._find_sentiment_spikes(feedback_list)
        if sentiment_spike_feedback:
            alert = self._create_alert('medium', sentiment_spike_feedback)
            alerts_to_create.append(alert)
        
        self.alerts.extend(alerts_to_create)
        logger.info(f"Created {len(alerts_to_create)} alerts")
        
        return alerts_to_create
    
    def _find_critical_feedback(self, feedback_list: List[Feedback]) -> List[str]:
        """Find critical feedback items."""
        critical_ids = []
        for feedback in feedback_list:
            # Security and crashes are critical
            if feedback.category in ['security', 'bug_report'] and \
               feedback.sentiment and feedback.sentiment.value == 'negative' and \
               feedback.sentiment_score and feedback.sentiment_score < 0.3:
                critical_ids.append(feedback.id)
        return critical_ids
    
    def _find_high_priority_feedback(self, feedback_list: List[Feedback]) -> List[str]:
        """Find high-priority feedback items."""
        high_priority_ids = []
        for feedback in feedback_list:
            if feedback.priority and feedback.priority >= 7 and \
               feedback.sentiment and feedback.sentiment.value == 'negative':
                high_priority_ids.append(feedback.id)
        return high_priority_ids
    
    def _find_sentiment_spikes(self, feedback_list: List[Feedback]) -> List[str]:
        """Find sudden negative sentiment spikes."""
        negative_feedback = [f for f in feedback_list 
                            if f.sentiment and f.sentiment.value == 'negative']
        
        # If >50% of recent feedback is negative, flag as spike
        if len(negative_feedback) > len(feedback_list) * 0.5:
            return [f.id for f in negative_feedback]
        
        return []
    
    def _create_alert(self, severity: str, feedback_ids: List[str]) -> Alert:
        """Create an alert."""
        alert_id = f"alert_{datetime.utcnow().timestamp()}"
        
        severity_messages = {
            'critical': f"CRITICAL: {len(feedback_ids)} critical issues detected",
            'high': f"HIGH PRIORITY: {len(feedback_ids)} high-priority issues",
            'medium': f"Negative sentiment spike detected in {len(feedback_ids)} feedback items"
        }
        
        return Alert(
            id=alert_id,
            severity=severity,
            message=severity_messages.get(severity, "Alert"),
            feedback_ids=feedback_ids
        )
    
    def acknowledge_alert(self, alert_id: str) -> bool:
        """Acknowledge an alert."""
        for alert in self.alerts:
            if alert.id == alert_id:
                alert.acknowledged = True
                logger.info(f"Alert {alert_id} acknowledged")
                return True
        return False
    
    def resolve_alert(self, alert_id: str) -> bool:
        """Mark alert as resolved."""
        for alert in self.alerts:
            if alert.id == alert_id:
                alert.resolved = True
                logger.info(f"Alert {alert_id} resolved")
                return True
        return False
    
    def get_active_alerts(self) -> List[Alert]:
        """Get all unresolved alerts."""
        return [a for a in self.alerts if not a.resolved]
