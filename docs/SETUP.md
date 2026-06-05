# Multi-Source Feedback Intelligence System - Setup Guide

## Overview

The Multi-Source Feedback Intelligence System is a comprehensive Python-based solution that:
- Aggregates feedback from multiple sources (Google Play, App Store, CSV)
- Performs real-time sentiment analysis
- Identifies trends and emerging issues
- Generates automated reports and alerts
- Provides an interactive Streamlit dashboard

## Project Structure

```
feedback_intelligence/
├── src/
│   ├── ingestion/           # Data collection modules
│   │   ├── base.py         # Base ingestion class
│   │   ├── google_play.py  # Google Play Store integration
│   │   ├── app_store.py    # App Store RSS feed integration
│   │   └── csv_import.py   # CSV file import
│   ├── processing/         # Data processing pipeline
│   │   ├── cleaner.py      # Text cleaning & normalization
│   │   ├── analyzer.py     # Sentiment analysis
│   │   └── categorizer.py  # Feedback categorization
│   ├── intelligence/       # AI/ML components
│   │   ├── trend_detector.py    # Trend analysis
│   │   └── insight_generator.py # Insight generation
│   ├── actions/           # Output and integration
│   │   ├── alerts.py      # Alert management
│   │   └── reports.py     # Report generation
│   ├── api/               # REST API endpoints
│   │   └── endpoints.py   # FastAPI endpoints
│   ├── config.py          # Configuration
│   ├── models.py          # Data models
│   └── pipeline.py        # Main orchestrator
├── dashboard/             # Streamlit dashboard
│   └── app.py            # Dashboard application
├── tests/                 # Test suite
│   ├── test_processing.py
│   └── test_pipeline.py
├── docs/                  # Documentation
├── requirements.txt       # Dependencies
└── README.md             # This file
```

## Installation & Setup

### 1. Prerequisites

- Python 3.9+
- pip or conda
- PostgreSQL (for production)
- Redis (for async tasks)

### 2. Create Virtual Environment

```bash
# Using venv
python3.9 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Or using conda
conda create -n feedback-intelligence python=3.9
conda activate feedback-intelligence
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configuration

Create a `.env` file in the root directory:

```env
# Environment
ENV=development
DEBUG=True

# Database
DATABASE_URL=postgresql://user:password@localhost:5432/feedback_system

# Redis
REDIS_URL=redis://localhost:6379/0

# API Keys
GOOGLE_API_KEY=your_google_api_key_here
OPENAI_API_KEY=your_openai_api_key_here

# Email Configuration
SMTP_SERVER=smtp.gmail.com
SMTP_PORT=587
SMTP_USERNAME=your_email@gmail.com
SMTP_PASSWORD=your_app_password

# Logging
LOG_LEVEL=INFO
```

## Usage

### Running the API Server

```bash
# Development server
python -m uvicorn src.api.endpoints:app --reload

# Production server
gunicorn -w 4 -b 0.0.0.0:8000 src.api.endpoints:app
```

Access API documentation at: `http://localhost:8000/docs`

### Running the Streamlit Dashboard

```bash
streamlit run dashboard/app.py
```

Access dashboard at: `http://localhost:8501`

### Running Tests

```bash
# Run all tests
python -m pytest tests/

# Run specific test file
python -m pytest tests/test_processing.py

# Run with coverage
python -m pytest --cov=src tests/
```

## Core Components

### 1. Data Ingestion Layer

The ingestion layer collects feedback from multiple sources:

```python
from src.ingestion.google_play import GooglePlaySource
from src.ingestion.app_store import AppStoreSource
from src.ingestion.csv_import import CSVSource

# Google Play Store
gp_source = GooglePlaySource(api_key="your_key", app_id="com.example.app")
feedback = gp_source.fetch(max_results=100)

# App Store
as_source = AppStoreSource(app_id="123456789", country_code="us")
feedback = as_source.fetch(max_results=100)

# CSV Import
csv_source = CSVSource()
feedback = csv_source.fetch(file_path="feedback.csv")
```

### 2. Processing Pipeline

Process feedback through sentiment analysis, categorization, and prioritization:

```python
from src.pipeline import FeedbackPipeline

pipeline = FeedbackPipeline()
processed_feedback = pipeline.process(raw_feedback)

# Process and generate insights
trends = pipeline.generate_trends()
insights = pipeline.generate_insights()
alerts = pipeline.check_alerts()
```

### 3. Intelligence Engine

Generate actionable insights and detect trends:

```python
from src.intelligence.trend_detector import TrendDetector
from src.intelligence.insight_generator import InsightGenerator

trend_detector = TrendDetector()
trends = trend_detector.detect_trends(feedback_list)

insight_gen = InsightGenerator()
insights = insight_gen.generate_insights(feedback_list)
```

### 4. Action System

Create alerts and generate reports:

```python
from src.actions.alerts import AlertManager
from src.actions.reports import ReportGenerator

# Alerts
alert_manager = AlertManager()
alerts = alert_manager.check_and_create_alerts(feedback_list)

# Reports
report_gen = ReportGenerator()
weekly_report = report_gen.generate_report(report_type="weekly")
```

