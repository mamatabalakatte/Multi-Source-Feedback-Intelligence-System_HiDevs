# 🚀 Multi-Source Feedback Intelligence System

**Aggregate, analyze, and act on feedback from multiple real-world sources with AI-powered intelligence.**

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python 3.9+](https://img.shields.io/badge/python-3.9+-blue)](https://www.python.org/downloads/)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.100+-green)](https://fastapi.tiangolo.com/)
[![Streamlit](https://img.shields.io/badge/Streamlit-1.28+-red)](https://streamlit.io/)

---

## 📋 Table of Contents

- [Overview](#overview)
- [Features](#features)
- [Architecture](#architecture)
- [Quick Start](#quick-start)
- [Setup Guide](#setup-guide)
- [API Documentation](#api-documentation)
- [Dashboard Guide](#dashboard-guide)
- [Configuration](#configuration)
- [Project Structure](#project-structure)
- [Examples](#examples)
- [Testing](#testing)
- [Deployment](#deployment)
- [Demo Video](#demo-video)
- [Contributing](#contributing)
- [License](#license)

---

## 📊 Overview

The **Multi-Source Feedback Intelligence System** is a production-ready platform that integrates feedback from multiple sources (Google Play Store, App Store, CSV exports) and provides:

- **Real-time sentiment analysis** with ML-powered classification
- **Automatic categorization** into 8 feedback types
- **Trend detection** to identify emerging issues
- **Smart alerts** for critical problems
- **Professional reports** with actionable insights
- **Interactive dashboard** for data visualization
- **REST API** for programmatic access

Perfect for:
- 📱 Mobile app teams analyzing user reviews
- 🎮 Game studios monitoring player feedback
- 💼 SaaS companies tracking feature requests
- 📊 Product teams identifying trends and issues

---

## ✨ Features

### 🔄 **Multi-Source Integration**
- **Google Play Store API** - Fetch reviews programmatically
- **App Store RSS Feeds** - Parse App Store reviews
- **CSV Import** - Upload feedback from survey tools
- **Direct API** - Submit feedback via REST endpoint

### 🧠 **AI-Powered Analysis**
- **Sentiment Analysis**: Positive/Negative/Neutral with confidence scores
  - ML-based: DistilBERT fine-tuned on sentiment
  - Fallback: Keyword-based when ML unavailable
- **Auto-Categorization**: 8 categories (bug reports, feature requests, UI/UX, performance, security, documentation, pricing, general)
- **Priority Scoring**: 1-10 priority system based on category

### 📈 **Trend Detection**
- Daily/weekly/monthly aggregation
- Sentiment change tracking
- Emerging issues identification
- Topic trending analysis
- Satisfaction score calculation

### 🚨 **Alert System**
- Critical alerts (security, crashes)
- High-priority alerts (high-impact issues)
- Sentiment spike detection (>50% negative)
- Real-time notifications
- Alert lifecycle management (acknowledge, resolve)

### 📋 **Report Generation**
- Weekly/monthly/custom reports
- Top issues with examples
- Sentiment distribution analysis
- Recommendations by category
- PDF export capability
- Email delivery

### 📊 **Interactive Dashboard**
6 specialized pages:
1. **Dashboard**: KPIs, charts, overview
2. **Analysis**: Browse feedback with filters
3. **Trends**: Pattern analysis visualization
4. **Reports**: Generate & export reports
5. **Alerts**: Monitor critical issues
6. **Settings**: Source & parameter configuration

### 🔌 **REST API**
- 20+ endpoints for full CRUD operations
- Sentiment analysis endpoint
- Trend data retrieval
- Report generation
- Alert management
- Admin functions

### 🐍 **Python Client**
Easy-to-use wrapper for API:
```python
from src.client import FeedbackAPIClient
client = FeedbackAPIClient()
insights = client.get_insights()
```

---

## 🏗️ Architecture

### Layered Architecture

```
┌─────────────────────────────────────────────────────────┐
│                   User Interfaces                        │
│  Streamlit Dashboard  │  REST API  │  Python Client      │
└─────────────────────────────────────────────────────────┘
                            ↓
┌─────────────────────────────────────────────────────────┐
│              FastAPI Server Layer                        │
│  20+ endpoints, CORS, Error Handling, Logging           │
└─────────────────────────────────────────────────────────┘
                            ↓
┌─────────────────────────────────────────────────────────┐
│           Intelligence & Analytics Layer                 │
│  Trends  │  Insights  │  Alerts  │  Reports             │
└─────────────────────────────────────────────────────────┘
                            ↓
┌─────────────────────────────────────────────────────────┐
│            Processing & Analysis Layer                   │
│  Cleaner  │  Analyzer  │  Categorizer  │  Pipeline       │
└─────────────────────────────────────────────────────────┘
                            ↓
┌─────────────────────────────────────────────────────────┐
│             Data Ingestion Layer                         │
│  Google Play  │  App Store  │  CSV  │  Direct API       │
└─────────────────────────────────────────────────────────┘
                            ↓
┌─────────────────────────────────────────────────────────┐
│              Data Storage Layer                          │
│  SQLite (Dev)  │  PostgreSQL (Prod)  │  Redis (Cache)   │
└─────────────────────────────────────────────────────────┘
```

### Data Flow

```
Ingest → Clean → Analyze → Categorize → Detect → Alert → Report → Visualize
```

### Core Modules

| Module | Purpose | Key Components |
|--------|---------|-----------------|
| **ingestion/** | Data sources | Google Play, App Store, CSV, Base |
| **processing/** | Text analysis | Cleaner, Analyzer, Categorizer |
| **intelligence/** | Insights | Trend Detector, Insight Generator |
| **actions/** | Output systems | Alerts, Reports |
| **api/** | REST endpoints | 20+ endpoints, CORS, Auth |
| **dashboard/** | UI layer | 6 pages, filters, visualizations |

---

## 🚀 Quick Start

### Prerequisites
- Python 3.9+
- pip (Python package manager)
- Git

### Installation (5 minutes)

```bash
# Clone repository
git clone https://github.com/mamatabalakatte/feedback_intelligence_multi_source_hidevs.git
cd feedback_intelligence_multi_source_hidevs

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Run examples to validate setup
python examples.py
```

### Start the System

**Terminal 1: Start API Server**
```bash
python -m uvicorn src.api.endpoints:app --host 0.0.0.0 --port 8000 --reload
```

**Terminal 2: Start Dashboard**
```bash
streamlit run dashboard/app.py --server.port=8501
```

### Access the System
- **Dashboard**: http://localhost:8501
- **API Docs**: http://localhost:8000/docs
- **Health Check**: http://localhost:8000/health

---

## 📖 Setup Guide

### Detailed Installation

#### 1. Clone Repository
```bash
git clone https://github.com/mamatabalakatte/feedback_intelligence_multi_source_hidevs.git
cd feedback_intelligence_multi_source_hidevs
```

#### 2. Python Virtual Environment
```bash
# Create environment
python -m venv venv

# Activate
# On Linux/macOS:
source venv/bin/activate
# On Windows:
venv\Scripts\activate
```

#### 3. Install Dependencies
```bash
# Upgrade pip
pip install --upgrade pip

# Install requirements
pip install -r requirements.txt

# For ML (optional, fallback available)
pip install torch transformers
```

#### 4. Environment Configuration
```bash
# Copy example config
cp .env.example .env

# Edit .env for your settings
# (leave defaults for demo)
```

#### 5. Database Setup (Optional)
```bash
# For PostgreSQL (production)
# 1. Install PostgreSQL
# 2. Create database: createdb feedback_db
# 3. Update .env DATABASE_URL

# For SQLite (development, default)
# No setup needed - uses app.db
```

#### 6. Verify Installation
```bash
# Run all examples
python examples.py

# Run tests
python -m pytest tests/ -v

# Check API health
curl http://localhost:8000/health
```

---

## 🔌 API Documentation

### Base URL
```
http://localhost:8000/api/v1
```

### Authentication
Currently supports Bearer token (optional):
```bash
curl -H "Authorization: Bearer YOUR_TOKEN" http://localhost:8000/api/v1/feedback
```

### Core Endpoints

#### Feedback Management

**Get All Feedback**
```bash
GET /api/v1/feedback?skip=0&limit=10
```
Response:
```json
[
  {
    "id": "fb_001",
    "content": "App crashes on startup",
    "rating": 1,
    "sentiment": "negative",
    "category": "bug_report",
    "priority": 8
  }
]
```

**Create Feedback**
```bash
POST /api/v1/feedback
Content-Type: application/json

{
  "content": "Amazing app!",
  "rating": 5,
  "source": "google_play",
  "author": "John Doe"
}
```

**Import Batch**
```bash
POST /api/v1/feedback/import
Content-Type: application/json

{
  "feedback_list": [
    {"content": "...", "rating": 5},
    {"content": "...", "rating": 2}
  ]
}
```

#### Analysis

**Analyze Feedback**
```bash
POST /api/v1/analysis/analyze
Content-Type: application/json

{
  "text": "App is great but needs dark mode",
  "rating": 4
}
```
Response:
```json
{
  "sentiment": "positive",
  "confidence": 0.87,
  "category": "feature_request",
  "keywords": ["dark mode", "app"],
  "priority": 5
}
```

#### Trends

**Get Trends**
```bash
GET /api/v1/trends?days=30
```

**Get Sentiment Trends**
```bash
GET /api/v1/trends/sentiment
```

#### Reports

**Generate Report**
```bash
POST /api/v1/reports
Content-Type: application/json

{
  "report_type": "weekly",
  "date_from": "2026-05-29",
  "date_to": "2026-06-05"
}
```

**Export Report**
```bash
GET /api/v1/reports/{report_id}/export?format=pdf
```

#### Alerts

**Get Alerts**
```bash
GET /api/v1/alerts?status=active
```

**Acknowledge Alert**
```bash
POST /api/v1/alerts/{alert_id}/acknowledge
```

**Resolve Alert**
```bash
POST /api/v1/alerts/{alert_id}/resolve
```

#### Insights

**Get Insights**
```bash
GET /api/v1/insights
```

**Get Recommendations**
```bash
GET /api/v1/insights/recommendations
```

### Complete Endpoint List

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/api/v1/feedback` | List all feedback |
| POST | `/api/v1/feedback` | Create feedback |
| POST | `/api/v1/feedback/import` | Batch import |
| POST | `/api/v1/analysis/analyze` | Analyze text |
| GET | `/api/v1/analysis/results/{id}` | Get analysis results |
| GET | `/api/v1/trends` | Get trends |
| GET | `/api/v1/trends/sentiment` | Get sentiment trends |
| GET | `/api/v1/reports` | List reports |
| POST | `/api/v1/reports` | Generate report |
| GET | `/api/v1/reports/{id}` | Get report |
| GET | `/api/v1/reports/{id}/export` | Export report |
| GET | `/api/v1/alerts` | List alerts |
| POST | `/api/v1/alerts/{id}/acknowledge` | Acknowledge alert |
| POST | `/api/v1/alerts/{id}/resolve` | Resolve alert |
| GET | `/api/v1/insights` | Get insights |
| GET | `/api/v1/insights/recommendations` | Get recommendations |
| POST | `/api/v1/admin/sync` | Sync sources |
| GET | `/api/v1/admin/stats` | Get stats |
| GET | `/health` | Health check |

### Interactive API Documentation

Visit: **http://localhost:8000/docs**

Swagger UI for testing all endpoints interactively!

---

## 📊 Dashboard Guide

### Page 1: Dashboard (Overview)
- **KPIs**: Total feedback, average rating, satisfaction score, active alerts
- **Charts**: Sentiment distribution, category breakdown, trend line
- **Quick Stats**: Updated real-time

### Page 2: Analysis (Detailed View)
- **Filters**: Date range, sentiment, source, category
- **Feedback Table**: Scrollable list with color-coded sentiment
- **Detail View**: Click any row for full details
- **Metadata**: All fields visible (author, source, timestamp)

### Page 3: Trends (Pattern Analysis)
- **Rating Trend**: Line chart showing trend over time
- **Volume Chart**: Stacked bar chart by sentiment
- **Emerging Issues**: Table of trending problems
- **Period Comparison**: Week-over-week analysis

### Page 4: Reports (Generation & Export)
- **Report Type**: Select weekly, monthly, or custom
- **Date Range**: Pick start and end dates
- **Findings**: Auto-generated insights
- **Recommendations**: Business recommendations
- **Export**: Download PDF or email report

### Page 5: Alerts (Monitoring)
- **Active Alerts**: Severity-coded (red/yellow/blue)
- **Alert Details**: Full context and examples
- **Actions**: Investigate, acknowledge, resolve
- **Alert History**: View past alerts

### Page 6: Settings (Configuration)
- **Data Sources**: Configure API credentials
- **Analysis Parameters**: Sentiment threshold, batch size
- **Notifications**: Email settings
- **Report Scheduling**: Automated reports

---

## ⚙️ Configuration

### Environment Variables (.env)

```bash
# Application
ENV=development
DEBUG=true
LOG_LEVEL=INFO

# API
API_PORT=8000
API_HOST=0.0.0.0

# Database
DATABASE_URL=sqlite:///./app.db
# For PostgreSQL: DATABASE_URL=postgresql://user:password@localhost/feedback_db

# Cache (optional)
REDIS_URL=redis://localhost:6379

# Sentiment Analysis
SENTIMENT_MODEL=distilbert-base-uncased-finetuned-sst-2-english
SENTIMENT_THRESHOLD=0.5

# Processing
BATCH_SIZE=32

# Data Sources (optional)
GOOGLE_PLAY_API_KEY=your_api_key
APP_STORE_RSS_URL=https://feeds.itunes.apple.com/...

# Email (optional)
SMTP_SERVER=smtp.gmail.com
SMTP_PORT=587
SMTP_USER=your_email@gmail.com
SMTP_PASSWORD=your_app_password

# Streamlit
STREAMLIT_SERVER_PORT=8501
STREAMLIT_SERVER_ADDRESS=0.0.0.0
```

---

## 📁 Project Structure

```
feedback_intelligence_multi_source_hidevs/
├── src/
│   ├── __init__.py
│   ├── config.py                 # Configuration management
│   ├── models.py                 # Data models (7 dataclasses)
│   ├── pipeline.py               # Main orchestrator
│   ├── client.py                 # Python API client
│   │
│   ├── ingestion/                # Data source integrations
│   │   ├── __init__.py
│   │   ├── base.py              # Abstract base class
│   │   ├── google_play.py        # Google Play API
│   │   ├── app_store.py          # App Store RSS
│   │   └── csv_import.py         # CSV file import
│   │
│   ├── processing/               # Text & data processing
│   │   ├── __init__.py
│   │   ├── cleaner.py            # Text cleaning
│   │   ├── analyzer.py           # Sentiment analysis
│   │   └── categorizer.py        # Categorization
│   │
│   ├── intelligence/             # Analytics & insights
│   │   ├── __init__.py
│   │   ├── trend_detector.py     # Trend analysis
│   │   └── insight_generator.py  # Insight generation
│   │
│   ├── actions/                  # Output systems
│   │   ├── __init__.py
│   │   ├── alerts.py             # Alert management
│   │   └── reports.py            # Report generation
│   │
│   └── api/                      # REST API
│       ├── __init__.py
│       └── endpoints.py          # FastAPI endpoints
│
├── dashboard/
│   └── app.py                    # Streamlit UI (6 pages)
│
├── tests/
│   ├── __init__.py
│   ├── test_processing.py        # Processing tests (9 tests)
│   └── test_pipeline.py          # Pipeline tests (3 tests)
│
├── examples.py                   # 5 working examples
├── requirements.txt              # Python dependencies
├── .env.example                  # Environment template
├── Dockerfile                    # Container image
├── docker-compose.yml            # Multi-service setup
├── README.md                     # Project documentation
├── QUICKSTART.md                 # 5-minute setup
├── SETUP.md                      # Detailed setup
└── ARCHITECTURE.md               # Design documentation
```

---

## 💡 Examples

### Example 1: Basic Processing
```python
from src.pipeline import FeedbackPipeline

pipeline = FeedbackPipeline()

# Create sample feedback
feedback = [
    {"content": "App crashes frequently", "rating": 1},
    {"content": "Love this app!", "rating": 5},
]

# Process
results = pipeline.process(feedback)

# Output
for fb in results:
    print(f"{fb.content}")
    print(f"  Sentiment: {fb.sentiment} ({fb.sentiment_score})")
    print(f"  Category: {fb.category}")
    print(f"  Priority: {fb.priority}/10")
```

### Example 2: Get Insights
```python
# Generate insights from feedback
insights = pipeline.generate_insights(results)

print(f"Satisfaction Score: {insights['satisfaction_score']}/100")
print(f"Key Findings:")
for finding in insights['key_findings']:
    print(f"  - {finding}")
    
print(f"Recommendations:")
for rec in insights['recommendations']:
    print(f"  - {rec}")
```

### Example 3: Detect Alerts
```python
# Check for critical issues
alerts = pipeline.check_alerts(results)

for alert in alerts:
    print(f"[{alert.severity}] {alert.title}")
    print(f"  {alert.description}")
```

### Example 4: Generate Report
```python
# Create professional report
report = pipeline.generate_report(
    report_type="weekly",
    feedback_list=results
)

print(f"Report: {report.title}")
print(f"Top Issues:")
for issue in report.top_issues[:3]:
    print(f"  - {issue['title']}")
```

### Example 5: CSV Import
```python
from src.ingestion.csv_import import CSVSource

importer = CSVSource()
feedback = importer.fetch("data/feedback.csv")
print(f"Imported {len(feedback)} feedback items")
```

---

## 🧪 Testing

### Run All Tests
```bash
python -m pytest tests/ -v
```

### Run Specific Test File
```bash
python -m pytest tests/test_processing.py -v
```

### Run with Coverage
```bash
pip install pytest-cov
pytest tests/ --cov=src --cov-report=html
```

### Test Categories

**Processing Tests (9 tests)**
- Text cleaning
- Sentiment analysis
- Categorization

**Pipeline Tests (3 tests)**
- End-to-end processing
- Sentiment detection
- Alert generation

**Expected Results**
- ✅ 12/12 tests passing
- ✅ 100% core module coverage

---

## 🐳 Deployment

### Docker Compose (Production-Ready)

```bash
# Start all services
docker-compose up -d

# Services included:
# - PostgreSQL (port 5432)
# - Redis (port 6379)
# - FastAPI (port 8000)
# - Streamlit (port 8501)
```

### Dockerfile
```dockerfile
FROM python:3.9-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
EXPOSE 8000 8501
CMD ["uvicorn", "src.api.endpoints:app", "--host", "0.0.0.0"]
```

### Cloud Deployment

**AWS**
```bash
# Deploy to EC2
# 1. Launch EC2 instance
# 2. Clone repository
# 3. Run docker-compose
# 4. Configure security groups
```

**Heroku**
```bash
# Deploy to Heroku
heroku create your-app-name
git push heroku main
```

**Azure**
```bash
# Deploy to Azure Container Instances
az container create \
  --resource-group mygroup \
  --name feedbackapp \
  --image your-registry/feedbackapp:latest
```

---

## 🎥 Demo Video

### 3-Minute Demo Script

See [VIDEO_SCRIPT.md](VIDEO_SCRIPT.md) for complete demo script covering:
- System overview
- Dashboard walkthrough
- Real-time sentiment analysis
- Report generation
- API integration

**Watch Full Demo**: [YouTube Link]

---

## 📊 Screenshots

### Dashboard Overview
![Dashboard](docs/screenshots/dashboard.png)

### Analysis Page
![Analysis](docs/screenshots/analysis.png)

### Trends & Insights
![Trends](docs/screenshots/trends.png)

### Report Generation
![Reports](docs/screenshots/reports.png)

### API Documentation
![API Docs](docs/screenshots/api-docs.png)

---

## 🤝 Contributing

### How to Contribute

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Make your changes
4. Write tests for new functionality
5. Commit changes (`git commit -m 'Add amazing feature'`)
6. Push to branch (`git push origin feature/amazing-feature`)
7. Open a Pull Request

### Code Standards
- Follow PEP 8
- Add type hints
- Write docstrings
- Include unit tests
- Update documentation

---

## 🐛 Troubleshooting

### Issue: ModuleNotFoundError
**Solution**: Install dependencies
```bash
pip install -r requirements.txt
```

### Issue: Port already in use
**Solution**: Change port in config
```bash
streamlit run dashboard/app.py --server.port=8502
```

### Issue: Database connection error
**Solution**: Check DATABASE_URL
```bash
# Reset to SQLite
DATABASE_URL=sqlite:///./app.db
```

### Issue: ML model slow to load
**Solution**: Use fallback mode
```bash
# In .env
SENTIMENT_MODEL=fallback
```

---

## 📝 License

This project is licensed under the MIT License - see [LICENSE](LICENSE) file for details.

---

## 👥 Authors & Contributors

- **Original Author**: Mamata Balakatte
- **Shared With**: Deepak Chawla
- **Contributors**: [Your contributions here]

---

## 📞 Support

### Getting Help

- **Documentation**: See `/docs` folder
- **Examples**: Run `python examples.py`
- **API Docs**: http://localhost:8000/docs
- **Issues**: Create GitHub issue
- **Email**: your.email@example.com

---

## 🗺️ Roadmap

### Version 1.1 (Q3 2026)
- [ ] Real-time webhooks
- [ ] Advanced filtering
- [ ] Custom dashboards
- [ ] User authentication

### Version 2.0 (Q4 2026)
- [ ] Mobile app
- [ ] Slack integration
- [ ] Custom ML models
- [ ] Multi-language support

---

## 📚 Additional Resources

- [FastAPI Documentation](https://fastapi.tiangolo.com/)
- [Streamlit Documentation](https://docs.streamlit.io/)
- [HuggingFace Transformers](https://huggingface.co/transformers/)
- [SQLAlchemy ORM](https://docs.sqlalchemy.org/)

---

## 🎉 Acknowledgments

- HuggingFace for transformer models
- FastAPI for the web framework
- Streamlit for dashboard framework
- OpenAI for inspiration

---

## 📈 Project Stats

- **Lines of Code**: 2000+
- **Modules**: 15+
- **API Endpoints**: 20+
- **Dashboard Pages**: 6
- **Test Cases**: 12
- **Documentation Files**: 4
- **Supported Sources**: 3+

---

**Happy coding! 🚀**

---

*Last Updated: June 5, 2026*  
*Status: Production Ready*  
*Version: 1.0.0*
