#!/usr/bin/env python3
"""
Run script for Crime Management System
Handles the complete startup process and ensures all components are ready.
"""

import os
import sys
import logging
import subprocess
from pathlib import Path

# Configure logging
logging.basicConfig(level=logging.INFO, format='%(levelname)s: %(message)s')
logger = logging.getLogger(__name__)

def check_setup():
    """Check if the project is properly set up."""
    required_files = [
        'app.py',
        'requirements.txt',
        'data/rasayani_crime_dataset/rasayani_crime_dataset_corrected.csv',
        'models/crime_type_rf.joblib'
    ]
    
    missing_files = []
    for file_path in required_files:
        if not Path(file_path).exists():
            missing_files.append(file_path)
    
    if missing_files:
        logger.error("Missing required files:")
        for file in missing_files:
            logger.error(f"  - {file}")
        return False
    
    logger.info("All required files found")
    return True

def install_dependencies():
    """Install dependencies if needed."""
    try:
        logger.info("Checking dependencies...")
        subprocess.check_call([sys.executable, '-m', 'pip', 'install', '-r', 'requirements.txt'])
        logger.info("Dependencies are up to date")
        return True
    except subprocess.CalledProcessError as e:
        logger.error(f"Failed to install dependencies: {e}")
        return False

def run_application():
    """Start the Flask application."""
    try:
        logger.info("Starting Crime Management System...")
        logger.info("Access the application at: http://localhost:5000")
        logger.info("Default credentials: username=rasayani, password=rasayani123")
        logger.info("Press Ctrl+C to stop the application")
        
        # Set environment variables
        os.environ['FLASK_APP'] = 'app.py'
        os.environ['FLASK_ENV'] = 'development'
        
        # Check if virtual environment exists
        if os.path.exists('venv'):
            if os.name == 'nt':  # Windows
                python_path = os.path.join('venv', 'Scripts', 'python')
            else:  # Unix/Linux
                python_path = os.path.join('venv', 'bin', 'python')
            
            if os.path.exists(python_path):
                logger.info("Using virtual environment...")
                subprocess.run([python_path, 'app.py'])
            else:
                logger.warning("Virtual environment not found, using system Python...")
                subprocess.run([sys.executable, 'app.py'])
        else:
            logger.warning("Virtual environment not found, using system Python...")
            subprocess.run([sys.executable, 'app.py'])
        
    except KeyboardInterrupt:
        logger.info("Application stopped by user")
    except Exception as e:
        logger.error(f"Failed to start application: {e}")
        return False
    
    return True

def main():
    """Main function to run the application."""
    logger.info("=== Crime Management System ===")
    
    # Check if setup is complete
    if not check_setup():
        logger.error("Project setup incomplete. Please run: python setup.py")
        return False
    
    # Install dependencies
    if not install_dependencies():
        logger.error("Failed to install dependencies")
        return False
    
    # Run the application
    return run_application()

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)