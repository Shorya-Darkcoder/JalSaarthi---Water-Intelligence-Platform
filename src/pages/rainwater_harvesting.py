import streamlit as st
import pandas as pd
import numpy as np
import plotly.graph_objects as go
import plotly.express as px
from datetime import datetime
import folium
from streamlit_folium import st_folium
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(__file__)))

from models.rainwater_model import RainwaterCalculator
from utils.config import RAINWATER_CONFIG

def show_page():
    """Main rainwater harvesting page"""
    st.header("🏠 On-spot Rooftop Rainwater Harvesting (RTRWH)")
    st.markdown("**SIH-25065 Problem Statement Implementation**")
    
    # Initialize calculator
    if 'rw_calculator' not in st.session_state:
        st.session_state.rw_calculator = RainwaterCalculator()
    
    # Main layout
    tab1, tab2, tab3, tab4 = st.tabs([
        "🏠 Site Assessment", 
        "💧 Harvesting Potential", 
        "💰 Cost-Benefit Analysis",
        "📋 Implementation Guide"
    ])
    
    with tab1:
        show_site_assessment()
    
    with tab2:
        show_harvesting_potential()
    
    with tab3:
        show_cost_benefit_analysis()
    
    with tab4:
        show_implementation_guide()

def show_site_assessment():
    """Site assessment for rainwater harvesting"""
    st.subheader("🏠 Site Assessment & Data Collection")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("### 📍 Location Details")
        
        # Location input
        location = st.text_input("Enter Address/Location", value="Mumbai, Maharashtra")
        
        # Coordinates (can be auto-filled from location)
        latitude = st.number_input("Latitude", value=19.0760, format="%.6f")
        longitude = st.number_input("Longitude", value=72.8777, format="%.6f")
        
        # Building details
        st.markdown("### 🏗️ Building Information")
        building_type = st.selectbox(
            "Building Type",
            ["Residential House", "Apartment Building", "Commercial", "Industrial", "Institutional"]
        )
        
        building_height = st.slider("Building Height (floors)", 1, 20, 2)
        occupants = st.number_input("Number of Occupants", min_value=1, value=4)
        
        # Rooftop details
        st.markdown("### 🏠 Rooftop Specifications")
        rooftop_length = st.number_input("Rooftop Length (m)", min_value=1.0, value=20.0)
        rooftop_width = st.number_input("Rooftop Width (m)", min_value=1.0, value=15.0)
        rooftop_area = rooftop_length * rooftop_width
        
        st.metric("Total Rooftop Area", f"{rooftop_area:.1f} m²")
    
    with col2:
        st.markdown("### 🌧️ Rainfall Data")
        
        # Rainfall input methods
        rainfall_method = st.radio(
            "Rainfall Data Source",
            ["Manual Entry", "Historical Data", "Live Weather API"]
        )
        
        if rainfall_method == "Manual Entry":
            annual_rainfall = st.number_input("Annual Rainfall (mm)", min_value=100, value=2500)
            monsoon_months = st.multiselect(
                "Monsoon Months",
                ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"],
                default=["Jun", "Jul", "Aug", "Sep"]
            )
        elif rainfall_method == "Historical Data":
            st.info("🔄 Loading historical rainfall data for the location...")
            annual_rainfall = get_historical_rainfall(latitude, longitude)
            st.write(f"Historical average: {annual_rainfall} mm/year")
        else:
            st.info("🌐 Connecting to weather API...")
            annual_rainfall = 2500  # Default value
        
        # Soil and drainage
        st.markdown("### 🌱 Site Conditions")
        soil_type = st.selectbox(
            "Soil Type",
            ["Sandy", "Clay", "Loam", "Rocky", "Mixed"]
        )
        
        drainage_condition = st.selectbox(
            "Existing Drainage",
            ["Good", "Moderate", "Poor", "No drainage"]
        )
        
        water_table_depth = st.slider("Water Table Depth (m)", 1, 50, 15)
        
        # Calculate runoff coefficient
        runoff_coefficient = calculate_runoff_coefficient(building_type, rooftop_area)
        st.metric("Runoff Coefficient", f"{runoff_coefficient:.2f}")
    
    # Site assessment results
    st.markdown("---")
    st.markdown("### 🎯 Site Assessment Summary")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        suitability_score = calculate_suitability_score(
            rooftop_area, annual_rainfall, soil_type, drainage_condition
        )
        st.metric("Suitability Score", f"{suitability_score}/100")
        
        if suitability_score >= 80:
            st.success("🟢 Highly Suitable")
        elif suitability_score >= 60:
            st.warning("🟡 Moderately Suitable")
        else:
            st.error("🔴 Requires Modifications")
    
    with col2:
        potential_harvest = (rooftop_area * annual_rainfall * runoff_coefficient) / 1000
        st.metric("Annual Harvest Potential", f"{potential_harvest:.0f} liters")
    
    with col3:
        water_demand = calculate_daily_water_demand(occupants, building_type)
        annual_demand = water_demand * 365
        demand_coverage = (potential_harvest / annual_demand) * 100
        st.metric("Demand Coverage", f"{min(demand_coverage, 100):.0f}%")
    
    # Store assessment data
    st.session_state.site_data = {
        'location': location,
        'latitude': latitude,
        'longitude': longitude,
        'building_type': building_type,
        'rooftop_area': rooftop_area,
        'annual_rainfall': annual_rainfall,
        'runoff_coefficient': runoff_coefficient,
        'occupants': occupants,
        'suitability_score': suitability_score,
        'potential_harvest': potential_harvest,
        'water_demand': water_demand
    }

