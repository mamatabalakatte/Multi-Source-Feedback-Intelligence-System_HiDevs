# Quick Start Guide

Get the Feedback Intelligence System up and running in 5 minutes!

## Prerequisites

- Python 3.9+
- pip
- Git

## Installation

### 1. Clone the Repository

```bash
git clone https://github.com/mamatabalakatte/Multi-Source-Feedback-Intelligence-System_HiDevs.git
cd Multi-Source-Feedback-Intelligence-System_HiDevs
```

### 2. Create Virtual Environment

```bash
# Create virtual environment
python3.9 -m venv venv

# Activate virtual environment
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Setup Configuration

```bash
# Copy example environment file
cp .env.example .env

# Edit .env with your configuration (optional for demo)
# nano .env
```

## Running the Dashboard

The quickest way to see the system in action:

```bash
streamlit run dashboard/app.py
```

Then open your browser to `http://localhost:8501`

### Dashboard Features

- 📊 **Dashboard Tab**: Real-time metrics and sentiment trends
- 🔍 **Analysis Tab**: Detailed feedback review with filtering
- 📈 **Trends Tab**: Historical trend analysis
- 📋 **Reports Tab**: Generate and view reports
- 🚨 **Alerts Tab**: Critical issue notifications
- ⚙️ **Settings Tab**: Configuration options

## Running the API Server

```bash
python -m uvicorn src.api.endpoints:app --reload
```

Access API documentation at: `http://localhost:8000/docs`

## Running Examples

See the system in action with sample data:

```bash
python examples.py
```

This will demonstrate:
1. Basic feedback processing
2. Trend analysis
3. Alert generation
4. Report generation
5. CSV import

## Quick Usage Example

```python
from src.models import Feedback, FeedbackSource
from src.pipeline import FeedbackPipeline

# Create sample feedback
feedback = [
    Feedback(
        id="1",
        source=FeedbackSource.GOOGLE_PLAY,
        content="App crashes frequently",
        author="user1",
        rating=2.0
    )
]

# Process with pipeline
pipeline = FeedbackPipeline()
processed = pipeline.process(feedback)

# Print results
for fb in processed:
    print(f"Sentiment: {fb.sentiment}")
    print(f"Category: {fb.category}")
    print(f"Priority: {fb.priority}")
```

## Running Tests

```bash
# Run all tests
python -m pytest tests/

# Run with coverage
python -m pytest --cov=src tests/
```

## Docker Deployment

```bash
# Build image
docker build -f docker/Dockerfile -t feedback-intelligence .

# Run with docker-compose
cd docker
docker-compose up
```

Access services at:
- API: `http://localhost:8000`
- Dashboard: `http://localhost:8501`
- Database: `localhost:5432`
- Redis: `localhost:6379`

## Project Structure

```
├── src/                    # Main source code
│   ├── ingestion/         # Data collection
│   ├── processing/        # Text analysis
│   ├── intelligence/      # ML/AI components
│   ├── actions/           # Alerts & reports
│   ├── api/               # REST API
│   ├── config.py          # Configuration
│   ├── models.py          # Data models
│   └── pipeline.py        # Main orchestrator
├── dashboard/             # Streamlit dashboard
├── tests/                 # Test files
├── examples.py            # Usage examples
├── requirements.txt       # Dependencies
└── README.md              # Full documentation
```

## Key Features

✨ **Multi-Source Integration**
- Google Play Store
- App Store
- CSV files
- Web forms
- Email

🔍 **Smart Analysis**
- Sentiment analysis with confidence scores
- Automatic categorization
- Priority scoring
- Trend detection

📊 **Visualization**
- Interactive Streamlit dashboard
- Real-time metrics
- Charts and graphs
- Export functionality

🚨 **Automation**
- Critical alerts
- Scheduled reports
- Email notifications

## Common Tasks

### Import Feedback from CSV

```python
from src.ingestion.csv_import import CSVSource

csv_source = CSVSource()
feedback = csv_source.fetch("feedback.csv")
```

### Analyze Feedback

```python
from src.pipeline import FeedbackPipeline

pipeline = FeedbackPipeline()
processed = pipeline.process(raw_feedback)
insights = pipeline.generate_insights()
```

### Generate Report

```python
pipeline = FeedbackPipeline()
report = pipeline.generate_report(report_type="weekly")
```

### Check Alerts

```python
pipeline = FeedbackPipeline()
alerts = pipeline.check_alerts()
```

## Troubleshooting

### Streamlit Won't Start
```bash
# Clear cache and restart
streamlit cache clear
streamlit run dashboard/app.py
```

### Import Errors
```bash
# Reinstall dependencies
pip install -r requirements.txt --upgrade
```

### Port Already in Use
```bash
# Use different port
streamlit run dashboard/app.py --server.port=8502
```

## Next Steps

1. **Configure API Keys**: Add your Google and OpenAI API keys to `.env`
2. **Import Data**: Upload your feedback data via CSV or API
3. **Customize Categories**: Modify categorization in `src/processing/categorizer.py`
4. **Set Alerts**: Configure alert thresholds in `src/actions/alerts.py`
5. **Deploy**: Use Docker for production deployment

## Documentation

- [Full Setup Guide](docs/SETUP.md)
- [API Documentation](http://localhost:8000/docs)
- [Code Examples](examples.py)

## Support

- 📧 Email: [support@example.com]
- 💬 Discussion: [WhatsApp Group](https://chat.whatsapp.com/Bz15UzE8fWNBFJdOtkKmfZ)
- 🐛 Issues: [GitHub Issues](https://github.com/mamatabalakatte/Multi-Source-Feedback-Intelligence-System_HiDevs/issues)

## License

MIT License - See LICENSE file

---

**Made with ❤️ by HiDevs**
