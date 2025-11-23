#!/bin/bash
# Start script for Medical Logistics Platform

cd "$(dirname "$0")"

# Activate virtual environment
if [ -d "venv" ]; then
    source venv/bin/activate
else
    echo "❌ Virtual environment not found. Run ./install.sh first"
    exit 1
fi

# Start the server
python3 start.py

