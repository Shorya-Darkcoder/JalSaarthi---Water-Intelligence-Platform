import streamlit as st
from streamlit_option_menu import option_menu
import sys
import os

# Add src directory to path for imports
sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))

from pages import groundwater_evaluation, rainwater_harvesting
from utils.config import APP_CONFIG

def main():
    # Page configuration
    st.set_page_config(
        page_title="JalSaarthi - Water Intelligence Platform",
        page_icon="💧",
        layout="wide",
        initial_sidebar_state="expanded"
    )

    # Custom CSS
    st.markdown("""
    <style>
    .main-header {
        font-size: 3rem;
        font-weight: bold;
        color: #2E86C1;
        text-align: center;
        margin-bottom: 2rem;
    }
    .sub-header {
        font-size: 1.2rem;
        color: #5D6D7E;
        text-align: center;
        margin-bottom: 3rem;
    }
    .metric-card {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 1rem;
        border-radius: 10px;
        color: white;
        text-align: center;
        margin: 1rem 0;
    }
    </style>
    """, unsafe_allow_html=True)

    # Main header
    st.markdown('<h1 class="main-header">🌊 JalSaarthi - Water Intelligence Platform</h1>', unsafe_allow_html=True)
    st.markdown('<p class="sub-header">Real-time Water Resource Management & Rainwater Harvesting Solutions</p>', unsafe_allow_html=True)

    # Sidebar navigation
    with st.sidebar:
        # Only show logo if it exists
        if os.path.exists("assets/logo.png"):
            st.image("assets/logo.png", width=200)
        else:
            st.markdown("### 🌊 JalSaarthi")
        
        selected = option_menu(
            menu_title="Navigation",
            options=["🏠 Home", "🌍 Groundwater Evaluation", "🏠 Rainwater Harvesting", "📊 Analytics Dashboard", "⚙️ Settings"],
            icons=["house", "globe", "house-door", "bar-chart", "gear"],
            menu_icon="cast",
            default_index=0,
            styles={
                "container": {"padding": "0!important", "background-color": "#fafafa"},
                "icon": {"color": "#2E86C1", "font-size": "18px"},
                "nav-link": {"font-size": "16px", "text-align": "left", "margin": "0px", "--hover-color": "#eee"},
                "nav-link-selected": {"background-color": "#2E86C1"},
            }
        )

    # Route to different pages based on selection
    if selected == "🏠 Home":
        show_home_page()
    elif selected == "🌍 Groundwater Evaluation":
        groundwater_evaluation.show_page()
    elif selected == "🏠 Rainwater Harvesting":
        rainwater_harvesting.show_page()
    elif selected == "📊 Analytics Dashboard":
        show_analytics_dashboard()
    elif selected == "⚙️ Settings":
        show_settings_page()

def show_home_page():
    """Display the home page with project overview"""
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("""
        ### 🎯 Problem Statement 1: Real-time Groundwater Evaluation
        **SIH-25068 - Real-time Groundwater Evaluation from DWLR**
        
        - Monitor groundwater levels in real-time
        - Analyze DWLR (Digital Water Level Recorder) data
        - Predict groundwater trends and patterns
        - Generate alerts for critical water levels
        - Provide actionable insights for water management
        """)
        
        if st.button("🚀 Launch Groundwater Module", use_container_width=True):
            st.session_state.page = "groundwater"
            st.rerun()

    with col2:
        st.markdown("""
        ### 🎯 Problem Statement 2: Rooftop Rainwater Harvesting
        **SIH-25065 - On-spot Rooftop Rainwater Harvesting (RTRWH)**
        
        - Calculate rainwater harvesting potential
        - Assess rooftop area and rainfall data
        - Design optimal harvesting systems
        - Cost-benefit analysis
        - Implementation recommendations
        """)
        
        if st.button("🚀 Launch Rainwater Module", use_container_width=True):
            st.session_state.page = "rainwater"
            st.rerun()

    # Key Features Section
    st.markdown("---")
    st.markdown("### 🌟 Key Features")
    
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.markdown("""
        <div class="metric-card">
            <h3>📈 Real-time Analytics</h3>
            <p>Live monitoring and analysis</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
        <div class="metric-card">
            <h3>🤖 AI-Powered Insights</h3>
            <p>Machine learning predictions</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col3:
        st.markdown("""
        <div class="metric-card">
            <h3>🗺️ Geospatial Analysis</h3>
            <p>Location-based intelligence</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col4:
        st.markdown("""
        <div class="metric-card">
            <h3>📊 Interactive Dashboards</h3>
            <p>Comprehensive visualizations</p>
        </div>
        """, unsafe_allow_html=True)

def show_analytics_dashboard():
    """Combined analytics dashboard for both modules"""
    st.header("📊 Analytics Dashboard")
    
    # Placeholder for combined analytics
    tab1, tab2, tab3 = st.tabs(["🌍 Groundwater Analytics", "🏠 Rainwater Analytics", "🔄 Comparative Analysis"])
    
    with tab1:
        st.info("Groundwater analytics will be displayed here")
    
    with tab2:
        st.info("Rainwater harvesting analytics will be displayed here")
    
    with tab3:
        st.info("Comparative analysis between groundwater and rainwater systems will be displayed here")

def show_settings_page():
    """Application settings and configuration"""
    st.header("⚙️ Settings")
    
    with st.expander("🌍 Location Settings"):
        st.text_input("Default Location", value="Mumbai, Maharashtra")
        st.slider("Map Zoom Level", 1, 20, 10)
    
    with st.expander("📊 Data Settings"):
        st.selectbox("Default Time Period", ["1 Month", "3 Months", "6 Months", "1 Year"])
        st.checkbox("Enable Real-time Updates", value=True)
    
    with st.expander("🎨 Display Settings"):
        st.selectbox("Theme", ["Light", "Dark", "Auto"])
        st.checkbox("Show Advanced Options", value=False)

if __name__ == "__main__":
    main()