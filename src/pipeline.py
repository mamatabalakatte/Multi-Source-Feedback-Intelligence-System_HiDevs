"""Main processing pipeline orchestrator."""

from typing import List
from src.models import Feedback, FeedbackStatus
from src.processing.cleaner import TextCleaner
from src.processing.analyzer import SentimentAnalyzer
from src.processing.categorizer import FeedbackCategorizer
from src.intelligence.trend_detector import TrendDetector
from src.intelligence.insight_generator import InsightGenerator
from src.actions.alerts import AlertManager
from src.actions.reports import ReportGenerator
import logging

logger = logging.getLogger(__name__)


class FeedbackPipeline:
    """Main pipeline for processing feedback."""
    
    def __init__(self):
        self.cleaner = TextCleaner()
        self.sentiment_analyzer = SentimentAnalyzer()
        self.categorizer = FeedbackCategorizer()
        self.trend_detector = TrendDetector()
        self.insight_generator = InsightGenerator()
        self.alert_manager = AlertManager()
        self.report_generator = ReportGenerator()
        
        self.processed_feedback: List[Feedback] = []
    
    def process(self, feedback_list: List[Feedback]) -> List[Feedback]:
        """
        Process feedback through the entire pipeline.
        
        Args:
            feedback_list: Raw feedback items to process
        
        Returns:
            Processed feedback with analysis results
        """
        logger.info(f"Starting pipeline processing for {len(feedback_list)} feedback items")
        
        processed = []
        for feedback in feedback_list:
            processed_item = self._process_single(feedback)
            processed.append(processed_item)
        
        self.processed_feedback.extend(processed)
        logger.info(f"Pipeline processing complete. Processed {len(processed)} items")
        
        return processed
    
    def _process_single(self, feedback: Feedback) -> Feedback:
        """Process a single feedback item."""
        try:
            # Step 1: Clean text
            cleaned_text = self.cleaner.clean(feedback.content)
            feedback.content = cleaned_text
            
            # Step 2: Sentiment Analysis
            sentiment, score = self.sentiment_analyzer.analyze(cleaned_text)
            feedback.sentiment = sentiment
            feedback.sentiment_score = score
            
            # Step 3: Categorization
            category, confidence = self.categorizer.categorize(cleaned_text)
            feedback.category = category
            
            # Step 4: Priority Scoring
            priority = self.categorizer.get_priority(category)
            # Adjust based on sentiment
            if sentiment.value == 'negative':
                priority = min(priority + 3, 10)
            elif sentiment.value == 'positive':
                priority = max(priority - 1, 1)
            feedback.priority = priority
            
            # Step 5: Update status
            feedback.status = FeedbackStatus.ANALYZED
            
            logger.debug(f"Processed feedback {feedback.id}: sentiment={sentiment.value}, category={category}")
            
        except Exception as e:
            logger.error(f"Error processing feedback {feedback.id}: {str(e)}")
            feedback.status = FeedbackStatus.NEW
        
        return feedback
    
    def generate_trends(self) -> List:
        """Generate trend analysis."""
        logger.info("Generating trend analysis")
        return self.trend_detector.detect_trends(self.processed_feedback)
    
    def generate_insights(self):
        """Generate insights."""
        logger.info("Generating insights")
        return self.insight_generator.generate_insights(self.processed_feedback)
    
    def check_alerts(self):
        """Check for and create alerts."""
        logger.info("Checking for alerts")
        return self.alert_manager.check_and_create_alerts(self.processed_feedback)
    
    def generate_report(self, report_type: str = "weekly"):
        """Generate report."""
        logger.info(f"Generating {report_type} report")
        trends = self.generate_trends()
        return self.report_generator.generate_report(
            report_type=report_type,
            feedback_list=self.processed_feedback,
            trends=trends
        )