def show_harvesting_potential():
    """Calculate and display rainwater harvesting potential"""
    st.subheader("💧 Rainwater Harvesting Potential Analysis")
    
    if 'site_data' not in st.session_state:
        st.warning("⚠️ Please complete the site assessment first")
        return
    
    site_data = st.session_state.site_data
    
    # Monthly rainfall distribution
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("### 📊 Monthly Rainfall Distribution")
        monthly_rainfall = generate_monthly_rainfall(site_data['annual_rainfall'])
        
        fig = go.Figure()
        fig.add_trace(go.Bar(
            x=list(monthly_rainfall.keys()),
            y=list(monthly_rainfall.values()),
            marker_color='lightblue',
            name='Monthly Rainfall'
        ))
        
        fig.update_layout(
            title="Monthly Rainfall Pattern",
            xaxis_title="Month",
            yaxis_title="Rainfall (mm)",
            height=400
        )
        
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        st.markdown("### 💧 Monthly Harvest Potential")
        monthly_harvest = calculate_monthly_harvest(monthly_rainfall, site_data)
        
        fig = go.Figure()
        fig.add_trace(go.Scatter(
            x=list(monthly_harvest.keys()),
            y=list(monthly_harvest.values()),
            mode='lines+markers',
            marker_color='blue',
            name='Harvest Potential'
        ))
        
        fig.update_layout(
            title="Monthly Harvest Potential",
            xaxis_title="Month",
            yaxis_title="Harvest (Liters)",
            height=400
        )
        
        st.plotly_chart(fig, use_container_width=True)
    
    # Storage requirements
    st.markdown("### 🏪 Storage System Design")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        max_monthly_harvest = max(monthly_harvest.values())
        recommended_tank_size = max_monthly_harvest * 1.2  # 20% buffer
        st.metric("Recommended Tank Size", f"{recommended_tank_size:.0f} L")
    
    with col2:
        total_annual_harvest = sum(monthly_harvest.values())
        st.metric("Total Annual Harvest", f"{total_annual_harvest:.0f} L")
    
    with col3:
        efficiency = min((total_annual_harvest / (site_data['water_demand'] * 365)) * 100, 100)
        st.metric("System Efficiency", f"{efficiency:.0f}%")
    
    # System components sizing
    st.markdown("### ⚙️ System Components Sizing")
    
    components = calculate_system_components(site_data, recommended_tank_size)
    
    components_df = pd.DataFrame(list(components.items()), columns=['Component', 'Specification'])
    st.table(components_df)
    
    # Water quality considerations
    st.markdown("### 🧪 Water Quality & Treatment")
    
    with st.expander("💧 First Flush Diverter"):
        st.write("• Recommended capacity: 1-2mm of roof area")
        st.write(f"• Your requirement: {(site_data['rooftop_area'] * 1.5):.0f} liters")
        st.write("• Purpose: Remove initial contaminated runoff")
    
    with st.expander("🔬 Filtration System"):
        st.write("• Pre-filtration: Leaf screen and debris filter")
        st.write("• Primary filtration: Sand and gravel filter")
        st.write("• Secondary filtration: Activated carbon (optional)")
        st.write("• Disinfection: UV sterilization or chlorination")

