"""Python client library for the Feedback Intelligence API."""

import requests
from typing import List, Dict, Optional
from datetime import datetime


class FeedbackAPIClient:
    """Client for interacting with the Feedback Intelligence API."""
    
    def __init__(self, base_url: str = "http://localhost:8000", api_key: Optional[str] = None):
        """
        Initialize the API client.
        
        Args:
            base_url: Base URL of the API
            api_key: Optional API key for authentication
        """
        self.base_url = base_url.rstrip('/')
        self.api_key = api_key
        self.session = requests.Session()
        
        if api_key:
            self.session.headers.update({"Authorization": f"Bearer {api_key}"})
    
    # ============= Health =============
    def health_check(self) -> Dict:
        """Check API health status."""
        response = self.session.get(f"{self.base_url}/health")
        return response.json()
    
    # ============= Feedback =============
    def get_feedback(self, source: Optional[str] = None, sentiment: Optional[str] = None,
                     limit: int = 100, offset: int = 0) -> Dict:
        """Get feedback with optional filters."""
        params = {
            "limit": limit,
            "offset": offset
        }
        if source:
            params["source"] = source
        if sentiment:
            params["sentiment"] = sentiment
        
        response = self.session.get(f"{self.base_url}/api/v1/feedback", params=params)
        return response.json()
    
    def create_feedback(self, feedback_data: Dict) -> Dict:
        """Create new feedback item."""
        response = self.session.post(f"{self.base_url}/api/v1/feedback", json=feedback_data)
        return response.json()
    
    def import_feedback(self, file_path: str) -> Dict:
        """Import feedback from CSV file."""
        with open(file_path, 'rb') as f:
            files = {'file': f}
            response = self.session.post(f"{self.base_url}/api/v1/feedback/import", files=files)
        return response.json()
    
    # ============= Analysis =============
    def analyze_feedback(self, feedback_ids: List[str]) -> Dict:
        """Analyze feedback items."""
        response = self.session.post(
            f"{self.base_url}/api/v1/analysis/analyze",
            json={"feedback_ids": feedback_ids}
        )
        return response.json()
    
    def get_analysis_results(self, feedback_id: str) -> Dict:
        """Get analysis results for a feedback item."""
        response = self.session.get(f"{self.base_url}/api/v1/analysis/results/{feedback_id}")
        return response.json()
    
    # ============= Trends =============
    def get_trends(self, period: str = "daily", days: int = 30) -> Dict:
        """Get trend data."""
        params = {"period": period, "days": days}
        response = self.session.get(f"{self.base_url}/api/v1/trends", params=params)
        return response.json()
    
    def get_sentiment_trends(self) -> Dict:
        """Get sentiment trends over time."""
        response = self.session.get(f"{self.base_url}/api/v1/trends/sentiment")
        return response.json()
    
    # ============= Reports =============
    def list_reports(self, report_type: Optional[str] = None, limit: int = 20) -> Dict:
        """List available reports."""
        params = {"limit": limit}
        if report_type:
            params["report_type"] = report_type
        
        response = self.session.get(f"{self.base_url}/api/v1/reports", params=params)
        return response.json()
    
    def generate_report(self, report_type: str = "weekly") -> Dict:
        """Generate a new report."""
        params = {"report_type": report_type}
        response = self.session.post(f"{self.base_url}/api/v1/reports/generate", params=params)
        return response.json()
    
    def get_report(self, report_id: str, format: str = "json") -> Dict:
        """Get a specific report."""
        params = {"format": format}
        response = self.session.get(f"{self.base_url}/api/v1/reports/{report_id}", params=params)
        return response.json()
    
    def export_report(self, report_id: str, format: str = "pdf") -> bytes:
        """Export report in specified format."""
        params = {"format": format}
        response = self.session.get(f"{self.base_url}/api/v1/reports/{report_id}/export", params=params)
        return response.content
    
    # ============= Alerts =============
    def get_alerts(self, severity: Optional[str] = None, resolved: bool = False) -> Dict:
        """Get active alerts."""
        params = {"resolved": resolved}
        if severity:
            params["severity"] = severity
        
        response = self.session.get(f"{self.base_url}/api/v1/alerts", params=params)
        return response.json()
    
    def acknowledge_alert(self, alert_id: str) -> Dict:
        """Acknowledge an alert."""
        response = self.session.post(f"{self.base_url}/api/v1/alerts/{alert_id}/acknowledge")
        return response.json()
    
    def resolve_alert(self, alert_id: str) -> Dict:
        """Mark alert as resolved."""
        response = self.session.post(f"{self.base_url}/api/v1/alerts/{alert_id}/resolve")
        return response.json()
    
    # ============= Insights =============
    def get_insights(self) -> Dict:
        """Get AI-generated insights."""
        response = self.session.get(f"{self.base_url}/api/v1/insights")
        return response.json()
    
    def get_recommendations(self) -> Dict:
        """Get actionable recommendations."""
        response = self.session.get(f"{self.base_url}/api/v1/insights/recommendations")
        return response.json()
    
    # ============= Admin =============
    def sync_sources(self) -> Dict:
        """Manually trigger synchronization with all sources."""
        response = self.session.post(f"{self.base_url}/api/v1/admin/sync")
        return response.json()
    
    def get_system_stats(self) -> Dict:
        """Get system statistics."""
        response = self.session.get(f"{self.base_url}/api/v1/admin/stats")
        return response.json()


# Usage example
if __name__ == "__main__":
    # Create client
    client = FeedbackAPIClient()
    
    # Check health
    print("API Health:", client.health_check())
    
    # Get feedback
    print("\nGetting feedback...")
    feedback = client.get_feedback(limit=5)
    print(feedback)
    
    # Get insights
    print("\nGetting insights...")
    insights = client.get_insights()
    print(insights)
    
    # Generate report
    print("\nGenerating report...")
    report = client.generate_report(report_type="weekly")
    print(report)
