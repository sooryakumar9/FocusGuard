#!/bin/bash

echo "Setting up FocusGuard for macOS..."

# Check if python3 is installed
if ! command -v python3 &> /dev/null; then
    echo "Python 3 is not installed. Please install it first."
    exit 1
fi

# Create Virtual Environment
if [ ! -d "venv" ]; then
    echo "Creating virtual environment..."
    python3 -m venv venv
else
    echo "Virtual environment already exists."
fi

# Activate and Install
source venv/bin/activate
echo "Installing dependencies..."
pip install -r requirements.txt

echo "Setup Complete!"
echo "To run the app:"
echo "  source venv/bin/activate"
echo "  python -m exam_focus.main"
