# 🌊 JalSaarthi - Water Intelligence Platform

**Hackathon-ready Streamlit application addressing two critical water management challenges**

## 🎯 Problem Statements

### SIH-25068: Real-time Groundwater Evaluation from DWLR
- Monitor groundwater levels using Digital Water Level Recorder (DWLR) data
- Real-time analysis and prediction of groundwater trends
- Early warning system for critical water levels
- AI-powered insights for water resource management

### SIH-25065: On-spot Rooftop Rainwater Harvesting (RTRWH)
- Site assessment and feasibility analysis
- Rainwater harvesting potential calculations
- System design and component sizing
- Cost-benefit analysis and ROI calculations
- Implementation guidelines and best practices

## 🚀 Quick Start

### Prerequisites
- Python 3.8 or higher
- pip package manager

### Installation

1. **Clone the repository:**
```bash
git clone https://github.com/your-username/jalsaarthi-water-intelligence.git
cd jalsaarthi-water-intelligence
```

2. **Create virtual environment:**
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. **Install dependencies:**
```bash
pip install -r requirements.txt
```

4. **Run the application:**
```bash
streamlit run app.py
```

5. **Access the application:**
Open your browser and navigate to `http://localhost:8501`

## 📁 Project Structure

```
jalsaarthi-water-intelligence/
├── app.py                          # Main Streamlit application
├── requirements.txt                # Python dependencies
├── README.md                      # This file
├── .gitignore                     # Git ignore rules
├── src/                           # Source code
│   ├── __init__.py
│   ├── pages/                     # Streamlit pages
│   │   ├── __init__.py
│   │   ├── groundwater_evaluation.py    # DWLR analysis module
│   │   └── rainwater_harvesting.py      # RTRWH assessment module
│   ├── models/                    # Data models and algorithms
│   │   ├── __init__.py
│   │   ├── groundwater_model.py          # Groundwater analysis models
│   │   └── rainwater_model.py            # Rainwater calculation models
│   ├── utils/                     # Utility functions
│   │   ├── __init__.py
│   │   ├── config.py                     # Configuration settings
│   │   └── data_loader.py                # Data loading utilities
│   └── components/                # Reusable UI components
│       └── __init__.py
├── data/                          # Data storage
│   └── sample/                    # Sample datasets
├── config/                        # Configuration files
├── assets/                        # Static assets (images, etc.)
└── tests/                         # Test files
```

## 🌟 Features

### Groundwater Module (SIH-25068)
- **Real-time Data Processing**: Load and analyze DWLR data from multiple sources
- **Trend Analysis**: Identify groundwater level patterns and seasonal variations
- **Predictive Modeling**: Machine learning-based forecasting using Random Forest
- **Spatial Analysis**: Interactive maps showing monitoring station locations
- **Alert System**: Configurable warnings for critical water levels
- **Statistical Analysis**: Comprehensive data analysis and visualization
- **Anomaly Detection**: Identify unusual patterns in water level data
- **Export Capabilities**: Generate reports and export data

### Rainwater Harvesting Module (SIH-25065)
- **Site Assessment**: Comprehensive evaluation of harvesting feasibility
- **Potential Calculation**: Accurate rainwater harvest estimation
- **System Design**: Automated sizing of tanks, pumps, and filtration systems
- **Cost Analysis**: Detailed financial analysis with ROI calculations
- **Implementation Guide**: Step-by-step implementation roadmap
- **Quality Management**: Water quality standards and treatment recommendations
- **Regulatory Compliance**: Guidelines for permits and approvals

## 🔧 Technology Stack

### Core Technologies
- **Frontend**: Streamlit (Python web framework)
- **Backend**: Python 3.8+
- **Data Processing**: Pandas, NumPy
- **Machine Learning**: Scikit-learn, XGBoost
- **Visualization**: Plotly, Matplotlib, Seaborn
- **Maps**: Folium, Streamlit-Folium
- **Database**: SQLite (with SQLAlchemy ORM)

### Key Libraries
```python
streamlit==1.28.1           # Web framework
pandas==2.1.1               # Data manipulation
numpy==1.25.2               # Numerical computing
plotly==5.17.0              # Interactive visualizations
scikit-learn==1.3.0         # Machine learning
folium==0.14.0              # Interactive maps
streamlit-folium==0.15.0    # Folium integration
```

## 📊 Data Sources

### Groundwater Data (DWLR)
- **Format**: CSV, Excel (XLSX/XLS)
- **Required Columns**:
  - `timestamp`: Date and time of measurement
  - `water_level`: Water level in meters
  - `temperature`: Water temperature (optional)
  - `ph`: pH value (optional)
  - `conductivity`: Electrical conductivity (optional)

### Rainfall Data
- **Manual Entry**: Direct input of rainfall values
- **Historical Data**: Pre-loaded regional averages
- **API Integration**: Weather service integration (configurable)

## 🎮 Usage Guide

### Getting Started
1. **Launch Application**: Run `streamlit run app.py`
2. **Select Module**: Choose between Groundwater or Rainwater modules
3. **Input Data**: Upload files or use sample data
4. **Analyze Results**: Explore visualizations and insights
5. **Generate Reports**: Export analysis results

### Groundwater Module Usage
1. **Data Upload**: 
   - Upload DWLR CSV/Excel files
   - Or use built-in sample data
   - Or connect to real-time API feeds

2. **Analysis**:
   - View real-time metrics and trends
   - Generate 7-day predictions
   - Explore spatial distribution
   - Configure alert thresholds

