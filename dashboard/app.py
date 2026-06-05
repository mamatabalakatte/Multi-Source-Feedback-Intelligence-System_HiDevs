"""Streamlit Dashboard for Feedback Intelligence System."""

import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime, timedelta
import json
import logging

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Page configuration
st.set_page_config(
    page_title="Feedback Intelligence Dashboard",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
    <style>
    .metric-card {
        padding: 20px;
        border-radius: 10px;
        background-color: #f0f2f6;
        margin: 10px 0;
    }
    .positive {
        color: #28a745;
    }
    .negative {
        color: #dc3545;
    }
    .neutral {
        color: #ffc107;
    }
    </style>
""", unsafe_allow_html=True)

# Sidebar Navigation
st.sidebar.title("🚀 Feedback Intelligence")
page = st.sidebar.radio(
    "Select Page",
    ["📊 Dashboard", "🔍 Analysis", "📈 Trends", "📋 Reports", "🚨 Alerts", "⚙️ Settings"]
)

# Demo data generation (replace with real data in production)
def generate_demo_data():
    """Generate demo data for visualization."""
    dates = pd.date_range(start='2024-01-01', end='2024-06-05', freq='D')
    data = {
        'date': dates,
        'positive': [25 + i % 15 for i in range(len(dates))],
        'neutral': [15 + i % 10 for i in range(len(dates))],
        'negative': [10 + i % 8 for i in range(len(dates))],
    }
    return pd.DataFrame(data)

def generate_demo_feedback():
    """Generate demo feedback data."""
    return pd.DataFrame({
        'id': ['FB001', 'FB002', 'FB003', 'FB004', 'FB005'],
        'source': ['Google Play', 'App Store', 'CSV Upload', 'Google Play', 'App Store'],
        'rating': [5, 4, 2, 3, 1],
        'content': [
            'Great app, very useful!',
            'Good interface but slow loading',
            'App crashes frequently',
            'Decent features',
            'Worst app ever, full of bugs'
        ],
        'sentiment': ['Positive', 'Neutral', 'Negative', 'Neutral', 'Negative'],
        'category': ['General', 'Performance', 'Bug Report', 'General', 'Bug Report'],
        'priority': [2, 5, 9, 4, 8]
    })


# ============= DASHBOARD PAGE =============
if page == "📊 Dashboard":
    st.title("📊 Feedback Intelligence Dashboard")
    
    # KPI Metrics
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric("Total Feedback", "1,247", "+12%")
    with col2:
        st.metric("Avg Rating", "3.8 ⭐", "+0.2")
    with col3:
        st.metric("Satisfaction Score", "78%", "+5%")
    with col4:
        st.metric("Active Alerts", "3", "⚠️")
    
    # Charts Row 1
    st.subheader("Sentiment Trend Over Time")
    demo_data = generate_demo_data()
    
    col1, col2 = st.columns([2, 1])
    
    with col1:
        # Line chart for sentiment trend
        fig = px.line(
            demo_data,
            x='date',
            y=['positive', 'neutral', 'negative'],
            title='Sentiment Distribution Over Time',
            labels={'value': 'Count', 'date': 'Date'},
            markers=True
        )
        fig.update_layout(hovermode='x unified', height=400)
        st.plotly_chart(fig, use_container_width=True)
    
    with col1:
        # Pie chart for current distribution
        current_data = demo_data.iloc[-1]
        sentiment_dist = [current_data['positive'], current_data['neutral'], current_data['negative']]
        
        fig_pie = px.pie(
            values=sentiment_dist,
            names=['Positive', 'Neutral', 'Negative'],
            colors=['#28a745', '#ffc107', '#dc3545'],
            title='Current Sentiment Distribution'
        )
        fig_pie.update_layout(height=400)
        st.plotly_chart(fig_pie, use_container_width=True)
    
    with col2:
        st.subheader("Top Categories")
        categories_data = pd.DataFrame({
            'Category': ['Bug Report', 'Feature Request', 'UI/UX', 'Performance', 'General'],
            'Count': [145, 234, 89, 67, 412]
        })
        st.bar_chart(categories_data.set_index('Category')['Count'], height=400)


# ============= ANALYSIS PAGE =============
elif page == "🔍 Analysis":
    st.title("🔍 Detailed Feedback Analysis")
    
    # Filter section
    col1, col2, col3 = st.columns(3)
    
    with col1:
        date_filter = st.date_input("Date Range", [datetime.now() - timedelta(days=7), datetime.now()])
    
    with col2:
        sentiment_filter = st.multiselect(
            "Sentiment",
            options=['Positive', 'Neutral', 'Negative'],
            default=['Positive', 'Neutral', 'Negative']
        )
    
    with col3:
        source_filter = st.multiselect(
            "Source",
            options=['Google Play', 'App Store', 'CSV Upload', 'Web Form', 'Email'],
            default=['Google Play', 'App Store']
        )
    
    st.divider()
    
    # Feedback table
    st.subheader("Filtered Feedback")
    feedback_df = generate_demo_feedback()
    
    # Format the dataframe for display
    display_df = feedback_df[['id', 'source', 'rating', 'sentiment', 'category', 'priority']]
    
    # Color sentiment column
    def color_sentiment(val):
        if val == 'Positive':
            return 'background-color: #d4edda'
        elif val == 'Negative':
            return 'background-color: #f8d7da'
        else:
            return 'background-color: #fff3cd'
    
    st.dataframe(
        display_df.style.applymap(color_sentiment, subset=['sentiment']),
        use_container_width=True
    )
    
    # Detailed feedback view
    st.subheader("Detailed Feedback")
    selected_feedback = st.selectbox(
        "Select Feedback to View",
        options=feedback_df['id'],
        format_func=lambda x: f"{x} - {feedback_df[feedback_df['id'] == x]['content'].values[0][:50]}"
    )
    
    selected_item = feedback_df[feedback_df['id'] == selected_feedback].iloc[0]
    
    with st.expander("Full Details", expanded=True):
        col1, col2 = st.columns(2)
        with col1:
            st.write(f"**ID:** {selected_item['id']}")
            st.write(f"**Source:** {selected_item['source']}")
            st.write(f"**Rating:** {selected_item['rating']} ⭐")
            st.write(f"**Category:** {selected_item['category']}")
        with col2:
            st.write(f"**Sentiment:** {selected_item['sentiment']}")
            st.write(f"**Priority:** {selected_item['priority']}/10")
        
        st.write(f"**Content:** {selected_item['content']}")


# ============= TRENDS PAGE =============
elif page == "📈 Trends":
    st.title("📈 Trend Analysis")
    
    # Time period selector
    period = st.radio("Select Period", ["Daily", "Weekly", "Monthly"], horizontal=True)
    
    # Trend charts
    col1, col2 = st.columns(2)
    
    with col1:
        # Rating trend
        demo_data = generate_demo_data()
        demo_data['avg_rating'] = 3.5 + (demo_data['positive'] - demo_data['negative']) / 100
        
        fig_rating = px.line(
            demo_data,
            x='date',
            y='avg_rating',
            title='Average Rating Trend',
            markers=True
        )
        fig_rating.add_hline(y=3.8, line_dash="dash", line_color="green", annotation_text="Target")
        st.plotly_chart(fig_rating, use_container_width=True)
    
    with col2:
        # Feedback volume trend
        fig_volume = px.bar(
            demo_data,
            x='date',
            y=[col for col in demo_data.columns if col != 'date'],
            title='Feedback Volume by Sentiment',
            barmode='stack'
        )
        st.plotly_chart(fig_volume, use_container_width=True)
    
    # Emerging issues
    st.subheader("🔴 Emerging Issues")
    emerging_issues = pd.DataFrame({
        'Issue': ['App Crashes', 'Slow Loading', 'Login Errors', 'Missing Feature X'],
        'Mentions': [45, 32, 28, 25],
        'Trend': ['↑ +15%', '↑ +8%', '↓ -5%', '↑ +12%'],
        'Last Reported': ['2 hours ago', '1 hour ago', '5 hours ago', '30 mins ago']
    })
    st.dataframe(emerging_issues, use_container_width=True)


# ============= REPORTS PAGE =============
elif page == "📋 Reports":
    st.title("📋 Reports")
    
    # Report type selection
    report_type = st.radio("Report Type", ["Weekly Summary", "Monthly Insights", "Custom Report"], horizontal=True)
    
    if report_type == "Weekly Summary":
        st.subheader("Weekly Feedback Report")
        st.write("**Period:** June 1-7, 2024")
        
        col1, col2, col3 = st.columns(3)
        with col1:
            st.metric("Total Feedback", "234")
        with col2:
            st.metric("Avg Sentiment Score", "0.72")
        with col3:
            st.metric("Critical Issues", "2")
        
        st.subheader("Key Findings")
        findings = [
            "🔴 App crashing on Android 12+ devices - 15 reports",
            "🟡 Performance degradation after recent update - 8 reports",
            "🟢 Users praise new UI design - positive feedback trending up 25%"
        ]
        for finding in findings:
            st.write(f"- {finding}")
        
        st.subheader("Recommendations")
        recommendations = [
            "Priority 1: Fix Android 12+ crash (affecting 5% of users)",
            "Priority 2: Run performance optimization sprint",
            "Action: Feature the positive UI feedback in marketing"
        ]
        for rec in recommendations:
            st.info(rec)
        
        # Export option
        col1, col2 = st.columns(2)
        with col1:
            if st.button("📥 Export as PDF"):
                st.success("Report exported successfully!")
        with col2:
            if st.button("📧 Email Report"):
                st.success("Report sent to team!")


# ============= ALERTS PAGE =============
elif page == "🚨 Alerts":
    st.title("🚨 Active Alerts")
    
    alerts_data = pd.DataFrame({
        'ID': ['ALT001', 'ALT002', 'ALT003'],
        'Severity': ['🔴 Critical', '🟠 High', '🟡 Medium'],
        'Message': [
            'App crashes reported (5 issues)',
            'Negative sentiment spike detected',
            'Performance issues trending'
        ],
        'Count': [15, 45, 28],
        'Created': ['2 hours ago', '1 hour ago', '30 mins ago'],
        'Status': ['New', 'Acknowledged', 'New']
    })
    
    st.dataframe(alerts_data, use_container_width=True)
    
    # Alert management
    st.subheader("Alert Management")
    selected_alert = st.selectbox("Select Alert to Manage", alerts_data['ID'])
    
    col1, col2, col3 = st.columns(3)
    with col1:
        if st.button("✅ Acknowledge"):
            st.success("Alert acknowledged!")
    with col2:
        if st.button("🔧 Investigate"):
            st.info("Opening investigation panel...")
    with col3:
        if st.button("✔️ Resolve"):
            st.success("Alert marked as resolved!")


# ============= SETTINGS PAGE =============
elif page == "⚙️ Settings":
    st.title("⚙️ Settings")
    
    with st.expander("Data Source Configuration", expanded=True):
        st.subheader("Google Play Store")
        col1, col2 = st.columns(2)
        with col1:
            app_id = st.text_input("App ID", value="com.example.app")
        with col2:
            api_key = st.text_input("API Key", type="password")
        
        st.subheader("App Store")
        col1, col2 = st.columns(2)
        with col1:
            app_id_ios = st.text_input("App ID (iOS)", value="123456789")
        with col2:
            country_code = st.text_input("Country Code", value="us")
        
        st.subheader("CSV Import")
        csv_file = st.file_uploader("Upload CSV File", type="csv")
    
    with st.expander("Analysis Settings"):
        sentiment_model = st.selectbox(
            "Sentiment Analysis Model",
            ["distilbert-base-uncased-finetuned-sst-2-english", "roberta-base"]
        )
        threshold = st.slider("Sentiment Threshold", 0.0, 1.0, 0.5)
    
    with st.expander("Notification Settings"):
        email_enabled = st.checkbox("Enable Email Notifications", value=True)
        email_address = st.text_input("Email Address", value="team@example.com")
        
        alert_frequency = st.radio(
            "Alert Frequency",
            ["Immediate", "Hourly", "Daily", "Weekly"]
        )
    
    with st.expander("Report Settings"):
        report_frequency = st.radio(
            "Report Frequency",
            ["Daily", "Weekly", "Monthly"]
        )
        report_recipients = st.text_area(
            "Report Recipients (comma-separated)",
            value="manager@example.com,team@example.com"
        )
    
    if st.button("💾 Save Settings"):
        st.success("Settings saved successfully!")


# Footer
st.divider()
col1, col2, col3 = st.columns(3)
with col1:
    st.caption("🔄 Last updated: 2 minutes ago")
with col2:
    st.caption("📊 v1.0.0")
with col3:
    st.caption("Made with ❤️ by HiDevs")
