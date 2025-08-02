#!/usr/bin/env python3
"""
Deployment script for Crime Management System
Handles production deployment with proper configuration.
"""

import os
import sys
import subprocess
import logging
from pathlib import Path

# Configure logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

def check_production_requirements():
    """Check if production requirements are met."""
    logger.info("Checking production requirements...")
    
    # Check if running in production environment
    if os.getenv('FLASK_ENV') != 'production':
        logger.warning("Not in production environment. Set FLASK_ENV=production")
    
    # Check if secret key is set
    if os.getenv('SECRET_KEY') is None:
        logger.warning("SECRET_KEY not set. Using default (not recommended for production)")
    
    return True

def install_production_dependencies():
    """Install production dependencies."""
    logger.info("Installing production dependencies...")
    
    production_deps = [
        'gunicorn',
        'gevent',
        'psutil'
    ]
    
    try:
        for dep in production_deps:
            subprocess.check_call([sys.executable, '-m', 'pip', 'install', dep])
        logger.info("✓ Production dependencies installed")
        return True
    except subprocess.CalledProcessError as e:
        logger.error(f"✗ Failed to install production dependencies: {e}")
        return False

def create_gunicorn_config():
    """Create Gunicorn configuration file."""
    logger.info("Creating Gunicorn configuration...")
    
    config_content = """# Gunicorn configuration for Crime Management System

# Server socket
bind = "0.0.0.0:5000"
backlog = 2048

# Worker processes
workers = 4
worker_class = "gevent"
worker_connections = 1000
max_requests = 1000
max_requests_jitter = 50

# Logging
accesslog = "logs/gunicorn_access.log"
errorlog = "logs/gunicorn_error.log"
loglevel = "info"
access_log_format = '%(h)s %(l)s %(u)s %(t)s "%(r)s" %(s)s %(b)s "%(f)s" "%(a)s"'

# Process naming
proc_name = "crime_management_system"

# Server mechanics
daemon = False
pidfile = "logs/gunicorn.pid"
user = None
group = None
tmp_upload_dir = None

# SSL (uncomment for HTTPS)
# keyfile = "path/to/keyfile"
# certfile = "path/to/certfile"

# Security
limit_request_line = 4094
limit_request_fields = 100
limit_request_field_size = 8190
"""
    
    with open('gunicorn.conf.py', 'w') as f:
        f.write(config_content)
    
    logger.info("✓ Gunicorn configuration created")

def create_systemd_service():
    """Create systemd service file for auto-start."""
    logger.info("Creating systemd service file...")
    
    service_content = """[Unit]
Description=Crime Management System
After=network.target

[Service]
Type=notify
User=www-data
Group=www-data
WorkingDirectory=/path/to/crime-management-system
Environment="PATH=/path/to/crime-management-system/venv/bin"
ExecStart=/path/to/crime-management-system/venv/bin/gunicorn --config gunicorn.conf.py app:app
ExecReload=/bin/kill -s HUP $MAINPID
KillMode=mixed
TimeoutStopSec=5
PrivateTmp=true

[Install]
WantedBy=multi-user.target
"""
    
    with open('crime-management-system.service', 'w') as f:
        f.write(service_content)
    
    logger.info("✓ Systemd service file created")
    logger.info("Note: Update paths in crime-management-system.service before using")

def create_nginx_config():
    """Create Nginx configuration for reverse proxy."""
    logger.info("Creating Nginx configuration...")
    
    nginx_config = """server {
    listen 80;
    server_name your-domain.com;  # Change this to your domain

    # Redirect HTTP to HTTPS (uncomment for HTTPS)
    # return 301 https://$server_name$request_uri;
    
    location / {
        proxy_pass http://127.0.0.1:5000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
    }
    
    location /static {
        alias /path/to/crime-management-system/static;
        expires 30d;
        add_header Cache-Control "public, immutable";
    }
    
    # Security headers
    add_header X-Frame-Options "SAMEORIGIN" always;
    add_header X-XSS-Protection "1; mode=block" always;
    add_header X-Content-Type-Options "nosniff" always;
    add_header Referrer-Policy "no-referrer-when-downgrade" always;
    add_header Content-Security-Policy "default-src 'self' http: https: data: blob: 'unsafe-inline'" always;
}

# HTTPS configuration (uncomment for HTTPS)
# server {
#     listen 443 ssl http2;
#     server_name your-domain.com;
#     
#     ssl_certificate /path/to/certificate.crt;
#     ssl_certificate_key /path/to/private.key;
#     
#     location / {
#         proxy_pass http://127.0.0.1:5000;
#         proxy_set_header Host $host;
#         proxy_set_header X-Real-IP $remote_addr;
#         proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
#         proxy_set_header X-Forwarded-Proto $scheme;
#     }
# }
"""
    
    with open('nginx-crime-management.conf', 'w') as f:
        f.write(nginx_config)
    
    logger.info("✓ Nginx configuration created")
    logger.info("Note: Update domain and paths in nginx-crime-management.conf")

def create_environment_file():
    """Create environment file for production variables."""
    logger.info("Creating environment file...")
    
    env_content = """# Production Environment Variables
FLASK_ENV=production
SECRET_KEY=your-super-secret-key-change-this
DEBUG=False
HOST=0.0.0.0
PORT=5000

# Database configuration (if using database)
# DATABASE_URL=postgresql://user:password@localhost/crime_db

# Logging
LOG_LEVEL=INFO
LOG_FILE=logs/app.log

# Security
SESSION_COOKIE_SECURE=True
SESSION_COOKIE_HTTPONLY=True
PERMANENT_SESSION_LIFETIME=3600
"""
    
    with open('.env.production', 'w') as f:
        f.write(env_content)
    
    logger.info("✓ Environment file created")
    logger.info("Note: Update .env.production with your actual values")

def main():
    """Main deployment function."""
    logger.info("=== Crime Management System Production Deployment ===")
    
    # Check requirements
    if not check_production_requirements():
        logger.error("Production requirements not met")
        return False
    
    # Install production dependencies
    if not install_production_dependencies():
        logger.error("Failed to install production dependencies")
        return False
    
    # Create configuration files
    create_gunicorn_config()
    create_systemd_service()
    create_nginx_config()
    create_environment_file()
    
    logger.info("\n=== Deployment Files Created ===")
    logger.info("1. gunicorn.conf.py - Gunicorn server configuration")
    logger.info("2. crime-management-system.service - Systemd service file")
    logger.info("3. nginx-crime-management.conf - Nginx reverse proxy config")
    logger.info("4. .env.production - Environment variables")
    
    logger.info("\n=== Next Steps ===")
    logger.info("1. Update paths in crime-management-system.service")
    logger.info("2. Update domain in nginx-crime-management.conf")
    logger.info("3. Set proper SECRET_KEY in .env.production")
    logger.info("4. Copy nginx config to /etc/nginx/sites-available/")
    logger.info("5. Enable nginx site: sudo ln -s /etc/nginx/sites-available/crime-management /etc/nginx/sites-enabled/")
    logger.info("6. Enable systemd service: sudo systemctl enable crime-management-system.service")
    logger.info("7. Start the service: sudo systemctl start crime-management-system.service")
    
    logger.info("\n=== Quick Start ===")
    logger.info("For immediate testing, run: gunicorn --config gunicorn.conf.py app:app")
    
    return True

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)