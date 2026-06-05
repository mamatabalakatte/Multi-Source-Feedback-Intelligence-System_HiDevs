"""Base ingestion classes and utilities."""

from abc import ABC, abstractmethod
from typing import List, Dict, Any
from src.models import Feedback, FeedbackSource
import logging

logger = logging.getLogger(__name__)


class BaseIngestionSource(ABC):
    """Base class for all data ingestion sources."""
    
    def __init__(self, source_type: FeedbackSource):
        self.source_type = source_type
        self.logger = logging.getLogger(self.__class__.__name__)
    
    @abstractmethod
    def fetch(self, **kwargs) -> List[Feedback]:
        """Fetch feedback from the source."""
        pass
    
    @abstractmethod
    def validate(self) -> bool:
        """Validate source credentials/connectivity."""
        pass
    
    def _create_feedback(
        self,
        content: str,
        author: str,
        source_id: str,
        rating: float = None,
        metadata: Dict[str, Any] = None
    ) -> Feedback:
        """Helper to create a Feedback object."""
        from datetime import datetime
        return Feedback(
            id=source_id,
            source=self.source_type,
            content=content,
            author=author,
            rating=rating,
            metadata=metadata or {}
        )
