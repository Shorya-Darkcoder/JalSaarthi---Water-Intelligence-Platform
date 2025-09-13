import streamlit as st
import pandas as pd
import numpy as np
import plotly.graph_objects as go
import plotly.express as px
from plotly.subplots import make_subplots
from datetime import datetime, timedelta
import folium
from streamlit_folium import st_folium
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(__file__)))

from models.groundwater_model import GroundwaterAnalyzer
from utils.data_loader import load_dwlr_data
from utils.config import GROUNDWATER_CONFIG

def show_page():
    """Main groundwater evaluation page"""
    st.header("🌍 Real-time Groundwater Evaluation from DWLR")
    st.markdown("**SIH-25068 Problem Statement Implementation**")
    
    # Initialize analyzer
    if 'gw_analyzer' not in st.session_state:
        st.session_state.gw_analyzer = GroundwaterAnalyzer()
    
    # Sidebar controls
    with st.sidebar:
        st.subheader("📊 Data Controls")
        
        # Data source selection
        data_source = st.selectbox(
            "Select Data Source",
            ["Upload DWLR File", "Use Sample Data", "Real-time API"]
        )
        
        # Time range selection
        time_range = st.selectbox(
            "Time Period",
            ["Last 7 days", "Last 30 days", "Last 90 days", "Custom Range"]
        )
        
        if time_range == "Custom Range":
            start_date = st.date_input("Start Date", datetime.now() - timedelta(days=30))
            end_date = st.date_input("End Date", datetime.now())
        
        # Location selection
        st.subheader("🌍 Location")
        location = st.text_input("Enter Location", value="Mumbai, Maharashtra")
        
        # Analysis parameters
        st.subheader("⚙️ Analysis Parameters")
        critical_level = st.slider("Critical Water Level (m)", 0.0, 50.0, 20.0)
        prediction_days = st.slider("Prediction Period (days)", 1, 30, 7)
    
    # Main content area
    col1, col2 = st.columns([2, 1])
    
    with col1:
        # Data loading and display
        if data_source == "Upload DWLR File":
            handle_file_upload()
        elif data_source == "Use Sample Data":
            handle_sample_data()
        else:
            handle_realtime_data()
    
    with col2:
        show_key_metrics()
    
    # Analysis tabs
    tab1, tab2, tab3, tab4, tab5 = st.tabs([
        "📈 Water Level Trends", 
        "🔮 Predictions", 
        "🗺️ Spatial Analysis", 
        "⚠️ Alerts & Warnings",
        "📊 Statistical Analysis"
    ])
    
    with tab1:
        show_water_level_trends()
    
    with tab2:
        show_predictions()
    
    with tab3:
        show_spatial_analysis()
    
    with tab4:
        show_alerts_warnings()
    
    with tab5:
        show_statistical_analysis()

def handle_file_upload():
    """Handle DWLR file upload"""
    uploaded_file = st.file_uploader(
        "Upload DWLR Data File",
        type=['csv', 'xlsx', 'xls'],
        help="Upload your Digital Water Level Recorder data file"
    )
    
    if uploaded_file is not None:
        try:
            # Load data
            if uploaded_file.name.endswith('.csv'):
                df = pd.read_csv(uploaded_file)
            else:
                df = pd.read_excel(uploaded_file)
            
            st.success(f"✅ Successfully loaded {len(df)} records from {uploaded_file.name}")
            
            # Data preview
            with st.expander("📋 Data Preview"):
                st.dataframe(df.head())
            
            # Store in session state
            st.session_state.dwlr_data = df
            
        except Exception as e:
            st.error(f"❌ Error loading file: {str(e)}")

def handle_sample_data():
    """Load and display sample DWLR data"""
    if st.button("🔄 Load Sample Data"):
        df = generate_sample_dwlr_data()
        st.session_state.dwlr_data = df
        st.success("✅ Sample data loaded successfully")
    
    if 'dwlr_data' in st.session_state:
        with st.expander("📋 Sample Data Preview"):
            st.dataframe(st.session_state.dwlr_data.head(10))

def handle_realtime_data():
    """Handle real-time data connection"""
    st.info("🔄 Real-time API integration coming soon...")
    
    if st.button("🔗 Connect to Real-time Feed"):
        # Simulate real-time data
        df = generate_sample_dwlr_data()
        st.session_state.dwlr_data = df
        st.success("✅ Connected to real-time data feed")

