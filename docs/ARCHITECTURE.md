# Architecture & Implementation Guide

## System Overview

The Multi-Source Feedback Intelligence System is a layered architecture designed to process and analyze feedback from multiple sources efficiently and reliably.

```
┌─────────────────────────────────────────────────────────────┐
│                    Presentation Layer                        │
│  ┌──────────────────┐              ┌──────────────────┐     │
│  │   Streamlit      │              │   REST API       │     │
│  │   Dashboard      │              │   (FastAPI)      │     │
│  └──────────────────┘              └──────────────────┘     │
└─────────────────────────────────────────────────────────────┘
                          ↑
┌─────────────────────────────────────────────────────────────┐
│                   Application Layer                          │
│  ┌──────────────────────────────────────────────────────┐  │
│  │           Main Processing Pipeline                    │  │
│  │  ┌──────────┐ ┌──────────┐ ┌──────────────────────┐  │  │
│  │  │ Ingestion│→│Processing│→│Intelligence Engine   │  │  │
│  │  └──────────┘ └──────────┘ └──────────────────────┘  │  │
│  │         ↓          ↓                ↓                  │  │
│  │    Data In      Analysis      Insights &             │  │
│  │                                Trends                 │  │
│  └──────────────────────────────────────────────────────┘  │
│  ┌──────────────────────────────────────────────────────┐  │
│  │              Action & Integration Layer               │  │
│  │  ┌──────────────┐ ┌──────────────┐ ┌──────────────┐  │  │
│  │  │ Alert Manager│ │Report Manager│ │ Integration  │  │  │
│  │  └──────────────┘ └──────────────┘ └──────────────┘  │  │
│  └──────────────────────────────────────────────────────┘  │
└─────────────────────────────────────────────────────────────┘
                          ↓
┌─────────────────────────────────────────────────────────────┐
│                   Data Layer                                 │
│  ┌──────────────┐ ┌──────────────┐ ┌──────────────────┐   │
│  │  PostgreSQL  │ │  Redis Cache │ │  File Storage    │   │
│  │  Database    │ │  (Sessions)  │ │  (Uploads)       │   │
│  └──────────────┘ └──────────────┘ └──────────────────┘   │
└─────────────────────────────────────────────────────────────┘
```

## Core Layers

### 1. Ingestion Layer (`src/ingestion/`)

Responsible for collecting feedback from multiple sources.

#### Components:
- **BaseIngestionSource**: Abstract base class for all sources
- **GooglePlaySource**: Google Play Store API integration
- **AppStoreSource**: App Store RSS feed integration
- **CSVSource**: CSV file import

#### Data Flow:
```python
GooglePlaySource → Feedback objects
AppStoreSource   → Feedback objects
CSVSource        → Feedback objects
```

#### Example:
```python
from src.ingestion.google_play import GooglePlaySource

source = GooglePlaySource(api_key="key", app_id="com.example")
feedback = source.fetch(max_results=100)
```

### 2. Processing Layer (`src/processing/`)

Transforms raw feedback into structured, analyzed data.

#### Components:
- **TextCleaner**: Removes noise, normalizes text
  - URL removal
  - Email removal
  - Whitespace normalization
  - Case normalization

- **SentimentAnalyzer**: ML-based sentiment detection
  - Transformer-based (distilbert)
  - Fallback to keyword-based
  - Confidence scores

- **FeedbackCategorizer**: Auto-categorization
  - Bug reports
  - Feature requests
  - UI/UX feedback
  - Performance issues
  - Security concerns
  - Pricing
  - Documentation
  - General feedback

#### Data Flow:
```
Raw Feedback
    ↓
Text Cleaning
    ↓
Sentiment Analysis
    ↓
Categorization
    ↓
Priority Scoring
    ↓
Processed Feedback
```

### 3. Intelligence Layer (`src/intelligence/`)

Derives insights and patterns from processed data.

#### Components:
- **TrendDetector**: Identifies patterns and trends
  - Daily sentiment distribution
  - Emerging issues
  - Topic extraction
  - Sentiment change calculation

- **InsightGenerator**: Actionable insights
  - Key findings extraction
  - Recommendations generation
  - Urgent issue identification
  - Satisfaction scoring

