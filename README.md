# Crime Management System

A comprehensive web-based crime data analysis, prediction, and management system using the Rasayani dataset. This project provides a complete solution for law enforcement agencies to analyze crime patterns, predict potential incidents, and manage crime records efficiently.

## 🚀 Features

### Core Functionality
- **Data Analysis**: Comprehensive exploratory data analysis with interactive visualizations
- **Crime Prediction**: Machine learning-based crime type prediction using Random Forest
- **Hotspot Detection**: Geographic clustering to identify crime hotspots
- **FIR Management**: Complete FIR (First Information Report) management system
- **Analytics Dashboard**: Real-time crime statistics and trends
- **User Authentication**: Secure login system for authorized personnel

### Technical Features
- **Web Interface**: Modern, responsive Flask web application
- **Data Visualization**: Interactive charts and maps using Plotly and Folium
- **Machine Learning**: Predictive models with model performance insights
- **Real-time Updates**: Dynamic data loading and processing
- **Error Handling**: Comprehensive error handling and logging

## 📁 Project Structure

```
crime-management-system/
│
├── app.py                 # Main Flask application
├── run.py                 # Application runner script
├── setup.py               # Project setup script
├── main.py                # CLI entry point
├── requirements.txt       # Python dependencies
├── README.md             # Project documentation
│
├── data/
│ └── rasayani_crime_dataset/
│     └── rasayani_crime_dataset_corrected.csv
│
├── src/
│ ├── data_loader.py      # Data loading and preprocessing
│ ├── eda.py              # Exploratory data analysis
│ ├── model.py            # Machine learning models
│ ├── dashboard.py        # CLI dashboard
│ ├── utils.py            # Utility functions
│ └── templates/          # HTML templates
│     ├── home.html
│     ├── login.html
│     ├── dashboard.html
│     ├── predict.html
│     ├── eda.html
│     ├── hotspot.html
│     ├── analytics.html
│     ├── ml_insights.html
│     ├── add_fir.html
│     ├── fir_records.html
│     ├── 404.html
│     └── 500.html
│
├── models/
│ ├── crime_type_rf.joblib  # Trained Random Forest model
│ └── model.py              # Model prediction functions
│
├── static/
│ ├── images/              # Generated charts and images
│ ├── css/                 # Custom stylesheets
│ └── js/                  # JavaScript files
│
└── logs/                  # Application logs
```

## 🛠️ Installation & Setup

### Prerequisites
- Python 3.8 or higher
- pip (Python package installer)

### Quick Start

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd crime-management-system
   ```

2. **Run the setup script**
   ```bash
   python setup.py
   ```
   This will:
   - Install all required dependencies
   - Create necessary directories
   - Train the machine learning models
   - Set up configuration files

3. **Start the application**
   ```bash
   python run.py
   ```
   Or alternatively:
   ```bash
   python app.py
   ```

4. **Access the application**
   - Open your browser and go to: `http://localhost:5000`
   - Default login credentials:
     - Username: `rasayani`
     - Password: `rasayani123`

## 📊 Usage Guide

### Dashboard
The main dashboard provides an overview of:
- Total crime count
- Top crime types with visualizations
- Quick navigation to all features

### Crime Prediction
1. Navigate to the "Predict" section
2. Select location, date, and time
3. Get instant crime type predictions based on historical data

### Exploratory Data Analysis (EDA)
- Interactive visualizations of crime patterns
- Time-based analysis (hourly, daily, monthly trends)
- Geographic distribution analysis
- Victim demographics analysis

### Hotspot Detection
- Geographic clustering of crime incidents
- Interactive map visualization
- Risk assessment for different areas

### FIR Management
- Add new FIR records
- View and search existing FIRs
- Export data for reporting

### Analytics
- Comprehensive crime statistics
- Trend analysis
- Performance metrics

### ML Insights
- Model performance metrics
- Feature importance analysis
- Confusion matrix visualization
- ROC curve analysis

## 🔧 Configuration

The application can be configured through the `config.py` file (created by setup.py):

```python
# Flask Configuration
SECRET_KEY = 'your-secret-key-change-this-in-production'
DEBUG = True
HOST = '0.0.0.0'
PORT = 5000

# Data Configuration
DATA_PATH = 'data/rasayani_crime_dataset/rasayani_crime_dataset_corrected.csv'

# Model Configuration
MODEL_PATH = 'models/crime_type_rf.joblib'

# Logging Configuration
LOG_LEVEL = 'INFO'
LOG_FILE = 'logs/app.log'
```

## 🤖 Machine Learning Models

### Crime Type Prediction
- **Algorithm**: Random Forest Classifier
- **Features**: Location, time, victim demographics, weapon used
- **Performance**: Accuracy metrics and detailed classification reports
- **Model File**: `models/crime_type_rf.joblib`

### Hotspot Detection
- **Algorithm**: K-Means Clustering
- **Features**: Geographic coordinates (latitude/longitude)
- **Output**: Crime clusters and risk zones

## 📈 Data Analysis Features

### Visualizations
- Bar charts for crime type distribution
- Time series plots for temporal trends
- Geographic maps for spatial analysis
- Heatmaps for hotspot visualization
- Pie charts for demographic analysis

### Statistical Analysis
- Descriptive statistics
- Correlation analysis
- Trend detection
- Anomaly identification

## 🔒 Security Features

- Session-based authentication
- Input validation and sanitization
- Error handling and logging
- Secure file handling

## 📝 Logging

The application maintains comprehensive logs in the `logs/` directory:
- Application logs: `logs/app.log`
- Error tracking and debugging information
- User activity monitoring

## 🚀 Deployment

### Development
```bash
python run.py
```

### Production
For production deployment, consider:
1. Using a production WSGI server (Gunicorn, uWSGI)
2. Setting up a reverse proxy (Nginx)
3. Using environment variables for sensitive configuration
4. Implementing proper SSL/TLS certificates

Example production setup:
```bash
pip install gunicorn
gunicorn -w 4 -b 0.0.0.0:5000 app:app
```

## 🐛 Troubleshooting

### Common Issues

1. **Missing dependencies**
   ```bash
   pip install -r requirements.txt
   ```

2. **Model not found**
   ```bash
   python setup.py
   ```

3. **Data file not found**
   - Ensure the CSV file exists in `data/rasayani_crime_dataset/`
   - Check file permissions

4. **Port already in use**
   - Change the port in `config.py`
   - Or kill the process using the port

### Logs
Check the logs for detailed error information:
```bash
tail -f logs/app.log
```

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 📞 Support

For support and questions:
- Check the logs in `logs/app.log`
- Review the documentation
- Create an issue in the repository

## 🔄 Updates

To update the project:
1. Pull the latest changes
2. Run `python setup.py` to update dependencies
3. Restart the application

---

**Note**: This is a demonstration project. For production use, ensure proper security measures, data validation, and compliance with local regulations.