def show_key_metrics():
    """Display key groundwater metrics"""
    st.subheader("🎯 Key Metrics")
    
    if 'dwlr_data' in st.session_state:
        df = st.session_state.dwlr_data
        
        # Calculate metrics
        current_level = df['water_level'].iloc[-1] if not df.empty else 0
        avg_level = df['water_level'].mean()
        level_change = df['water_level'].iloc[-1] - df['water_level'].iloc[0] if len(df) > 1 else 0
        
        # Display metrics
        st.metric(
            label="Current Water Level",
            value=f"{current_level:.2f} m",
            delta=f"{level_change:.2f} m"
        )
        
        st.metric(
            label="Average Level (Period)",
            value=f"{avg_level:.2f} m"
        )
        
        # Status indicator
        if current_level < 20:  # Critical threshold
            st.error("🚨 Critical Level")
        elif current_level < 30:
            st.warning("⚠️ Low Level")
        else:
            st.success("✅ Normal Level")
        
        # Additional metrics
        st.markdown("---")
        st.markdown("**Additional Info:**")
        st.write(f"📊 Total Records: {len(df)}")
        st.write(f"📅 Data Range: {df['timestamp'].min()} to {df['timestamp'].max()}")
    else:
        st.info("📊 Load data to see metrics")

def show_water_level_trends():
    """Display water level trend analysis"""
    st.subheader("📈 Water Level Trends Analysis")
    
    if 'dwlr_data' in st.session_state:
        df = st.session_state.dwlr_data
        
        # Create trend chart
        fig = go.Figure()
        
        fig.add_trace(go.Scatter(
            x=df['timestamp'],
            y=df['water_level'],
            mode='lines+markers',
            name='Water Level',
            line=dict(color='#2E86C1', width=2),
            marker=dict(size=4)
        ))
        
        # Add critical level line
        fig.add_hline(
            y=20, 
            line_dash="dash", 
            line_color="red",
            annotation_text="Critical Level"
        )
        
        fig.update_layout(
            title="Water Level Over Time",
            xaxis_title="Time",
            yaxis_title="Water Level (m)",
            hovermode='x unified',
            height=400
        )
        
        st.plotly_chart(fig, use_container_width=True)
        
        # Trend statistics
        col1, col2 = st.columns(2)
        
        with col1:
            st.subheader("📊 Trend Statistics")
            trend_slope = calculate_trend_slope(df)
            st.write(f"**Trend Direction:** {'⬆️ Rising' if trend_slope > 0 else '⬇️ Declining'}")
            st.write(f"**Rate of Change:** {abs(trend_slope):.4f} m/day")
        
        with col2:
            st.subheader("🎯 Key Observations")
            max_level = df['water_level'].max()
            min_level = df['water_level'].min()
            st.write(f"**Maximum Level:** {max_level:.2f} m")
            st.write(f"**Minimum Level:** {min_level:.2f} m")
            st.write(f"**Range:** {max_level - min_level:.2f} m")
    else:
        st.info("📊 Load DWLR data to view trends")

def show_predictions():
    """Display groundwater level predictions"""
    st.subheader("🔮 Groundwater Level Predictions")
    
    if 'dwlr_data' in st.session_state:
        df = st.session_state.dwlr_data
        
        # Generate predictions
        predictions = generate_predictions(df, days=7)
        
        # Create prediction chart
        fig = go.Figure()
        
        # Historical data
        fig.add_trace(go.Scatter(
            x=df['timestamp'],
            y=df['water_level'],
            mode='lines',
            name='Historical Data',
            line=dict(color='#2E86C1', width=2)
        ))
        
        # Predictions
        fig.add_trace(go.Scatter(
            x=predictions['timestamp'],
            y=predictions['predicted_level'],
            mode='lines+markers',
            name='Predictions',
            line=dict(color='orange', width=2, dash='dash'),
            marker=dict(size=6)
        ))
        
        # Confidence interval
        fig.add_trace(go.Scatter(
            x=predictions['timestamp'],
            y=predictions['upper_bound'],
            mode='lines',
            name='Upper Confidence',
            line=dict(color='orange', width=1),
            showlegend=False
        ))
        
        fig.add_trace(go.Scatter(
            x=predictions['timestamp'],
            y=predictions['lower_bound'],
            mode='lines',
            name='Confidence Interval',
            line=dict(color='orange', width=1),
            fill='tonexty',
            fillcolor='rgba(255,165,0,0.2)'
        ))
        
        fig.update_layout(
            title="Water Level Predictions (Next 7 Days)",
            xaxis_title="Time",
            yaxis_title="Water Level (m)",
            height=400
        )
        
        st.plotly_chart(fig, use_container_width=True)
        
        # Prediction insights
        st.subheader("🎯 Prediction Insights")
        
        col1, col2 = st.columns(2)
        with col1:
            future_trend = "declining" if predictions['predicted_level'].iloc[-1] < df['water_level'].iloc[-1] else "rising"
            st.write(f"**Expected Trend:** {future_trend.title()}")
            st.write(f"**Predicted Level (7 days):** {predictions['predicted_level'].iloc[-1]:.2f} m")
        
        with col2:
            min_predicted = predictions['predicted_level'].min()
            if min_predicted < 20:
                st.error("⚠️ Critical level expected within 7 days")
            else:
                st.success("✅ Levels expected to remain stable")
    else:
        st.info("📊 Load data to generate predictions")

