"""Data models for the Feedback Intelligence System."""

from datetime import datetime
from typing import Optional, List, Dict, Any
from dataclasses import dataclass, asdict, field
from enum import Enum
import json


class SentimentType(str, Enum):
    """Sentiment classification types."""
    POSITIVE = "positive"
    NEUTRAL = "neutral"
    NEGATIVE = "negative"


class FeedbackSource(str, Enum):
    """Data source types."""
    GOOGLE_PLAY = "google_play"
    APP_STORE = "app_store"
    CSV_UPLOAD = "csv_upload"
    WEB_FORM = "web_form"
    EMAIL = "email"
    API_FEED = "api_feed"


class FeedbackStatus(str, Enum):
    """Feedback processing status."""
    NEW = "new"
    PROCESSING = "processing"
    ANALYZED = "analyzed"
    RESOLVED = "resolved"
    ARCHIVED = "archived"


@dataclass
class Feedback:
    """Core feedback data model."""
    id: str
    source: FeedbackSource
    content: str
    author: str
    rating: Optional[float] = None
    timestamp: datetime = field(default_factory=datetime.utcnow)
    
    # Analysis results
    sentiment: Optional[SentimentType] = None
    sentiment_score: Optional[float] = None
    category: Optional[str] = None
    priority: Optional[int] = None
    status: FeedbackStatus = FeedbackStatus.NEW
    
    # Metadata
    metadata: Dict[str, Any] = field(default_factory=dict)
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        data = asdict(self)
        data['source'] = self.source.value
        data['sentiment'] = self.sentiment.value if self.sentiment else None
        data['status'] = self.status.value
        data['timestamp'] = self.timestamp.isoformat()
        return data
    
    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'Feedback':
        """Create from dictionary."""
        data = data.copy()
        data['source'] = FeedbackSource(data['source'])
        if data.get('sentiment'):
            data['sentiment'] = SentimentType(data['sentiment'])
        data['status'] = FeedbackStatus(data.get('status', 'new'))
        if isinstance(data['timestamp'], str):
            data['timestamp'] = datetime.fromisoformat(data['timestamp'])
        return cls(**data)


@dataclass
class AnalysisResult:
    """Analysis result for feedback."""
    feedback_id: str
    sentiment: SentimentType
    sentiment_score: float
    category: str
    subcategory: Optional[str] = None
    keywords: List[str] = field(default_factory=list)
    priority_score: float = 0.0
    issues_found: List[str] = field(default_factory=list)
    recommendations: List[str] = field(default_factory=list)
    timestamp: datetime = field(default_factory=datetime.utcnow)
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        data = asdict(self)
        data['sentiment'] = self.sentiment.value
        data['timestamp'] = self.timestamp.isoformat()
        return data


@dataclass
class TrendData:
    """Trend analysis data."""
    period: str  # daily, weekly, monthly
    date: str
    total_feedback: int
    positive_count: int
    neutral_count: int
    negative_count: int
    average_rating: float
    trending_topics: List[str] = field(default_factory=list)
    top_issues: List[Dict[str, Any]] = field(default_factory=list)
    sentiment_change: Optional[float] = None  # Percentage change from previous period
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return asdict(self)


@dataclass
class Report:
    """Report generation model."""
    id: str
    title: str
    report_type: str  # weekly, monthly, custom
    start_date: datetime
    end_date: datetime
    total_feedback: int
    sentiment_distribution: Dict[str, int]
    top_issues: List[Dict[str, Any]]
    trends: List[TrendData]
    recommendations: List[str]
    generated_at: datetime = field(default_factory=datetime.utcnow)
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        data = asdict(self)
        data['start_date'] = self.start_date.isoformat()
        data['end_date'] = self.end_date.isoformat()
        data['generated_at'] = self.generated_at.isoformat()
        data['trends'] = [t.to_dict() for t in self.trends]
        return data


@dataclass
class Alert:
    """Alert model for critical feedback."""
    id: str
    severity: str  # critical, high, medium, low
    message: str
    feedback_ids: List[str]
    created_at: datetime = field(default_factory=datetime.utcnow)
    acknowledged: bool = False
    resolved: bool = False
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return asdict(self)
