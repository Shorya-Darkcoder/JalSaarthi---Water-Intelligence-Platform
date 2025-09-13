"""Data loading utilities for JalSaarthi platform"""

import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import logging

def load_dwlr_data(file_path=None):
    """Load DWLR data from file or generate sample data"""
    if file_path:
        try:
            if file_path.endswith('.csv'):
                return pd.read_csv(file_path)
            elif file_path.endswith(('.xlsx', '.xls')):
                return pd.read_excel(file_path)
        except Exception as e:
            logging.error(f"Error loading data: {str(e)}")
            return generate_sample_dwlr_data()
    else:
        return generate_sample_dwlr_data()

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