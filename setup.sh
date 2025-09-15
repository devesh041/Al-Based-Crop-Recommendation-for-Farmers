#!/bin/bash

echo "Setting up AI Crop Advisor environment..."

# Check if python3-venv is installed
if ! dpkg -l | grep -q python3-venv; then
    echo "Please install python3-venv first:"
    echo "sudo apt install python3-venv"
    exit 1
fi

# Create virtual environment
python3 -m venv venv

# Activate virtual environment
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

echo "Setup complete! To activate the environment, run: source venv/bin/activate"