def show_cost_benefit_analysis():
    """Cost-benefit analysis for the rainwater harvesting system"""
    st.subheader("💰 Cost-Benefit Analysis")
    
    if 'site_data' not in st.session_state:
        st.warning("⚠️ Please complete the site assessment first")
        return
    
    site_data = st.session_state.site_data
    
    # Cost parameters
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("### 💵 System Costs")
        
        # Component costs
        tank_cost_per_liter = st.slider("Tank Cost (₹/liter)", 20, 100, 50)
        pipe_cost = st.slider("Piping & Fittings (₹)", 5000, 20000, 10000)
        pump_cost = st.slider("Pump System (₹)", 5000, 25000, 15000)
        filter_cost = st.slider("Filtration System (₹)", 10000, 50000, 25000)
        installation_cost = st.slider("Installation Cost (₹)", 10000, 50000, 20000)
        
        tank_size = (site_data['rooftop_area'] * site_data['annual_rainfall'] * 
                    site_data['runoff_coefficient'] / 1000) * 1.2 / 12  # Monthly storage
        
        total_cost = (tank_size * tank_cost_per_liter + pipe_cost + 
                     pump_cost + filter_cost + installation_cost)
        
        st.metric("Total Initial Investment", f"₹{total_cost:,.0f}")
        
        # Annual maintenance
        maintenance_rate = st.slider("Annual Maintenance (%)", 2, 10, 5)
        annual_maintenance = total_cost * (maintenance_rate / 100)
        st.metric("Annual Maintenance", f"₹{annual_maintenance:,.0f}")
    
    with col2:
        st.markdown("### 💧 Savings & Benefits")
        
        # Water cost savings
        municipal_water_cost = st.slider("Municipal Water Cost (₹/1000L)", 20, 100, 40)
        
        annual_harvest = (site_data['rooftop_area'] * site_data['annual_rainfall'] * 
                         site_data['runoff_coefficient'] / 1000)
        
        annual_savings = (annual_harvest * municipal_water_cost) / 1000
        st.metric("Annual Water Cost Savings", f"₹{annual_savings:,.0f}")
        
        # Additional benefits
        groundwater_conservation = st.checkbox("Groundwater Conservation Benefit", value=True)
        flood_reduction = st.checkbox("Urban Flood Reduction", value=True)
        
        additional_benefits = 0
        if groundwater_conservation:
            additional_benefits += annual_savings * 0.2  # 20% additional value
        if flood_reduction:
            additional_benefits += 2000  # Fixed annual benefit
        
        st.metric("Additional Benefits", f"₹{additional_benefits:,.0f}")
        
        total_annual_benefits = annual_savings + additional_benefits
        st.metric("Total Annual Benefits", f"₹{total_annual_benefits:,.0f}")
    
    # Financial analysis
    st.markdown("### 📊 Financial Analysis")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        # Payback period
        net_annual_benefit = total_annual_benefits - annual_maintenance
        payback_period = total_cost / net_annual_benefit if net_annual_benefit > 0 else float('inf')
        st.metric("Payback Period", f"{payback_period:.1f} years")
    
    with col2:
        # ROI calculation
        roi = (net_annual_benefit / total_cost) * 100 if total_cost > 0 else 0
        st.metric("Return on Investment", f"{roi:.1f}%")
    
    with col3:
        # NPV calculation (simplified)
        discount_rate = 0.08  # 8% discount rate
        project_life = 20  # 20 years
        npv = calculate_npv(total_cost, net_annual_benefit, discount_rate, project_life)
        st.metric("Net Present Value (20yr)", f"₹{npv:,.0f}")
    
    # Cash flow analysis
    st.markdown("### 💹 20-Year Cash Flow Analysis")
    
    years = list(range(1, 21))
    cumulative_costs = [total_cost + (annual_maintenance * i) for i in years]
    cumulative_benefits = [total_annual_benefits * i for i in years]
    net_cash_flow = [b - c for b, c in zip(cumulative_benefits, cumulative_costs)]
    
    fig = go.Figure()
    
    fig.add_trace(go.Scatter(
        x=years,
        y=cumulative_costs,
        mode='lines',
        name='Cumulative Costs',
        line=dict(color='red')
    ))
    
    fig.add_trace(go.Scatter(
        x=years,
        y=cumulative_benefits,
        mode='lines',
        name='Cumulative Benefits',
        line=dict(color='green')
    ))
    
    fig.add_trace(go.Scatter(
        x=years,
        y=net_cash_flow,
        mode='lines',
        name='Net Cash Flow',
        line=dict(color='blue', dash='dash')
    ))
    
    fig.update_layout(
        title="20-Year Financial Projection",
        xaxis_title="Year",
        yaxis_title="Amount (₹)",
        height=400
    )
    
    st.plotly_chart(fig, use_container_width=True)
    
    # Investment recommendation
    st.markdown("### 🎯 Investment Recommendation")
    
    if roi > 15 and payback_period < 7:
        st.success("✅ **HIGHLY RECOMMENDED** - Excellent financial returns expected")
    elif roi > 8 and payback_period < 10:
        st.info("ℹ️ **RECOMMENDED** - Good investment with reasonable returns")
    else:
        st.warning("⚠️ **MARGINAL** - Consider optimizing system design or exploring incentives")

