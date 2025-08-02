#!/usr/bin/env python3
"""
Test script for Crime Management System
Verifies that all components are working correctly.
"""

import os
import sys
import logging
from pathlib import Path

# Configure logging
logging.basicConfig(level=logging.INFO, format='%(levelname)s: %(message)s')
logger = logging.getLogger(__name__)

def test_imports():
    """Test if all required modules can be imported."""
    logger.info("Testing imports...")
    
    try:
        import pandas as pd
        import numpy as np
        import matplotlib.pyplot as plt
        import seaborn as sns
        import sklearn
        import joblib
        import flask
        import folium
        import plotly
        logger.info("✓ All required packages imported successfully")
        return True
    except ImportError as e:
        logger.error(f"✗ Import error: {e}")
        return False

def test_data_files():
    """Test if data files exist and are accessible."""
    logger.info("Testing data files...")
    
    data_file = Path('data/rasayani_crime_dataset/rasayani_crime_dataset_corrected.csv')
    if not data_file.exists():
        logger.error(f"✗ Data file not found: {data_file}")
        return False
    
    try:
        import pandas as pd
        df = pd.read_csv(data_file)
        logger.info(f"✓ Data file loaded successfully with {len(df)} rows")
        return True
    except Exception as e:
        logger.error(f"✗ Error loading data file: {e}")
        return False

def test_model_files():
    """Test if model files exist and are accessible."""
    logger.info("Testing model files...")
    
    model_file = Path('models/crime_type_rf.joblib')
    if not model_file.exists():
        logger.error(f"✗ Model file not found: {model_file}")
        return False
    
    try:
        import joblib
        model = joblib.load(model_file)
        logger.info("✓ Model loaded successfully")
        return True
    except Exception as e:
        logger.error(f"✗ Error loading model: {e}")
        return False

def test_app_components():
    """Test if Flask app components are accessible."""
    logger.info("Testing app components...")
    
    try:
        from app import app
        logger.info("✓ Flask app imported successfully")
        
        # Test if templates exist
        template_dir = Path('src/templates')
        required_templates = [
            'home.html', 'login.html', 'dashboard.html', 
            'predict.html', 'eda.html', 'hotspot.html',
            'analytics.html', 'ml_insights.html', 'add_fir.html',
            'fir_records.html', '404.html', '500.html'
        ]
        
        missing_templates = []
        for template in required_templates:
            if not (template_dir / template).exists():
                missing_templates.append(template)
        
        if missing_templates:
            logger.error(f"✗ Missing templates: {missing_templates}")
            return False
        
        logger.info("✓ All templates found")
        return True
        
    except Exception as e:
        logger.error(f"✗ Error testing app components: {e}")
        return False

def test_data_loading():
    """Test data loading functionality."""
    logger.info("Testing data loading...")
    
    try:
        from src.data_loader import load_data
        df = load_data()
        
        if df is not None:
            logger.info(f"✓ Data loaded successfully with {len(df)} rows and {len(df.columns)} columns")
            return True
        else:
            logger.error("✗ Data loading returned None")
            return False
            
    except Exception as e:
        logger.error(f"✗ Error in data loading: {e}")
        return False

def test_model_prediction():
    """Test model prediction functionality."""
    logger.info("Testing model prediction...")
    
    try:
        from models.model import predict_crime_type
        import joblib
        
        # Load model and data
        model = joblib.load('models/crime_type_rf.joblib')
        from src.data_loader import load_data
        df = load_data()
        
        if df is not None and len(df) > 0:
            # Test prediction with sample data
            sample_features = {
                'locality': df['locality'].iloc[0] if 'locality' in df.columns else 'Unknown',
                'hour': 12,
                'date': '2023-01-01'
            }
            
            prediction = predict_crime_type(model, sample_features, df)
            logger.info(f"✓ Model prediction successful: {prediction}")
            return True
        else:
            logger.error("✗ No data available for prediction test")
            return False
            
    except Exception as e:
        logger.error(f"✗ Error in model prediction: {e}")
        return False

def main():
    """Run all tests."""
    logger.info("=== Crime Management System Test Suite ===")
    
    tests = [
        ("Import Test", test_imports),
        ("Data Files Test", test_data_files),
        ("Model Files Test", test_model_files),
        ("App Components Test", test_app_components),
        ("Data Loading Test", test_data_loading),
        ("Model Prediction Test", test_model_prediction)
    ]
    
    passed = 0
    total = len(tests)
    
    for test_name, test_func in tests:
        logger.info(f"\n--- {test_name} ---")
        if test_func():
            passed += 1
            logger.info(f"✓ {test_name} PASSED")
        else:
            logger.error(f"✗ {test_name} FAILED")
    
    logger.info(f"\n=== Test Results ===")
    logger.info(f"Passed: {passed}/{total}")
    
    if passed == total:
        logger.info("🎉 All tests passed! The application is ready to run.")
        logger.info("Run 'python run.py' to start the application.")
        return True
    else:
        logger.error("❌ Some tests failed. Please check the errors above.")
        logger.info("Run 'python setup.py' to fix setup issues.")
        return False

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)