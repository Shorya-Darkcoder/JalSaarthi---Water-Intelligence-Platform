# WARP.md

This file provides guidance to WARP (warp.dev) when working with code in this repository.

## Development Commands

### Setup & Installation
```bash
# Create virtual environment (recommended)
python -m venv venv

# Activate virtual environment
# Windows PowerShell:
venv\Scripts\Activate.ps1
# Windows Command Prompt:
venv\Scripts\activate
# Linux/Mac:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# If you encounter version conflicts, try:
pip install -r requirements.txt --upgrade

# Or install without version constraints:
pip install streamlit pandas numpy plotly scikit-learn folium streamlit-folium
```

### Running the Application
```bash
# Run the main Streamlit application
streamlit run app.py

# Run with custom port
streamlit run app.py --server.port 8502

# Run with specific configuration
streamlit run app.py --server.headless true
```

### Testing
```bash
# Install test dependencies
pip install pytest pytest-cov

# Run all tests
pytest tests/

# Run tests with coverage report
pytest tests/ --cov=src/

# Run specific test file
pytest tests/test_groundwater_model.py

# Run tests in verbose mode
pytest tests/ -v
```

### Code Quality
```bash
# Format code with Black
black src/ app.py

# Lint with flake8
flake8 src/ app.py

# Check imports
python -m src.utils.config  # Test config loading
python -m src.models.groundwater_model  # Test model imports
```

### Data Operations
```bash
# Generate sample DWLR data for testing
python -c "from src.utils.data_loader import generate_sample_dwlr_data; generate_sample_dwlr_data().to_csv('data/sample_dwlr.csv')"

# Validate data format
python -c "from src.utils.data_loader import validate_dwlr_format; print(validate_dwlr_format('data/sample_dwlr.csv'))"
```

## Architecture Overview

### High-Level Structure
This is a Streamlit-based web application for water intelligence, addressing two Smart India Hackathon problem statements:
- **SIH-25068**: Real-time Groundwater Evaluation from DWLR (Digital Water Level Recorder)
- **SIH-25065**: On-spot Rooftop Rainwater Harvesting (RTRWH)

### Core Components

#### 1. Application Entry Point
- `app.py` - Main Streamlit application with navigation using `streamlit-option-menu`
- Implements page routing to different modules (Home, Groundwater, Rainwater, Analytics, Settings)

#### 2. Page Modules (`src/pages/`)
- **`groundwater_evaluation.py`**: DWLR data analysis, real-time monitoring, ML predictions, spatial analysis
- **`rainwater_harvesting.py`**: Site assessment, harvesting potential calculations, cost-benefit analysis, implementation guidance

#### 3. Analysis Models (`src/models/`)
- **`groundwater_model.py`**: 
  - `GroundwaterAnalyzer` class with Random Forest regression for predictions
  - Time series preprocessing with lag features and rolling statistics
  - Trend analysis and anomaly detection capabilities
- **`rainwater_model.py`**:
  - `RainwaterCalculator` class for harvest potential calculations
  - Storage system design algorithms
  - Filtration system recommendations and cost analysis

#### 4. Configuration System (`src/utils/config.py`)
Contains structured configuration dictionaries:
- `GROUNDWATER_CONFIG`: Thresholds, API endpoints, alert settings
- `RAINWATER_CONFIG`: Runoff coefficients, cost parameters, quality standards
- `REGIONAL_CONFIG`: State-specific rainfall, soil, and water table data

#### 5. Data Processing Pipeline
- Supports CSV/Excel file uploads for DWLR data
- Real-time API integration endpoints (configurable)
- Sample data generation for testing and demonstrations
- Data validation and preprocessing with pandas

### Key Design Patterns

#### Machine Learning Integration
- Scikit-learn Random Forest models for groundwater level prediction
- Feature engineering with time-based and lag features
- Model training with proper preprocessing and validation metrics

#### Streamlit Architecture
- Session state management for data persistence across interactions
- Tab-based UI organization for complex workflows
- Interactive visualizations using Plotly
- Geospatial components with Folium integration

#### Modular Configuration
- Environment-specific settings through config dictionaries
- Regional adaptability for different states/locations
- Extensible alert and notification systems

## Development Guidelines

### Working with Groundwater Module
- DWLR data must include `timestamp` and `water_level` columns
- Model training requires minimum 10 records for meaningful predictions
- Prediction confidence intervals are simplified (±2m) - consider enhancing for production
- Alert thresholds are configurable in `GROUNDWATER_CONFIG`

### Working with Rainwater Module
- Calculations follow standard rainwater harvesting formulas: Area × Rainfall × Runoff Coefficient
- Cost models are based on Indian market rates (₹ per liter capacity)
- Regional rainfall patterns are pre-configured for major states
- Filtration system design supports multiple quality requirements

### Data Handling Conventions
- All timestamps should be pandas datetime objects
- Water levels in meters, rainfall in millimeters
- Coordinates in decimal degrees (WGS84)
- Currency in Indian Rupees (₹)

### UI/UX Patterns
- Use `st.columns()` for side-by-side layouts
- Implement `st.expander()` for detailed information
- Apply consistent color scheme: `#2E86C1` (primary blue)
- Include loading states and error handling with appropriate Streamlit alerts

### Adding New Features
- Models should inherit patterns from existing analyzer classes
- New pages should follow the tab-based organization structure
- Configuration changes should be added to appropriate config dictionaries
- All new functionality should support both uploaded and sample data modes

### Deployment Considerations
- Application is designed for Streamlit Cloud deployment
- Environment variables should be managed through `.env` files (not tracked in git)
- API keys and sensitive data use placeholder values in config
- Assets directory supports logos and template files

### Performance Notes
- Large datasets are processed using pandas chunking
- Streamlit caching should be implemented for expensive operations
- Database operations use SQLite with SQLAlchemy ORM
- Model training is performed on-demand, not on every page load

## Troubleshooting

### Common Installation Issues

#### sqlite3 Error
If you see `ERROR: No matching distribution found for sqlite3`:
- **Solution**: sqlite3 is built into Python and doesn't need to be installed via pip
- This has been removed from requirements.txt

#### Version Conflicts
If you encounter dependency conflicts (especially with existing packages like numba, tensorflow, or other projects):

**Option 1: Create a fresh virtual environment (Recommended)**
```bash
# Deactivate current environment if active
deactivate

# Remove old environment
rm -rf venv  # or rmdir /s venv on Windows

# Create fresh environment
python -m venv venv
venv\Scripts\Activate.ps1  # Windows PowerShell
pip install --upgrade pip
pip install -r requirements.txt
```

**Option 2: Force reinstall with compatible versions**
```bash
# Uninstall conflicting packages first
pip uninstall numba tensorflow-intel jalpulse -y

# Then install requirements
pip install -r requirements.txt
```

**Option 3: Install minimal core packages**
```bash
pip install streamlit==1.25.0 pandas numpy==1.23.5 plotly scikit-learn folium streamlit-folium
```

#### Python Version Compatibility
- **Recommended**: Python 3.8 to 3.10
- Some packages may require specific Python versions
- Check your Python version: `python --version`

#### Windows-Specific Issues
```bash
# If virtual environment activation fails in PowerShell:
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser

# Then try activating again:
venv\Scripts\Activate.ps1
```