3. **Insights**:
   - Statistical analysis
   - Anomaly detection
   - Water balance calculations
   - Export reports

### Rainwater Harvesting Usage
1. **Site Assessment**:
   - Enter location and building details
   - Specify rooftop dimensions
   - Input rainfall data
   - Assess soil and drainage conditions

2. **System Design**:
   - Calculate harvest potential
   - Design storage systems
   - Size pumps and filters
   - Plan distribution network

3. **Financial Analysis**:
   - Cost estimation
   - Benefit calculation
   - ROI analysis
   - Payback period

4. **Implementation**:
   - Phase-wise implementation plan
   - Technical specifications
   - Maintenance schedules
   - Regulatory requirements

## 🔧 Configuration

### Application Settings
Edit `src/utils/config.py` to customize:
- Alert thresholds and recipients
- Regional rainfall patterns
- Cost parameters
- API endpoints
- Database connections

### Environment Variables
Create a `.env` file for sensitive configurations:
```env
WEATHER_API_KEY=your_api_key_here
DATABASE_URL=your_database_url
SMTP_PASSWORD=your_email_password
```

## 🧪 Testing

### Run Tests
```bash
# Install test dependencies
pip install pytest pytest-cov

# Run all tests
pytest tests/

# Run with coverage
pytest tests/ --cov=src/
```

### Test Data
Sample test datasets are provided in `data/sample/` directory.

## 📈 Performance Optimization

### Data Processing
- **Chunking**: Large datasets processed in chunks
- **Caching**: Streamlit caching for expensive operations
- **Indexing**: Database indexing for faster queries

### UI/UX
- **Progressive Loading**: Lazy loading of heavy components
- **State Management**: Efficient session state handling
- **Responsive Design**: Mobile-friendly interface

## 🚀 Deployment

### Local Development
```bash
streamlit run app.py --server.port 8501
```

### Cloud Deployment

#### Streamlit Cloud
1. Push code to GitHub repository
2. Connect to Streamlit Cloud
3. Deploy with one click

#### Docker Deployment
```bash
# Build Docker image
docker build -t jalsaarthi .

# Run container
docker run -p 8501:8501 jalsaarthi
```

#### Heroku Deployment
```bash
# Install Heroku CLI
# Create Procfile: web: streamlit run app.py --server.port=$PORT
heroku create your-app-name
git push heroku main
```

## 🤝 Contributing

### Development Setup
1. Fork the repository
2. Create feature branch: `git checkout -b feature-name`
3. Make changes and test
4. Submit pull request

### Code Style
- Follow PEP 8 guidelines
- Use type hints where possible
- Add docstrings to functions
- Write unit tests for new features

### Contribution Areas
- 🐛 Bug fixes and improvements
- 📊 New visualization features
- 🤖 ML model enhancements
- 📱 UI/UX improvements
- 📚 Documentation updates
- 🧪 Test coverage improvements

## 📋 Roadmap

### Phase 1 (Current)
- ✅ Core groundwater analysis
- ✅ Rainwater harvesting calculations
- ✅ Basic UI and visualizations
- ✅ Sample data generation

### Phase 2 (Planned)
- 🔄 Real-time API integrations
- 🔄 Advanced ML models
- 🔄 Mobile app development
- 🔄 Multi-language support

### Phase 3 (Future)
- 📅 IoT sensor integration
- 📅 Blockchain for data integrity
- 📅 AI-powered recommendations
- 📅 Community features

## 🏆 Hackathon Readiness

### Presentation Points
- **Problem Significance**: Addresses critical water scarcity issues
- **Technical Innovation**: AI/ML integration for predictions
- **Practical Implementation**: Ready-to-deploy solution
- **Scalability**: Designed for national deployment
- **Impact Measurement**: Built-in analytics and reporting

### Demo Script
1. **Problem Introduction** (2 min)
2. **Solution Overview** (2 min)
3. **Live Demo - Groundwater Module** (4 min)
4. **Live Demo - Rainwater Module** (4 min)
5. **Impact and Scalability** (3 min)

## 📞 Support & Resources

### Technical Support
- 📧 **Email**: support@jalsaarthi.com
- 💬 **Discord**: [JalSaarthi Community](link)
- 📚 **Documentation**: [Wiki Pages](link)

### Learning Resources
- 🎥 [Video Tutorials](link)
- 📖 [API Documentation](link)
- 🧑‍🏫 [Training Materials](link)

### Community
- 👥 [GitHub Discussions](link)
- 🐦 [Twitter Updates](link)
- 📝 [Blog Posts](link)

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- **Indian Government**: Smart India Hackathon initiative
- **Water Research Organizations**: Domain expertise and data
- **Open Source Community**: Libraries and frameworks
- **Beta Testers**: Feedback and improvements

## 📊 Project Statistics

![GitHub Stars](https://img.shields.io/github/stars/username/jalsaarthi-water-intelligence)
![GitHub Forks](https://img.shields.io/github/forks/username/jalsaarthi-water-intelligence)
![GitHub Issues](https://img.shields.io/github/issues/username/jalsaarthi-water-intelligence)
![GitHub License](https://img.shields.io/github/license/username/jalsaarthi-water-intelligence)
![Python Version](https://img.shields.io/badge/python-3.8+-blue.svg)
![Streamlit](https://img.shields.io/badge/streamlit-1.28+-red.svg)

---

**Built with ❤️ for Smart India Hackathon 2025**

*JalSaarthi - Empowering Water Intelligence for Sustainable Future*