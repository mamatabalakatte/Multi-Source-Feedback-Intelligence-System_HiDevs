"""CSV file import integration."""

from typing import List
from pathlib import Path
import csv
from src.models import Feedback, FeedbackSource
from src.ingestion.base import BaseIngestionSource
import logging

logger = logging.getLogger(__name__)


class CSVSource(BaseIngestionSource):
    """Imports feedback from CSV files."""
    
    def __init__(self):
        super().__init__(FeedbackSource.CSV_UPLOAD)
    
    def fetch(self, file_path: str, **kwargs) -> List[Feedback]:
        """
        Import feedback from CSV file.
        
        Expected CSV format:
        - id: Unique identifier
        - content: Feedback text
        - author: Author name
        - rating: Numerical rating (optional)
        - timestamp: Timestamp (optional)
        - metadata: JSON metadata (optional)
        
        Args:
            file_path: Path to CSV file
            **kwargs: Additional options
        
        Returns:
            List of Feedback objects
        """
        try:
            file_path = Path(file_path)
            if not file_path.exists():
                logger.error(f"File not found: {file_path}")
                return []
            
            feedback_list = []
            with open(file_path, 'r', encoding='utf-8') as f:
                reader = csv.DictReader(f)
                for idx, row in enumerate(reader):
                    try:
                        feedback = self._create_feedback(
                            content=row.get('content', ''),
                            author=row.get('author', 'unknown'),
                            source_id=row.get('id', f"csv_{idx}"),
                            rating=float(row.get('rating', 3.0)) if row.get('rating') else None,
                            metadata=self._parse_metadata(row)
                        )
                        feedback_list.append(feedback)
                    except Exception as e:
                        logger.warning(f"Error processing row {idx}: {str(e)}")
                        continue
            
            logger.info(f"Imported {len(feedback_list)} feedback items from CSV")
            return feedback_list
            
        except Exception as e:
            logger.error(f"Error reading CSV file: {str(e)}")
            return []
    
    def validate(self) -> bool:
        """Validation not needed for CSV source."""
        return True
    
    @staticmethod
    def _parse_metadata(row: dict) -> dict:
        """Parse metadata from CSV row."""
        import json
        metadata = {}
        for key, value in row.items():
            if key not in ['id', 'content', 'author', 'rating']:
                try:
                    metadata[key] = json.loads(value) if value.startswith('{') else value
                except:
                    metadata[key] = value
        return metadata
