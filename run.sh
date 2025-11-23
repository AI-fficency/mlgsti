#!/bin/bash

# Medical Logistics Platform Startup Script

echo "Starting Medical Logistics Platform..."

# Check if virtual environment exists
if [ ! -d "venv" ]; then
    echo "Creating virtual environment..."
    python3 -m venv venv
fi

# Activate virtual environment
source venv/bin/activate

# Install dependencies if needed
if [ ! -f "venv/.installed" ]; then
    echo "Installing dependencies..."
    pip install -r requirements.txt
    touch venv/.installed
fi

# Create necessary directories
mkdir -p static/qr_codes static/css
mkdir -p templates

# Run the application using start.py
python3 start.py

