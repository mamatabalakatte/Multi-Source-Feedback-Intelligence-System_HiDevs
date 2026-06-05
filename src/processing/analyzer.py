"""Sentiment analysis engine."""

from typing import Tuple, Optional
from src.models import Feedback, SentimentType, AnalysisResult
import logging

logger = logging.getLogger(__name__)


class SentimentAnalyzer:
    """Analyzes sentiment of feedback text."""
    
    def __init__(self, model_name: str = "distilbert-base-uncased-finetuned-sst-2-english"):
        """
        Initialize sentiment analyzer.
        
        Args:
            model_name: HuggingFace model to use
        """
        self.model_name = model_name
        self.analyzer = None
        self._initialize_model()
    
    def _initialize_model(self):
        """Initialize the sentiment analysis model."""
        try:
            from transformers import pipeline
            self.analyzer = pipeline("sentiment-analysis", model=self.model_name)
            logger.info(f"Sentiment analyzer initialized with model: {self.model_name}")
        except ImportError:
            logger.warning("transformers library not installed. Using fallback sentiment analysis.")
            self.analyzer = None
    
    def analyze(self, text: str) -> Tuple[SentimentType, float]:
        """
        Analyze sentiment of text.
        
        Args:
            text: Text to analyze
        
        Returns:
            Tuple of (SentimentType, confidence_score)
        """
        if not text:
            return SentimentType.NEUTRAL, 0.5
        
        try:
            if self.analyzer:
                # Use transformer model
                result = self.analyzer(text[:512])[0]  # Limit to 512 tokens
                label = result['label'].lower()
                score = result['score']
                
                if label == 'positive':
                    return SentimentType.POSITIVE, score
                elif label == 'negative':
                    return SentimentType.NEGATIVE, score
                else:
                    return SentimentType.NEUTRAL, score
            else:
                # Fallback: simple keyword-based analysis
                return self._fallback_sentiment(text)
        
        except Exception as e:
            logger.error(f"Error in sentiment analysis: {str(e)}")
            return SentimentType.NEUTRAL, 0.5
    
    def _fallback_sentiment(self, text: str) -> Tuple[SentimentType, float]:
        """Fallback sentiment analysis using keywords."""
        text_lower = text.lower()
        
        positive_words = ['good', 'great', 'excellent', 'love', 'awesome', 'perfect', 'amazing']
        negative_words = ['bad', 'terrible', 'hate', 'awful', 'poor', 'worst', 'horrible']
        
        positive_count = sum(1 for word in positive_words if word in text_lower)
        negative_count = sum(1 for word in negative_words if word in text_lower)
        
        if positive_count > negative_count:
            return SentimentType.POSITIVE, min(0.5 + (positive_count * 0.1), 1.0)
        elif negative_count > positive_count:
            return SentimentType.NEGATIVE, min(0.5 + (negative_count * 0.1), 1.0)
        else:
            return SentimentType.NEUTRAL, 0.5
    
    def analyze_batch(self, texts: list) -> list:
        """
        Analyze sentiment for multiple texts.
        
        Args:
            texts: List of texts to analyze
        
        Returns:
            List of (SentimentType, score) tuples
        """
        results = []
        for text in texts:
            sentiment, score = self.analyze(text)
            results.append((sentiment, score))
        return results
