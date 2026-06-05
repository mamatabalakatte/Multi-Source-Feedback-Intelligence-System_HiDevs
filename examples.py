"""Example usage of the Feedback Intelligence System."""

from src.models import Feedback, FeedbackSource
from src.pipeline import FeedbackPipeline
from src.ingestion.csv_import import CSVSource
import json


def example_1_basic_processing():
    """Example 1: Basic feedback processing."""
    print("=" * 60)
    print("Example 1: Basic Feedback Processing")
    print("=" * 60)
    
    # Create sample feedback
    sample_feedback = [
        Feedback(
            id="fb_001",
            source=FeedbackSource.GOOGLE_PLAY,
            content="This app crashes frequently on Android. Very frustrating!",
            author="user1",
            rating=2.0
        ),
        Feedback(
            id="fb_002",
            source=FeedbackSource.APP_STORE,
            content="Love this app! Amazing features and smooth performance!",
            author="user2",
            rating=5.0
        ),
        Feedback(
            id="fb_003",
            source=FeedbackSource.CSV_UPLOAD,
            content="It would be nice to have a dark mode option",
            author="user3",
            rating=3.5
        ),
    ]
    
    # Process feedback
    pipeline = FeedbackPipeline()
    processed = pipeline.process(sample_feedback)
    
    # Print results
    for feedback in processed:
        print(f"\nID: {feedback.id}")
        print(f"Content: {feedback.content}")
        print(f"Sentiment: {feedback.sentiment.value} ({feedback.sentiment_score:.2f})")
        print(f"Category: {feedback.category}")
        print(f"Priority: {feedback.priority}/10")


def example_2_trends_and_insights():
    """Example 2: Generate trends and insights."""
    print("\n" + "=" * 60)
    print("Example 2: Trends and Insights")
    print("=" * 60)
    
    # Create sample feedback
    sample_feedback = [
        Feedback(
            id=f"fb_{i:03d}",
            source=FeedbackSource.GOOGLE_PLAY,
            content=content,
            author=f"user{i}",
            rating=rating
        )
        for i, (content, rating) in enumerate([
            ("Great app!", 5.0),
            ("App crashes", 2.0),
            ("I want dark mode", 3.0),
            ("Amazing!", 5.0),
            ("Bugs everywhere", 1.0),
        ])
    ]
    
    # Process and generate insights
    pipeline = FeedbackPipeline()
    processed = pipeline.process(sample_feedback)
    
    # Generate trends
    trends = pipeline.generate_trends()
    print("\nTrend Analysis:")
    for trend in trends:
        print(f"Date: {trend.date}")
        print(f"Total: {trend.total_feedback}")
        print(f"Positive: {trend.positive_count}, Neutral: {trend.neutral_count}, Negative: {trend.negative_count}")
        print(f"Avg Rating: {trend.average_rating:.2f}")
    
    # Generate insights
    insights = pipeline.generate_insights()
    print("\nInsights:")
    print(f"Summary: {insights['summary']}")
    print(f"Satisfaction Score: {insights['satisfaction_score']:.1f}/100")
    print(f"Key Findings: {insights['key_findings']}")


def example_3_alerts():
    """Example 3: Generate alerts."""
    print("\n" + "=" * 60)
    print("Example 3: Alert Generation")
    print("=" * 60)
    
    sample_feedback = [
        Feedback(
            id="fb_sec_001",
            source=FeedbackSource.GOOGLE_PLAY,
            content="Security vulnerability: Password exposed in logs!",
            author="security_researcher",
            rating=1.0,
            category="security"
        ),
        Feedback(
            id="fb_bug_001",
            source=FeedbackSource.APP_STORE,
            content="App crashes on startup",
            author="user1",
            rating=1.0,
            category="bug_report"
        ),
    ]
    
    # Process feedback
    pipeline = FeedbackPipeline()
    processed = pipeline.process(sample_feedback)
    
    # Check alerts
    alerts = pipeline.check_alerts()
    print("\nGenerated Alerts:")
    for alert in alerts:
        print(f"Alert ID: {alert.id}")
        print(f"Severity: {alert.severity}")
        print(f"Message: {alert.message}")


def example_4_reports():
    """Example 4: Generate reports."""
    print("\n" + "=" * 60)
    print("Example 4: Report Generation")
    print("=" * 60)
    
    # Create sample feedback
    sample_feedback = [
        Feedback(
            id=f"fb_{i:03d}",
            source=FeedbackSource.GOOGLE_PLAY,
            content=content,
            author=f"user{i}",
            rating=rating
        )
        for i, (content, rating) in enumerate([
            ("Excellent app!", 5.0),
            ("Has bugs", 2.0),
            ("Feature request: dark mode", 4.0),
            ("Love it!", 5.0),
            ("Crashes frequently", 1.0),
            ("Very slow", 2.0),
            ("Amazing!", 5.0),
        ])
    ]
    
    # Process and generate report
    pipeline = FeedbackPipeline()
    processed = pipeline.process(sample_feedback)
    report = pipeline.generate_report(report_type="weekly")
    
    print("\nGenerated Weekly Report:")
    print(f"Report ID: {report.id}")
    print(f"Title: {report.title}")
    print(f"Total Feedback: {report.total_feedback}")
    print(f"Sentiment Distribution: {report.sentiment_distribution}")
    print(f"Recommendations:")
    for rec in report.recommendations:
        print(f"  - {rec}")


def example_5_csv_import():
    """Example 5: Import feedback from CSV."""
    print("\n" + "=" * 60)
    print("Example 5: CSV Import")
    print("=" * 60)
    
    # Create sample CSV
    import csv
    from pathlib import Path
    
    csv_file = Path("sample_feedback.csv")
    with open(csv_file, 'w', newline='', encoding='utf-8') as f:
        writer = csv.DictWriter(f, fieldnames=['id', 'content', 'author', 'rating'])
        writer.writeheader()
        writer.writerows([
            {'id': '1', 'content': 'Great app!', 'author': 'user1', 'rating': '5'},
            {'id': '2', 'content': 'App crashes', 'author': 'user2', 'rating': '2'},
            {'id': '3', 'content': 'Need dark mode', 'author': 'user3', 'rating': '3'},
        ])
    
    # Import from CSV
    csv_source = CSVSource()
    feedback = csv_source.fetch(file_path=str(csv_file))
    
    print(f"Imported {len(feedback)} feedback items from CSV")
    for f in feedback:
        print(f"  - {f.id}: {f.content[:50]}...")
    
    # Cleanup
    csv_file.unlink()


if __name__ == "__main__":
    print("\n" + "🚀 " * 20)
    print("FEEDBACK INTELLIGENCE SYSTEM - EXAMPLES")
    print("🚀 " * 20 + "\n")
    
    try:
        example_1_basic_processing()
        example_2_trends_and_insights()
        example_3_alerts()
        example_4_reports()
        example_5_csv_import()
        
        print("\n" + "✅ " * 20)
        print("All examples completed successfully!")
        print("✅ " * 20 + "\n")
        
    except Exception as e:
        print(f"\n❌ Error running examples: {str(e)}")
        import traceback
        traceback.print_exc()
