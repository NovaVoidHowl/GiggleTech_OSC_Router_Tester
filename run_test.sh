#!/bin/bash

# GiggleTech OSC Router Tester - Quick Start Script

echo "======================================"
echo "GiggleTech OSC Router Tester"
echo "======================================"
echo ""

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "Error: Python 3 is not installed!"
    echo "Please install Python 3.6 or higher."
    exit 1
fi

# Virtual environment directory
VENV_DIR="venv"

# Create virtual environment if it doesn't exist
if [ ! -d "$VENV_DIR" ]; then
    echo "Creating virtual environment..."
    python3 -m venv "$VENV_DIR"
    echo "Virtual environment created."
    echo ""
fi

# Activate virtual environment
echo "Activating virtual environment..."
source "$VENV_DIR/bin/activate"

# Check if pythonosc is installed in venv
if ! python -c "import pythonosc" 2>/dev/null; then
    echo "Installing dependencies in virtual environment..."
    pip install -r requirements.txt
    echo ""
fi

# Run the tester with default settings
echo "Starting tester with default settings..."
echo "- Target: localhost:9001"
echo "- Parameter: proximity_01"
echo "- Ramp: 2.0 seconds"
echo ""
echo "Press Ctrl+C to stop the test"
echo "--------------------------------------"
echo ""

python giggletech_tester.py "$@"

# Deactivate venv on exit
deactivate
