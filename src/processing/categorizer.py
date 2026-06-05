"""Feedback categorization engine."""

from typing import List, Tuple
import logging

logger = logging.getLogger(__name__)


class FeedbackCategorizer:
    """Categorizes feedback by type and topic."""
    
    # Category definitions
    CATEGORIES = {
        'bug_report': {
            'keywords': ['bug', 'crash', 'error', 'broken', 'not working', 'fails', 'issue'],
            'priority': 8
        },
        'feature_request': {
            'keywords': ['feature', 'add', 'want', 'need', 'request', 'suggest', 'idea'],
            'priority': 5
        },
        'ui_ux': {
            'keywords': ['ui', 'design', 'interface', 'button', 'menu', 'layout', 'confusing'],
            'priority': 4
        },
        'performance': {
            'keywords': ['slow', 'lag', 'fast', 'speed', 'battery', 'memory', 'hang'],
            'priority': 7
        },
        'security': {
            'keywords': ['secure', 'security', 'password', 'hack', 'privacy', 'data'],
            'priority': 9
        },
        'documentation': {
            'keywords': ['help', 'tutorial', 'guide', 'manual', 'docs', 'instructions'],
            'priority': 3
        },
        'pricing': {
            'keywords': ['price', 'cost', 'expensive', 'cheap', 'subscription', 'free'],
            'priority': 4
        },
        'general_feedback': {
            'keywords': ['good', 'like', 'love', 'great', 'thank', 'appreciate'],
            'priority': 2
        }
    }
    
    def categorize(self, text: str) -> Tuple[str, float]:
        """
        Categorize feedback text.
        
        Args:
            text: Feedback text to categorize
        
        Returns:
            Tuple of (category, confidence_score)
        """
        if not text:
            return 'general_feedback', 0.5
        
        text_lower = text.lower()
        scores = {}
        
        for category, config in self.CATEGORIES.items():
            keyword_count = 0
            for keyword in config['keywords']:
                if keyword in text_lower:
                    keyword_count += 1
            
            # Calculate confidence based on keyword matches
            if keyword_count > 0:
                confidence = min(keyword_count / len(config['keywords']), 1.0)
                scores[category] = confidence
        
        if scores:
            best_category = max(scores, key=scores.get)
            return best_category, scores[best_category]
        else:
            return 'general_feedback', 0.5
    
    def categorize_batch(self, texts: List[str]) -> List[Tuple[str, float]]:
        """
        Categorize multiple feedback items.
        
        Args:
            texts: List of feedback texts
        
        Returns:
            List of (category, confidence) tuples
        """
        results = []
        for text in texts:
            category, confidence = self.categorize(text)
            results.append((category, confidence))
        return results
    
    def get_priority(self, category: str) -> int:
        """Get priority score for a category."""
        return self.CATEGORIES.get(category, {}).get('priority', 5)