def show_spatial_analysis():
    """Display spatial analysis with maps"""
    st.subheader("🗺️ Spatial Analysis")
    
    # Create map
    center_lat, center_lon = 19.0760, 72.8777  # Mumbai coordinates
    m = folium.Map(location=[center_lat, center_lon], zoom_start=10)
    
    # Add sample monitoring points
    monitoring_points = [
        {"lat": 19.0760, "lon": 72.8777, "name": "Station 1", "level": 25.5, "status": "Normal"},
        {"lat": 19.0896, "lon": 72.8656, "name": "Station 2", "level": 18.2, "status": "Critical"},
        {"lat": 19.0544, "lon": 72.8793, "name": "Station 3", "level": 22.8, "status": "Normal"},
        {"lat": 19.0726, "lon": 72.8941, "name": "Station 4", "level": 16.5, "status": "Critical"},
    ]
    
    for point in monitoring_points:
        color = "red" if point["status"] == "Critical" else "green"
        folium.CircleMarker(
            location=[point["lat"], point["lon"]],
            radius=10,
            popup=f"{point['name']}<br>Level: {point['level']} m<br>Status: {point['status']}",
            color=color,
            fill=True,
            fillOpacity=0.7
        ).add_to(m)
    
    # Display map
    st_data = st_folium(m, width=700, height=400)
    
    # Spatial statistics
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("📍 Monitoring Stations")
        for point in monitoring_points:
            status_icon = "🔴" if point["status"] == "Critical" else "🟢"
            st.write(f"{status_icon} **{point['name']}**: {point['level']} m")
    
    with col2:
        st.subheader("🎯 Spatial Summary")
        critical_count = sum(1 for p in monitoring_points if p["status"] == "Critical")
        total_count = len(monitoring_points)
        st.write(f"**Total Stations:** {total_count}")
        st.write(f"**Critical Stations:** {critical_count}")
        st.write(f"**Percentage Critical:** {(critical_count/total_count)*100:.1f}%")

def show_alerts_warnings():
    """Display alerts and warning system"""
    st.subheader("⚠️ Alerts & Warning System")
    
    # Alert configuration
    with st.expander("⚙️ Alert Settings"):
        critical_threshold = st.slider("Critical Threshold (m)", 0.0, 50.0, 20.0)
        warning_threshold = st.slider("Warning Threshold (m)", 0.0, 50.0, 30.0)
        enable_notifications = st.checkbox("Enable Email Notifications", value=True)
    
    if 'dwlr_data' in st.session_state:
        df = st.session_state.dwlr_data
        current_level = df['water_level'].iloc[-1]
        
        # Generate alerts
        alerts = []
        
        if current_level < critical_threshold:
            alerts.append({
                "level": "CRITICAL",
                "message": f"Water level critically low: {current_level:.2f} m",
                "color": "error",
                "icon": "🚨"
            })
        elif current_level < warning_threshold:
            alerts.append({
                "level": "WARNING", 
                "message": f"Water level below warning threshold: {current_level:.2f} m",
                "color": "warning",
                "icon": "⚠️"
            })
        else:
            alerts.append({
                "level": "NORMAL",
                "message": f"Water level normal: {current_level:.2f} m",
                "color": "success", 
                "icon": "✅"
            })
        
        # Display alerts
        for alert in alerts:
            if alert["color"] == "error":
                st.error(f"{alert['icon']} **{alert['level']}**: {alert['message']}")
            elif alert["color"] == "warning":
                st.warning(f"{alert['icon']} **{alert['level']}**: {alert['message']}")
            else:
                st.success(f"{alert['icon']} **{alert['level']}**: {alert['message']}")
        
        # Alert history
        st.subheader("📜 Recent Alerts")
        alert_history = generate_alert_history()
        st.dataframe(alert_history)
    else:
        st.info("📊 Load data to see alerts")

