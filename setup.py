#!/usr/bin/env python3
"""
Setup script for Crime Management System
Initializes the project and ensures all components are properly configured.
"""

import os
import sys
import subprocess
import logging
from pathlib import Path

# Configure logging
logging.basicConfig(level=logging.INFO, format='%(levelname)s: %(message)s')
logger = logging.getLogger(__name__)

def create_directories():
    """Create necessary directories if they don't exist."""
    directories = [
        'static/images',
        'static/css',
        'static/js',
        'data/rasayani_crime_dataset',
        'models',
        'logs'
    ]
    
    for directory in directories:
        Path(directory).mkdir(parents=True, exist_ok=True)
        logger.info(f"Created directory: {directory}")

def install_dependencies():
    """Install required Python packages."""
    try:
        logger.info("Installing dependencies...")
        subprocess.check_call([sys.executable, '-m', 'pip', 'install', '-r', 'requirements.txt'])
        logger.info("Dependencies installed successfully!")
    except subprocess.CalledProcessError as e:
        logger.error(f"Failed to install dependencies: {e}")
        logger.info("Trying to create virtual environment...")
        try:
            # Create virtual environment
            subprocess.check_call([sys.executable, '-m', 'venv', 'venv'])
            logger.info("Virtual environment created successfully!")
            
            # Install dependencies in virtual environment
            if os.name == 'nt':  # Windows
                pip_path = os.path.join('venv', 'Scripts', 'pip')
            else:  # Unix/Linux
                pip_path = os.path.join('venv', 'bin', 'pip')
            
            subprocess.check_call([pip_path, 'install', '-r', 'requirements.txt'])
            logger.info("Dependencies installed in virtual environment!")
        except subprocess.CalledProcessError as venv_error:
            logger.error(f"Failed to create virtual environment: {venv_error}")
            return False
    return True

def check_data_files():
    """Check if data files exist and are accessible."""
    data_file = Path('data/rasayani_crime_dataset/rasayani_crime_dataset_corrected.csv')
    if not data_file.exists():
        logger.error(f"Data file not found: {data_file}")
        return False
    logger.info("Data files found and accessible")
    return True

def train_models():
    """Train the machine learning models if they don't exist."""
    model_file = Path('models/crime_type_rf.joblib')
    if not model_file.exists():
        logger.info("Training machine learning models...")
        try:
            from src.model import train_crime_type_model
            from src.data_loader import load_data
            
            # Load data
            df = load_data()
            if df is not None:
                # Train model
                model, X_test, y_test = train_crime_type_model(
                    df, 
                    model_type='rf', 
                    save_path='models/crime_type_rf.joblib'
                )
                logger.info("Models trained and saved successfully!")
            else:
                logger.error("Failed to load data for model training")
                return False
        except Exception as e:
            logger.error(f"Failed to train models: {e}")
            return False
    else:
        logger.info("Models already exist, skipping training")
    return True

def create_config_file():
    """Create a configuration file for the application."""
    config_content = """# Crime Management System Configuration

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
"""
    
    with open('config.py', 'w') as f:
        f.write(config_content)
    logger.info("Configuration file created: config.py")

def main():
    """Main setup function."""
    logger.info("Starting Crime Management System setup...")
    
    # Create directories
    create_directories()
    
    # Install dependencies
    if not install_dependencies():
        logger.error("Setup failed: Could not install dependencies")
        return False
    
    # Check data files
    if not check_data_files():
        logger.error("Setup failed: Data files not found")
        return False
    
    # Train models
    if not train_models():
        logger.error("Setup failed: Could not train models")
        return False
    
    # Create config file
    create_config_file()
    
    logger.info("Setup completed successfully!")
    logger.info("You can now run the application with: python app.py")
    return True

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)