def show_implementation_guide():
    """Implementation guide and recommendations"""
    st.subheader("📋 Implementation Guide & Recommendations")
    
    # Implementation phases
    st.markdown("### 🚀 Implementation Phases")
    
    phases = [
        {
            "phase": "Phase 1: Planning & Design",
            "duration": "2-3 weeks",
            "activities": [
                "Detailed site survey and measurements",
                "System design and component selection", 
                "Permit applications and approvals",
                "Contractor selection and quotations"
            ]
        },
        {
            "phase": "Phase 2: Procurement",
            "duration": "1-2 weeks", 
            "activities": [
                "Purchase storage tanks and components",
                "Quality inspection of materials",
                "Delivery and site preparation"
            ]
        },
        {
            "phase": "Phase 3: Installation",
            "duration": "1-2 weeks",
            "activities": [
                "Tank installation and positioning",
                "Piping and filtration system setup",
                "Electrical connections and pump installation",
                "System testing and commissioning"
            ]
        },
        {
            "phase": "Phase 4: Monitoring",
            "duration": "Ongoing",
            "activities": [
                "Regular system monitoring and maintenance",
                "Water quality testing",
                "Performance optimization",
                "Annual system inspection"
            ]
        }
    ]
    
    for i, phase in enumerate(phases, 1):
        with st.expander(f"📅 {phase['phase']} ({phase['duration']})"):
            for activity in phase['activities']:
                st.write(f"• {activity}")
    
    # Technical specifications
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("### ⚙️ Technical Specifications")
        
        if 'site_data' in st.session_state:
            site_data = st.session_state.site_data
            
            specs = {
                "Collection Area": f"{site_data['rooftop_area']:.0f} m²",
                "Storage Capacity": f"{(site_data['potential_harvest'] * 0.1):.0f} L",
                "Pump Capacity": "0.5-1.0 HP",
                "Pipe Diameter": "100-150 mm (main), 50-75 mm (distribution)",
                "Filter Type": "Multi-stage (screen + sand + carbon)",
                "First Flush": f"{(site_data['rooftop_area'] * 1.5):.0f} L capacity"
            }
            
            for spec, value in specs.items():
                st.write(f"**{spec}:** {value}")
    
    with col2:
        st.markdown("### 🔧 Maintenance Schedule")
        
        maintenance_schedule = [
            {"Frequency": "Monthly", "Task": "Visual inspection of system components"},
            {"Frequency": "Quarterly", "Task": "Clean first flush diverter and filters"},
            {"Frequency": "Bi-annually", "Task": "Tank cleaning and disinfection"},
            {"Frequency": "Annually", "Task": "Pump servicing and pipe inspection"},
            {"Frequency": "As needed", "Task": "Replace worn components"}
        ]
        
        maintenance_df = pd.DataFrame(maintenance_schedule)
        st.table(maintenance_df)
    
    # Government incentives and policies
    st.markdown("### 🏛️ Government Incentives & Policies")
    
    with st.expander("💰 Available Incentives"):
        st.write("• **Central Government:** Tax deductions under Section 80C")
        st.write("• **State Subsidies:** Up to 50% subsidy on system cost")
        st.write("• **Municipal Rebates:** Property tax rebates for RWH systems")
        st.write("• **Bank Loans:** Preferential interest rates for green projects")
    
    with st.expander("📜 Regulatory Requirements"):
        st.write("• **Building Code Compliance:** As per NBC 2016")
        st.write("• **Water Quality Standards:** BIS 10500:2012")
        st.write("• **Safety Regulations:** Electrical and structural safety")
        st.write("• **Environmental Clearance:** For large commercial installations")
    
    # Best practices
    st.markdown("### 🌟 Best Practices & Tips")
    
    tips = [
        "🧹 **Regular Cleaning:** Keep gutters and roof surfaces clean for better water quality",
        "🔍 **Quality Monitoring:** Test water quality quarterly, especially after monsoon",
        "⚡ **Backup Power:** Install backup power for pump systems",
        "📊 **Usage Tracking:** Monitor water usage and system performance",
        "🌱 **Landscaping:** Use harvested water for garden irrigation first",
        "🔧 **Professional Maintenance:** Schedule annual professional inspections",
        "📚 **User Training:** Train all users on system operation and basic maintenance",
        "📱 **Smart Monitoring:** Consider IoT sensors for automated monitoring"
    ]
    
    for tip in tips:
        st.write(tip)
    
    # Contact and support
    st.markdown("### 📞 Support & Resources")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("**Technical Support:**")
        st.write("📧 Email: support@jalsaarthi.com")
        st.write("📱 Phone: +91-XXXX-XXXXX")
        st.write("🌐 Website: www.jalsaarthi.com")
    
    with col2:
        st.markdown("**Additional Resources:**")
        st.write("📚 [Implementation Manual](link)")
        st.write("🎥 [Video Tutorials](link)")
        st.write("👥 [Community Forum](link)")