#### Example:
```python
pipeline = FeedbackPipeline()
processed = pipeline.process(raw_feedback)
trends = pipeline.generate_trends()
insights = pipeline.generate_insights()
```

### 4. Actions Layer (`src/actions/`)

Outputs and integrations based on analysis.

#### Components:
- **AlertManager**: Critical issue notifications
  - Critical alerts (security, crashes)
  - High-priority alerts
  - Sentiment spikes

- **ReportGenerator**: Structured reporting
  - Weekly reports
  - Monthly reports
  - Custom reports
  - PDF export

#### Example:
```python
alerts = pipeline.check_alerts()
report = pipeline.generate_report(report_type="weekly")
```

## Data Models (`src/models.py`)

### Feedback
Core feedback object with metadata.

```python
@dataclass
class Feedback:
    id: str
    source: FeedbackSource
    content: str
    author: str
    rating: Optional[float]
    timestamp: datetime
    sentiment: Optional[SentimentType]
    sentiment_score: Optional[float]
    category: Optional[str]
    priority: Optional[int]
    status: FeedbackStatus
    metadata: Dict[str, Any]
```

### AnalysisResult
Complete analysis including recommendations.

```python
@dataclass
class AnalysisResult:
    feedback_id: str
    sentiment: SentimentType
    sentiment_score: float
    category: str
    keywords: List[str]
    priority_score: float
    issues_found: List[str]
    recommendations: List[str]
```

### TrendData
Time-series trend information.

```python
@dataclass
class TrendData:
    period: str
    date: str
    total_feedback: int
    positive_count: int
    neutral_count: int
    negative_count: int
    average_rating: float
    trending_topics: List[str]
    top_issues: List[Dict]
    sentiment_change: Optional[float]
```

### Report
Comprehensive report structure.

```python
@dataclass
class Report:
    id: str
    title: str
    report_type: str
    start_date: datetime
    end_date: datetime
    total_feedback: int
    sentiment_distribution: Dict[str, int]
    top_issues: List[Dict]
    trends: List[TrendData]
    recommendations: List[str]
```

### Alert
Critical issue alerts.

```python
@dataclass
class Alert:
    id: str
    severity: str  # critical, high, medium, low
    message: str
    feedback_ids: List[str]
    created_at: datetime
    acknowledged: bool
    resolved: bool
```

## Main Pipeline (`src/pipeline.py`)

Orchestrates the entire feedback processing workflow.

```python
class FeedbackPipeline:
    def __init__(self):
        self.cleaner = TextCleaner()
        self.sentiment_analyzer = SentimentAnalyzer()
        self.categorizer = FeedbackCategorizer()
        self.trend_detector = TrendDetector()
        self.insight_generator = InsightGenerator()
        self.alert_manager = AlertManager()
        self.report_generator = ReportGenerator()
    
    def process(self, feedback_list):
        # Full processing pipeline
        pass
    
    def generate_trends(self):
        # Trend analysis
        pass
    
    def generate_insights(self):
        # Generate insights
        pass
    
    def check_alerts(self):
        # Create alerts if needed
        pass
    
    def generate_report(self, report_type):
        # Generate comprehensive report
        pass
```

## Configuration (`src/config.py`)

Centralized configuration management.

```python
# Environment
ENV = os.getenv("ENV", "development")
DEBUG = ENV == "development"

# Database
DATABASE_URL = os.getenv("DATABASE_URL", "postgresql://...")

# Redis
REDIS_URL = os.getenv("REDIS_URL", "redis://...")

# API Keys
GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY", "")
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "")

# Processing
BATCH_SIZE = 100
CHUNK_SIZE = 1000
MAX_RETRIES = 3
TIMEOUT = 30

# Sentiment
SENTIMENT_MODEL = "distilbert-base-uncased-finetuned-sst-2-english"
SENTIMENT_THRESHOLD = 0.5
```

## API Layer (`src/api/endpoints.py`)

RESTful API built with FastAPI.

### Endpoint Groups:

1. **Feedback Management**
   - GET /api/v1/feedback
   - POST /api/v1/feedback
   - POST /api/v1/feedback/import

2. **Analysis**
   - POST /api/v1/analysis/analyze
   - GET /api/v1/analysis/results/{id}

3. **Trends**
   - GET /api/v1/trends
   - GET /api/v1/trends/sentiment

