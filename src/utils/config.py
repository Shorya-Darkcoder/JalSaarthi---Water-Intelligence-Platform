"""Configuration settings for JalSaarthi Water Intelligence Platform"""

APP_CONFIG = {
    'app_name': 'JalSaarthi - Water Intelligence Platform',
    'version': '1.0.0',
    'description': 'Hackathon-ready solution for groundwater evaluation and rainwater harvesting',
    'contact_email': 'support@jalsaarthi.com',
    'website': 'www.jalsaarthi.com'
}

GROUNDWATER_CONFIG = {
    'critical_level_threshold': 20.0,  # meters
    'warning_level_threshold': 30.0,   # meters
    'prediction_days': 7,
    'data_refresh_interval': 3600,     # seconds
    'alert_recipients': ['admin@jalsaarthi.com'],
    'dwlr_api_endpoint': 'https://api.example.com/dwlr',
    'default_location': {
        'name': 'Mumbai, Maharashtra',
        'latitude': 19.0760,
        'longitude': 72.8777
    }
}

RAINWATER_CONFIG = {
    'default_runoff_coefficients': {
        'residential': 0.8,
        'commercial': 0.9,
        'industrial': 0.85,
        'institutional': 0.8
    },
    'water_demand_per_person': {
        'residential': 150,  # liters per day
        'commercial': 50,
        'industrial': 100,
        'institutional': 45
    },
    'cost_parameters': {
        'tank_cost_per_liter': 50,      # rupees
        'maintenance_rate': 0.05,       # 5% of total cost
        'discount_rate': 0.08,          # 8% for NPV calculation
        'project_life_years': 20
    },
    'quality_standards': {
        'ph_range': [6.5, 8.5],
        'tds_max': 500,                 # mg/L
        'turbidity_max': 5,             # NTU
        'coliform_max': 0               # CFU/100ml
    }
}

DATABASE_CONFIG = {
    'sqlite_db_path': 'data/jalsaarthi.db',
    'backup_interval': 86400,          # seconds (daily)
    'max_records_per_query': 10000
}

API_CONFIG = {
    'weather_api_key': 'your-api-key-here',
    'geocoding_api_key': 'your-api-key-here',
    'max_requests_per_hour': 1000,
    'timeout_seconds': 30
}

ALERT_CONFIG = {
    'email_smtp_server': 'smtp.gmail.com',
    'email_port': 587,
    'email_username': 'alerts@jalsaarthi.com',
    'sms_api_endpoint': 'https://api.sms-provider.com/send',
    'alert_cooldown_minutes': 60       # minimum time between similar alerts
}

EXPORT_CONFIG = {
    'max_export_records': 50000,
    'allowed_formats': ['csv', 'xlsx', 'pdf'],
    'report_templates_path': 'assets/templates'
}

# Regional configurations for different states/cities
REGIONAL_CONFIG = {
    'maharashtra': {
        'average_rainfall': 2500,       # mm per year
        'monsoon_months': ['Jun', 'Jul', 'Aug', 'Sep'],
        'water_table_avg_depth': 15,    # meters
        'soil_type_distribution': {
            'clay': 0.3,
            'sandy': 0.4,
            'loam': 0.2,
            'rocky': 0.1
        }
    },
    'rajasthan': {
        'average_rainfall': 400,
        'monsoon_months': ['Jul', 'Aug', 'Sep'],
        'water_table_avg_depth': 40,
        'soil_type_distribution': {
            'sandy': 0.6,
            'clay': 0.2,
            'rocky': 0.2
        }
    },
    'kerala': {
        'average_rainfall': 3000,
        'monsoon_months': ['Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov'],
        'water_table_avg_depth': 8,
        'soil_type_distribution': {
            'clay': 0.4,
            'loam': 0.4,
            'sandy': 0.2
        }
    }
}