## API Endpoints

### Feedback Management

- `GET /api/v1/feedback` - Get feedback with filters
- `POST /api/v1/feedback` - Create new feedback
- `POST /api/v1/feedback/import` - Import from CSV

### Analysis

- `POST /api/v1/analysis/analyze` - Analyze feedback
- `GET /api/v1/analysis/results/{feedback_id}` - Get analysis results

### Trends

- `GET /api/v1/trends` - Get trend data
- `GET /api/v1/trends/sentiment` - Get sentiment trends

### Reports

- `GET /api/v1/reports` - List reports
- `POST /api/v1/reports/generate` - Generate new report
- `GET /api/v1/reports/{report_id}` - Get specific report
- `GET /api/v1/reports/{report_id}/export` - Export report

### Alerts

- `GET /api/v1/alerts` - Get active alerts
- `POST /api/v1/alerts/{alert_id}/acknowledge` - Acknowledge alert
- `POST /api/v1/alerts/{alert_id}/resolve` - Resolve alert

### Insights

- `GET /api/v1/insights` - Get AI insights
- `GET /api/v1/insights/recommendations` - Get recommendations

## Streamlit Dashboard Features

### 📊 Dashboard
- Real-time KPI metrics
- Sentiment trend visualization
- Category distribution charts
- Alert summary

### 🔍 Analysis
- Advanced filtering (date, sentiment, source)
- Detailed feedback review
- Categorization insights

### 📈 Trends
- Sentiment over time
- Rating trends
- Emerging issues detection
- Volume analysis

### 📋 Reports
- Automated report generation
- Weekly/monthly summaries
- PDF export
- Email distribution

### 🚨 Alerts
- Critical issue detection
- Sentiment spike alerts
- Priority-based notifications
- Alert management

### ⚙️ Settings
- Data source configuration
- Analysis parameters
- Notification preferences
- Report scheduling

## Data Models

### Feedback
- `id`: Unique identifier
- `source`: Data source (Google Play, App Store, etc.)
- `content`: Feedback text
- `author`: Author name
- `rating`: Numerical rating
- `sentiment`: Detected sentiment (positive/neutral/negative)
- `sentiment_score`: Confidence score
- `category`: Feedback category
- `priority`: Priority level (1-10)
- `status`: Processing status

### AnalysisResult
- Complete analysis including sentiment, categorization, and recommendations

### TrendData
- Period-based trend information with sentiment distribution

### Report
- Comprehensive report with insights, recommendations, and trends

### Alert
- Alert information with severity and feedback references

## Configuration Options

See `src/config.py` for all available configuration:

- **Processing**: Batch size, chunk size, timeouts
- **Sentiment Analysis**: Model selection, thresholds
- **Logging**: Log level and format
- **Database**: Connection settings
- **Email**: SMTP configuration
- **Report**: Schedule and format preferences

## Advanced Features

### 1. Multi-Language Support
The system can process feedback in multiple languages using transformer models.

### 2. Custom Categorization
Create custom feedback categories by extending `FeedbackCategorizer`.

### 3. Integration APIs
Connect with external systems via REST API endpoints.

### 4. Batch Processing
Process large volumes of feedback efficiently using async tasks.

### 5. Real-time Monitoring
Monitor feedback streams in real-time using WebSocket connections (coming soon).

## Production Deployment

### Docker Deployment

```bash
# Build Docker image
docker build -f docker/Dockerfile -t feedback-intelligence:latest .

# Run container
docker run -p 8000:8000 -p 8501:8501 --env-file .env feedback-intelligence:latest
```

### Kubernetes Deployment

See `deployment/` directory for Kubernetes manifests.

### Database Migration

```bash
# Create database schema
python -m alembic upgrade head
```

## Performance Metrics

- **Processing latency**: <200ms for single feedback item
- **Classification accuracy**: >85% for sentiment analysis
- **API response time**: <200ms p95
- **Dashboard load time**: <2 seconds

## Troubleshooting

### API Connection Issues
- Check if database is running
- Verify DATABASE_URL in .env file
- Check logs: `tail -f logs/app.log`

### Sentiment Analysis Errors
- Download required models: `python -m src.processing.analyzer`
- Check available disk space for models

### Dashboard Performance
- Clear Streamlit cache: `streamlit cache clear`
- Reduce date range in filters
- Check system memory

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Run tests: `pytest tests/`
5. Submit a pull request

## License

MIT License - See LICENSE file for details

## Support

For issues and questions:
- GitHub Issues: [Project Issues](https://github.com/mamatabalakatte/Multi-Source-Feedback-Intelligence-System_HiDevs/issues)
- Discussion Group: [WhatsApp Group](https://chat.whatsapp.com/Bz15UzE8fWNBFJdOtkKmfZ)

## Resources

- [FastAPI Documentation](https://fastapi.tiangolo.com/)
- [Streamlit Documentation](https://docs.streamlit.io/)
- [Transformers Library](https://huggingface.co/transformers/)
- [PostgreSQL](https://www.postgresql.org/)
- [Redis](https://redis.io/)

---

**Made with ❤️ by HiDevs**