# Utility functions
def calculate_runoff_coefficient(building_type, rooftop_area):
    """Calculate runoff coefficient based on building type and area"""
    coefficients = {
        "Residential House": 0.8,
        "Apartment Building": 0.85,
        "Commercial": 0.9,
        "Industrial": 0.85,
        "Institutional": 0.8
    }
    return coefficients.get(building_type, 0.8)

def calculate_suitability_score(rooftop_area, annual_rainfall, soil_type, drainage_condition):
    """Calculate site suitability score"""
    score = 0
    
    # Rooftop area score (0-30)
    if rooftop_area >= 200:
        score += 30
    elif rooftop_area >= 100:
        score += 25
    elif rooftop_area >= 50:
        score += 20
    else:
        score += 15
    
    # Rainfall score (0-30)
    if annual_rainfall >= 2000:
        score += 30
    elif annual_rainfall >= 1000:
        score += 25
    elif annual_rainfall >= 500:
        score += 20
    else:
        score += 10
    
    # Soil score (0-20)
    soil_scores = {"Sandy": 20, "Loam": 18, "Mixed": 15, "Clay": 12, "Rocky": 10}
    score += soil_scores.get(soil_type, 10)
    
    # Drainage score (0-20)
    drainage_scores = {"Good": 20, "Moderate": 15, "Poor": 10, "No drainage": 5}
    score += drainage_scores.get(drainage_condition, 5)
    
    return min(score, 100)

def calculate_daily_water_demand(occupants, building_type):
    """Calculate daily water demand"""
    per_person_demand = {
        "Residential House": 150,  # liters per person per day
        "Apartment Building": 135,
        "Commercial": 50,  # per occupant
        "Industrial": 100,
        "Institutional": 45
    }
    
    return occupants * per_person_demand.get(building_type, 150)

def get_historical_rainfall(lat, lon):
    """Get historical rainfall data (simulated)"""
    # In real implementation, this would connect to weather APIs
    # For now, return Mumbai average rainfall
    return 2500  # mm per year

def generate_monthly_rainfall(annual_rainfall):
    """Generate monthly rainfall distribution"""
    # Mumbai-like monsoon pattern
    monthly_distribution = {
        'Jan': 0.01, 'Feb': 0.01, 'Mar': 0.01, 'Apr': 0.01,
        'May': 0.02, 'Jun': 0.20, 'Jul': 0.30, 'Aug': 0.25,
        'Sep': 0.15, 'Oct': 0.03, 'Nov': 0.01, 'Dec': 0.01
    }
    
    return {month: annual_rainfall * factor for month, factor in monthly_distribution.items()}

def calculate_monthly_harvest(monthly_rainfall, site_data):
    """Calculate monthly harvest potential"""
    harvest = {}
    for month, rainfall in monthly_rainfall.items():
        monthly_harvest = (site_data['rooftop_area'] * rainfall * 
                          site_data['runoff_coefficient']) / 1000  # Convert to liters
        harvest[month] = monthly_harvest
    return harvest

def calculate_system_components(site_data, tank_size):
    """Calculate system components specifications"""
    components = {
        "Storage Tank": f"{tank_size:.0f} L (Polyethylene/Concrete)",
        "Guttering": f"{(site_data['rooftop_area'] * 0.1):.0f} m of 150mm PVC",
        "Downpipe": f"{(site_data['rooftop_area'] * 0.05):.0f} m of 100mm PVC",
        "First Flush Diverter": f"{(site_data['rooftop_area'] * 1.5):.0f} L capacity",
        "Pump": "0.5 HP centrifugal pump with pressure tank",
        "Filtration": "Multi-stage: Screen + Sand + Carbon filters",
        "Distribution": f"{(site_data['rooftop_area'] * 0.2):.0f} m of 25mm CPVC pipe"
    }
    
    return components

def calculate_npv(initial_cost, annual_benefit, discount_rate, years):
    """Calculate Net Present Value"""
    npv = -initial_cost
    for year in range(1, years + 1):
        npv += annual_benefit / ((1 + discount_rate) ** year)
    return npv

if __name__ == "__main__":
    show_page()