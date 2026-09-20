#!/bin/bash
# LIV Hotel Management System - Linux/Mac Launcher
# This script starts the Hotel Management System

echo ""
echo "========================================"
echo "LIV Hotel Management System"
echo "========================================"
echo ""

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "ERROR: Python 3 is not installed"
    echo "Please install Python 3.7 or higher"
    exit 1
fi

# Check Python version
PYTHON_VERSION=$(python3 -c 'import sys; print(f"{sys.version_info.major}.{sys.version_info.minor}")')
echo "Python version: $PYTHON_VERSION"

# Check if database needs initialization
if [ ! -f "HotelDB.db" ]; then
    echo "Initializing database..."
    python3 db_init.py
    if [ $? -ne 0 ]; then
        echo "ERROR: Failed to initialize database"
        exit 1
    fi
    echo "Database initialized successfully!"
    echo ""
fi

# Start the application
echo "Starting LIV Hotel Management System..."
python3 main.py

exit $?
