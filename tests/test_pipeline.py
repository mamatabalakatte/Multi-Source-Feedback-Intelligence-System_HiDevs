"""Integration tests for the feedback pipeline."""

import unittest
from datetime import datetime
from src.models import Feedback, FeedbackSource, FeedbackStatus
from src.pipeline import FeedbackPipeline


class TestFeedbackPipeline(unittest.TestCase):
    """Tests for the complete feedback pipeline."""
    
    def setUp(self):
        self.pipeline = FeedbackPipeline()
        
        # Create sample feedback
        self.sample_feedback = [
            Feedback(
                id="test_1",
                source=FeedbackSource.GOOGLE_PLAY,
                content="App crashes frequently on Android",
                author="user1",
                rating=2.0
            ),
            Feedback(
                id="test_2",
                source=FeedbackSource.APP_STORE,
                content="Love this app, works great!",
                author="user2",
                rating=5.0
            ),
            Feedback(
                id="test_3",
                source=FeedbackSource.CSV_UPLOAD,
                content="Can you add dark mode feature?",
                author="user3",
                rating=3.0
            )
        ]
    
    def test_pipeline_processing(self):
        """Test complete pipeline processing."""
        processed = self.pipeline.process(self.sample_feedback)
        
        # Check all feedback was processed
        self.assertEqual(len(processed), 3)
        
        # Check status was updated
        for feedback in processed:
            self.assertEqual(feedback.status, FeedbackStatus.ANALYZED)
        
        # Check sentiment was assigned
        for feedback in processed:
            self.assertIsNotNone(feedback.sentiment)
        
        # Check category was assigned
        for feedback in processed:
            self.assertIsNotNone(feedback.category)
    
    def test_sentiment_analysis(self):
        """Test sentiment analysis in pipeline."""
        processed = self.pipeline.process(self.sample_feedback)
        
        # First item should be negative
        self.assertEqual(processed[0].sentiment.value, "negative")
        
        # Second item should be positive
        self.assertEqual(processed[1].sentiment.value, "positive")
    
    def test_categorization(self):
        """Test feedback categorization."""
        processed = self.pipeline.process(self.sample_feedback)
        
        # First should be bug report
        self.assertEqual(processed[0].category, "bug_report")
        
        # Third should be feature request
        self.assertEqual(processed[2].category, "feature_request")


if __name__ == "__main__":
    unittest.main()
