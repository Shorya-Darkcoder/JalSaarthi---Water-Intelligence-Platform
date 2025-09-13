"""Groundwater analysis and prediction models for DWLR data"""

import pandas as pd
import numpy as np
from sklearn.ensemble import RandomForestRegressor
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import mean_absolute_error, r2_score
from datetime import datetime, timedelta
import logging

class GroundwaterAnalyzer:
    """Main class for groundwater data analysis and predictions"""
    
    def __init__(self):
        self.model = RandomForestRegressor(n_estimators=100, random_state=42)
        self.scaler = StandardScaler()
        self.is_trained = False
        self.feature_columns = []
        
    def preprocess_data(self, df):
        """Preprocess DWLR data for analysis"""
        try:
            # Ensure timestamp column exists and is datetime
            if 'timestamp' in df.columns:
                df['timestamp'] = pd.to_datetime(df['timestamp'])
            else:
                # Create timestamp if not exists
                df['timestamp'] = pd.date_range(start='2024-01-01', periods=len(df), freq='H')
            
            # Sort by timestamp
            df = df.sort_values('timestamp')
            
            # Create time-based features
            df['hour'] = df['timestamp'].dt.hour
            df['day'] = df['timestamp'].dt.day
            df['month'] = df['timestamp'].dt.month
            df['day_of_year'] = df['timestamp'].dt.dayofyear
            df['weekday'] = df['timestamp'].dt.weekday
            
            # Create lag features for water level
            if 'water_level' in df.columns:
                df['water_level_lag1'] = df['water_level'].shift(1)
                df['water_level_lag24'] = df['water_level'].shift(24)  # 24 hours ago
                df['water_level_lag168'] = df['water_level'].shift(168)  # 1 week ago
                
                # Rolling statistics
                df['water_level_ma7'] = df['water_level'].rolling(window=7).mean()
                df['water_level_ma30'] = df['water_level'].rolling(window=30).mean()
                df['water_level_std7'] = df['water_level'].rolling(window=7).std()
            
            # Fill missing values
            df = df.fillna(method='forward').fillna(method='backward')
            
            return df
            
        except Exception as e:
            logging.error(f"Error in data preprocessing: {str(e)}")
            return df
    
    def train_model(self, df):
        """Train the groundwater prediction model"""
        try:
            # Preprocess data
            df_processed = self.preprocess_data(df)
            
            if 'water_level' not in df_processed.columns:
                raise ValueError("Water level column not found in data")
            
            # Define features (excluding target and timestamp)
            exclude_cols = ['timestamp', 'water_level']
            feature_cols = [col for col in df_processed.columns if col not in exclude_cols]
            
            # Remove rows with NaN values
            df_clean = df_processed.dropna()
            
            if len(df_clean) < 10:
                raise ValueError("Insufficient data for training (need at least 10 records)")
            
            X = df_clean[feature_cols]
            y = df_clean['water_level']
            
            # Scale features
            X_scaled = self.scaler.fit_transform(X)
            
            # Train model
            self.model.fit(X_scaled, y)
            self.feature_columns = feature_cols
            self.is_trained = True
            
            # Calculate training metrics
            y_pred = self.model.predict(X_scaled)
            mae = mean_absolute_error(y, y_pred)
            r2 = r2_score(y, y_pred)
            
            return {
                'mae': mae,
                'r2_score': r2,
                'feature_importance': dict(zip(feature_cols, self.model.feature_importances_))
            }
            
        except Exception as e:
            logging.error(f"Error in model training: {str(e)}")
            return None
    
    def predict(self, df, days_ahead=7):
        """Generate predictions for future groundwater levels"""
        try:
            if not self.is_trained:
                raise ValueError("Model not trained. Call train_model() first.")
            
            # Preprocess input data
            df_processed = self.preprocess_data(df)
            
            predictions = []
            current_df = df_processed.copy()
            
            # Generate predictions for each day
            for day in range(days_ahead):
                # Get the last row for prediction
                last_row = current_df.iloc[-1:].copy()
                
                # Update time features for next day
                next_timestamp = last_row['timestamp'].iloc[0] + timedelta(days=1)
                last_row['timestamp'] = next_timestamp
                last_row['hour'] = next_timestamp.hour
                last_row['day'] = next_timestamp.day
                last_row['month'] = next_timestamp.month
                last_row['day_of_year'] = next_timestamp.timetuple().tm_yday
                last_row['weekday'] = next_timestamp.weekday()
                
                # Prepare features for prediction
                X_pred = last_row[self.feature_columns]
                X_pred_scaled = self.scaler.transform(X_pred)
                
                # Make prediction
                pred_level = self.model.predict(X_pred_scaled)[0]
                
                # Store prediction
                predictions.append({
                    'timestamp': next_timestamp,
                    'predicted_level': pred_level,
                    'confidence_lower': pred_level - 2.0,  # Simple confidence interval
                    'confidence_upper': pred_level + 2.0
                })
                
                # Update dataframe with prediction for next iteration
                last_row['water_level'] = pred_level
                current_df = pd.concat([current_df, last_row], ignore_index=True)
                current_df = self.preprocess_data(current_df)  # Recompute features
            
            return pd.DataFrame(predictions)
            
        except Exception as e:
            logging.error(f"Error in prediction: {str(e)}")
            return None
    
    def analyze_trends(self, df):
        """Analyze groundwater level trends"""
        try:
            if 'water_level' not in df.columns or 'timestamp' not in df.columns:
                raise ValueError("Required columns (water_level, timestamp) not found")
            
            df['timestamp'] = pd.to_datetime(df['timestamp'])
            df = df.sort_values('timestamp')
            
            # Calculate trend slope
            x = np.arange(len(df))
            y = df['water_level'].values
            slope, intercept = np.polyfit(x, y, 1)
            
            # Seasonal analysis (monthly averages)
            df['month'] = df['timestamp'].dt.month
            monthly_avg = df.groupby('month')['water_level'].mean()
            
            # Identify critical periods
            critical_threshold = 20.0  # meters
            critical_periods = df[df['water_level'] < critical_threshold]
            
            # Calculate volatility
            volatility = df['water_level'].std()
            
            # Recent trend (last 30 days)
            recent_df = df.tail(min(30, len(df)))
            if len(recent_df) > 1:
                recent_x = np.arange(len(recent_df))
                recent_y = recent_df['water_level'].values
                recent_slope, _ = np.polyfit(recent_x, recent_y, 1)
            else:
                recent_slope = 0
            
            return {
                'overall_trend_slope': slope,
                'recent_trend_slope': recent_slope,
                'volatility': volatility,
                'monthly_averages': monthly_avg.to_dict(),
                'critical_periods_count': len(critical_periods),
                'current_level': df['water_level'].iloc[-1] if not df.empty else 0,
                'min_level': df['water_level'].min(),
                'max_level': df['water_level'].max(),
                'avg_level': df['water_level'].mean()
            }
            
        except Exception as e:
            logging.error(f"Error in trend analysis: {str(e)}")
            return None
    
    def detect_anomalies(self, df, threshold_std=2):
        """Detect anomalies in groundwater data"""
        try:
            if 'water_level' not in df.columns:
                raise ValueError("Water level column not found")
            
            # Calculate rolling statistics
            df['rolling_mean'] = df['water_level'].rolling(window=24, center=True).mean()
            df['rolling_std'] = df['water_level'].rolling(window=24, center=True).std()
            
            # Identify anomalies based on standard deviation
            df['anomaly'] = abs(df['water_level'] - df['rolling_mean']) > (threshold_std * df['rolling_std'])
            
            # Get anomaly periods
            anomalies = df[df['anomaly'] == True].copy()
            
            return {
                'anomaly_count': len(anomalies),
                'anomaly_percentage': (len(anomalies) / len(df)) * 100,
                'anomaly_data': anomalies[['timestamp', 'water_level']].to_dict('records') if not anomalies.empty else []
            }
            
        except Exception as e:
            logging.error(f"Error in anomaly detection: {str(e)}")
            return None
    
    def generate_alerts(self, current_level, predictions=None):
        """Generate alerts based on water levels and predictions"""
        alerts = []
        
        # Current level alerts
        if current_level < 15:
            alerts.append({
                'level': 'CRITICAL',
                'message': f'Water level critically low: {current_level:.2f}m',
                'timestamp': datetime.now(),
                'priority': 1
            })
        elif current_level < 25:
            alerts.append({
                'level': 'WARNING',
                'message': f'Water level below normal: {current_level:.2f}m',
                'timestamp': datetime.now(),
                'priority': 2
            })
        
        # Prediction-based alerts
        if predictions is not None and not predictions.empty:
            min_predicted = predictions['predicted_level'].min()
            if min_predicted < 20:
                alerts.append({
                    'level': 'WARNING',
                    'message': f'Predicted critical level in coming days: {min_predicted:.2f}m',
                    'timestamp': datetime.now(),
                    'priority': 2
                })
        
        return alerts
    
    def calculate_water_balance(self, df, recharge_rate=0, extraction_rate=0):
        """Calculate water balance for the aquifer"""
        try:
            if 'water_level' not in df.columns:
                return None
            
            # Estimate storage change
            initial_level = df['water_level'].iloc[0]
            final_level = df['water_level'].iloc[-1]
            level_change = final_level - initial_level
            
            # Simple water balance calculation
            balance = {
                'initial_level': initial_level,
                'final_level': final_level,
                'level_change': level_change,
                'trend': 'declining' if level_change < 0 else 'rising',
                'estimated_recharge': recharge_rate,
                'estimated_extraction': extraction_rate,
                'net_change': recharge_rate - extraction_rate
            }
            
            return balance
            
        except Exception as e:
            logging.error(f"Error in water balance calculation: {str(e)}")
            return None

