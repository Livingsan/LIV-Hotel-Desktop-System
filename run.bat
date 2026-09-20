@echo off
REM LIV Hotel Management System - Windows Batch Runner
REM This script starts the Hotel Management System

echo.
echo ========================================
echo LIV Hotel Management System
echo ========================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python is not installed or not in PATH
    echo Please install Python 3.7 or higher from python.org
    pause
    exit /b 1
)

REM Check if database needs initialization
if not exist HotelDB.db (
    echo Initializing database...
    python db_init.py
    if errorlevel 1 (
        echo ERROR: Failed to initialize database
        pause
        exit /b 1
    )
    echo Database initialized successfully!
    echo.
)

REM Start the application
echo Starting LIV Hotel Management System...
python main.py

if errorlevel 1 (
    echo ERROR: Application failed to start
    pause
    exit /b 1
)

exit /b 0