4. **Reports**
   - GET /api/v1/reports
   - POST /api/v1/reports/generate
   - GET /api/v1/reports/{id}
   - GET /api/v1/reports/{id}/export

5. **Alerts**
   - GET /api/v1/alerts
   - POST /api/v1/alerts/{id}/acknowledge
   - POST /api/v1/alerts/{id}/resolve

6. **Insights**
   - GET /api/v1/insights
   - GET /api/v1/insights/recommendations

## Dashboard (`dashboard/app.py`)

Interactive Streamlit application with multiple pages.

### Pages:

1. **Dashboard**: Real-time KPIs and trends
2. **Analysis**: Detailed feedback review
3. **Trends**: Historical analysis
4. **Reports**: Report generation
5. **Alerts**: Alert management
6. **Settings**: Configuration

## Processing Flow Example

```python
# 1. Collect feedback from sources
gp_source = GooglePlaySource(api_key, app_id)
raw_feedback = gp_source.fetch(max_results=100)

# 2. Initialize pipeline
pipeline = FeedbackPipeline()

# 3. Process feedback
processed_feedback = pipeline.process(raw_feedback)
# - Text cleaning
# - Sentiment analysis
# - Categorization
# - Priority scoring

# 4. Analyze trends
trends = pipeline.generate_trends()

# 5. Generate insights
insights = pipeline.generate_insights()

# 6. Check for alerts
alerts = pipeline.check_alerts()

# 7. Generate reports
report = pipeline.generate_report(report_type="weekly")

# 8. Store/export results
export_to_database(processed_feedback)
send_alerts(alerts)
export_report_as_pdf(report)
```

## Deployment Architecture

### Local Development
```
Local Machine
├── Streamlit Dashboard (port 8501)
├── FastAPI Server (port 8000)
└── In-memory/SQLite storage
```

### Production with Docker
```
Docker Compose
├── PostgreSQL (5432)
├── Redis (6379)
├── FastAPI API (8000)
└── Streamlit Dashboard (8501)
```

### Kubernetes Deployment
```
Kubernetes Cluster
├── API Pod (replicas: 3)
├── Dashboard Pod (replicas: 1)
├── Worker Pod (replicas: 2)
├── PostgreSQL StatefulSet
└── Redis StatefulSet
```

## Performance Considerations

### Optimization Strategies:

1. **Batch Processing**
   - Process feedback in batches of 100-1000
   - Use async/await for I/O operations
   - Cache sentiment model in memory

2. **Database Optimization**
   - Index on feedback.source, feedback.timestamp
   - Connection pooling with sqlalchemy
   - Query optimization for trend analysis

3. **API Performance**
   - Response caching with Redis
   - Pagination for large result sets
   - Async endpoint handlers

4. **ML Model Optimization**
   - Load model once, reuse
   - Batch inference when possible
   - Consider lightweight models for edge

## Error Handling

### Strategy:
1. **Graceful Degradation**: Fallback to simpler methods if ML fails
2. **Logging**: Comprehensive logging at all levels
3. **Retries**: Automatic retries with exponential backoff
4. **Monitoring**: Track error rates and patterns

### Example:
```python
try:
    sentiment, score = analyzer.analyze(text)
except Exception as e:
    logger.error(f"Sentiment analysis failed: {e}")
    sentiment, score = fallback_sentiment(text)
```

## Testing Strategy

### Test Layers:
1. **Unit Tests** (`tests/test_processing.py`)
   - Individual component testing
   - Mock external dependencies

2. **Integration Tests** (`tests/test_pipeline.py`)
   - End-to-end pipeline testing
   - Real data flow

3. **API Tests** (optional)
   - Endpoint testing
   - Integration with database

## Future Enhancements

1. **Real-time Processing**: WebSocket for live feedback
2. **Advanced ML**: Custom model training on user data
3. **Multi-language**: Support for non-English feedback
4. **Predictive Analytics**: Forecast sentiment trends
5. **Custom Integrations**: Slack, Teams, Jira connections
6. **Advanced Segmentation**: User group analysis
7. **Competitive Benchmarking**: Compare with competitors
8. **Mobile App**: Native mobile dashboard

---

**Architecture designed for scalability, maintainability, and performance.**
