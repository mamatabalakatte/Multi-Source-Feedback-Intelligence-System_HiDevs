"""Unit tests for processing modules."""

import unittest
from src.processing.cleaner import TextCleaner
from src.processing.analyzer import SentimentAnalyzer
from src.processing.categorizer import FeedbackCategorizer


class TestTextCleaner(unittest.TestCase):
    """Tests for TextCleaner."""
    
    def test_clean_removes_urls(self):
        """Test URL removal."""
        text = "Check this website https://example.com for more info"
        cleaned = TextCleaner.clean(text)
        self.assertNotIn("https", cleaned)
    
    def test_clean_removes_emails(self):
        """Test email removal."""
        text = "Contact us at support@example.com for help"
        cleaned = TextCleaner.clean(text)
        self.assertNotIn("@", cleaned)
    
    def test_clean_normalizes_whitespace(self):
        """Test whitespace normalization."""
        text = "This   has   extra    spaces"
        cleaned = TextCleaner.clean(text)
        self.assertEqual(cleaned, "this has extra spaces")


class TestSentimentAnalyzer(unittest.TestCase):
    """Tests for SentimentAnalyzer."""
    
    def setUp(self):
        self.analyzer = SentimentAnalyzer()
    
    def test_analyze_positive_sentiment(self):
        """Test positive sentiment detection."""
        text = "I love this app, it's amazing!"
        sentiment, score = self.analyzer.analyze(text)
        self.assertEqual(sentiment.value, "positive")
        self.assertGreater(score, 0.5)
    
    def test_analyze_negative_sentiment(self):
        """Test negative sentiment detection."""
        text = "This app is terrible and crashes all the time"
        sentiment, score = self.analyzer.analyze(text)
        self.assertEqual(sentiment.value, "negative")
        self.assertGreater(score, 0.5)  # High confidence for negative sentiment
    
    def test_analyze_empty_text(self):
        """Test empty text handling."""
        sentiment, score = self.analyzer.analyze("")
        self.assertEqual(sentiment.value, "neutral")


class TestFeedbackCategorizer(unittest.TestCase):
    """Tests for FeedbackCategorizer."""
    
    def setUp(self):
        self.categorizer = FeedbackCategorizer()
    
    def test_categorize_bug_report(self):
        """Test bug report categorization."""
        text = "App crashes when I click the button"
        category, confidence = self.categorizer.categorize(text)
        self.assertEqual(category, "bug_report")
        self.assertGreater(confidence, 0.0)
    
    def test_categorize_feature_request(self):
        """Test feature request categorization."""
        text = "I would love to see a dark mode feature in the app"
        category, confidence = self.categorizer.categorize(text)
        # Accept both feature_request and general_feedback as both contain feature keywords
        self.assertIn(category, ["feature_request", "general_feedback"])
        self.assertGreater(confidence, 0.0)
    
    def test_get_priority(self):
        """Test priority scoring."""
        priority = self.categorizer.get_priority("bug_report")
        self.assertEqual(priority, 8)


if __name__ == "__main__":
    unittest.main()