def show_statistical_analysis():
    """Display detailed statistical analysis"""
    st.subheader("📊 Statistical Analysis")
    
    if 'dwlr_data' in st.session_state:
        df = st.session_state.dwlr_data
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.subheader("📈 Descriptive Statistics")
            stats = df['water_level'].describe()
            st.write(f"**Count:** {stats['count']:.0f}")
            st.write(f"**Mean:** {stats['mean']:.2f} m")
            st.write(f"**Std Dev:** {stats['std']:.2f} m")
            st.write(f"**Min:** {stats['min']:.2f} m")
            st.write(f"**Max:** {stats['max']:.2f} m")
        
        with col2:
            st.subheader("📊 Distribution")
            fig = px.histogram(
                df, 
                x='water_level',
                nbins=20,
                title="Water Level Distribution"
            )
            st.plotly_chart(fig, use_container_width=True)
        
        # Correlation analysis
        if len(df.columns) > 2:
            st.subheader("🔗 Correlation Analysis")
            numeric_cols = df.select_dtypes(include=[np.number]).columns
            if len(numeric_cols) > 1:
                corr_matrix = df[numeric_cols].corr()
                fig = px.imshow(
                    corr_matrix,
                    title="Correlation Matrix",
                    color_continuous_scale="RdBu_r"
                )
                st.plotly_chart(fig, use_container_width=True)
    else:
        st.info("📊 Load data for statistical analysis")

# Utility functions
def generate_sample_dwlr_data():
    """Generate sample DWLR data for demonstration"""
    dates = pd.date_range(start='2024-01-01', end='2024-12-31', freq='D')
    np.random.seed(42)
    
    # Generate realistic water level data with seasonal patterns
    base_level = 25
    seasonal_pattern = 5 * np.sin(2 * np.pi * np.arange(len(dates)) / 365)
    noise = np.random.normal(0, 2, len(dates))
    trend = -0.01 * np.arange(len(dates))  # Slight declining trend
    
    water_levels = base_level + seasonal_pattern + noise + trend
    
    df = pd.DataFrame({
        'timestamp': dates,
        'water_level': water_levels,
        'temperature': np.random.normal(25, 5, len(dates)),
        'ph': np.random.normal(7.2, 0.5, len(dates)),
        'conductivity': np.random.normal(500, 100, len(dates))
    })
    
    return df

def calculate_trend_slope(df):
    """Calculate trend slope for water level data"""
    if len(df) < 2:
        return 0
    
    x = np.arange(len(df))
    y = df['water_level'].values
    slope = np.polyfit(x, y, 1)[0]
    return slope

def generate_predictions(df, days=7):
    """Generate simple predictions for water levels"""
    last_date = pd.to_datetime(df['timestamp'].iloc[-1])
    future_dates = pd.date_range(start=last_date + timedelta(days=1), periods=days, freq='D')
    
    # Simple linear prediction
    recent_data = df.tail(30)  # Use last 30 days
    trend = calculate_trend_slope(recent_data)
    last_level = df['water_level'].iloc[-1]
    
    predicted_levels = []
    for i in range(days):
        predicted_level = last_level + (trend * (i + 1))
        predicted_levels.append(predicted_level)
    
    # Add uncertainty bounds
    uncertainty = 2.0  # ±2m uncertainty
    upper_bounds = [level + uncertainty for level in predicted_levels]
    lower_bounds = [level - uncertainty for level in predicted_levels]
    
    predictions = pd.DataFrame({
        'timestamp': future_dates,
        'predicted_level': predicted_levels,
        'upper_bound': upper_bounds,
        'lower_bound': lower_bounds
    })
    
    return predictions

def generate_alert_history():
    """Generate sample alert history"""
    alerts = [
        {"Timestamp": "2024-12-10 09:30:00", "Level": "WARNING", "Message": "Water level below 30m threshold", "Station": "Station 2"},
        {"Timestamp": "2024-12-09 14:15:00", "Level": "CRITICAL", "Message": "Water level critically low at 18.5m", "Station": "Station 4"},
        {"Timestamp": "2024-12-08 11:45:00", "Level": "NORMAL", "Message": "Water level returned to normal", "Station": "Station 1"},
        {"Timestamp": "2024-12-07 16:20:00", "Level": "WARNING", "Message": "Declining trend detected", "Station": "Station 3"},
    ]
    
    return pd.DataFrame(alerts)

if __name__ == "__main__":
    show_page()