class DWLRDataProcessor:
    """Class for processing Digital Water Level Recorder data"""
    
    @staticmethod
    def load_dwlr_file(file_path):
        """Load DWLR data from file"""
        try:
            if file_path.endswith('.csv'):
                df = pd.read_csv(file_path)
            elif file_path.endswith(('.xlsx', '.xls')):
                df = pd.read_excel(file_path)
            else:
                raise ValueError("Unsupported file format")
            
            return df
            
        except Exception as e:
            logging.error(f"Error loading DWLR file: {str(e)}")
            return None
    
    @staticmethod
    def validate_dwlr_data(df):
        """Validate DWLR data format and quality"""
        issues = []
        
        # Check required columns
        required_cols = ['timestamp', 'water_level']
        missing_cols = [col for col in required_cols if col not in df.columns]
        if missing_cols:
            issues.append(f"Missing required columns: {missing_cols}")
        
        # Check data types
        if 'timestamp' in df.columns:
            try:
                pd.to_datetime(df['timestamp'])
            except:
                issues.append("Timestamp column contains invalid datetime values")
        
        if 'water_level' in df.columns:
            if not pd.api.types.is_numeric_dtype(df['water_level']):
                issues.append("Water level column contains non-numeric values")
        
        # Check for missing values
        if df.isnull().any().any():
            null_counts = df.isnull().sum()
            issues.append(f"Missing values found: {null_counts.to_dict()}")
        
        # Check data range
        if 'water_level' in df.columns:
            wl_values = pd.to_numeric(df['water_level'], errors='coerce')
            if wl_values.min() < 0 or wl_values.max() > 200:
                issues.append("Water level values outside reasonable range (0-200m)")
        
        return {
            'is_valid': len(issues) == 0,
            'issues': issues,
            'record_count': len(df),
            'date_range': f"{df['timestamp'].min()} to {df['timestamp'].max()}" if 'timestamp' in df.columns else None
        }
    
    @staticmethod
    def clean_dwlr_data(df):
        """Clean and standardize DWLR data"""
        try:
            df_clean = df.copy()
            
            # Convert timestamp
            if 'timestamp' in df_clean.columns:
                df_clean['timestamp'] = pd.to_datetime(df_clean['timestamp'])
            
            # Convert water level to numeric
            if 'water_level' in df_clean.columns:
                df_clean['water_level'] = pd.to_numeric(df_clean['water_level'], errors='coerce')
            
            # Remove duplicates
            df_clean = df_clean.drop_duplicates(subset=['timestamp'])
            
            # Sort by timestamp
            df_clean = df_clean.sort_values('timestamp')
            
            # Handle outliers (values beyond 3 standard deviations)
            if 'water_level' in df_clean.columns:
                mean_wl = df_clean['water_level'].mean()
                std_wl = df_clean['water_level'].std()
                lower_bound = mean_wl - 3 * std_wl
                upper_bound = mean_wl + 3 * std_wl
                
                df_clean = df_clean[
                    (df_clean['water_level'] >= lower_bound) & 
                    (df_clean['water_level'] <= upper_bound)
                ]
            
            # Fill small gaps in data
            df_clean = df_clean.interpolate(method='linear', limit=5)
            
            return df_clean
            
        except Exception as e:
            logging.error(f"Error cleaning DWLR data: {str(e)}")
            return df