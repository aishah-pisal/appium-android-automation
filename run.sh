#!/usr/bin/env bash
set -e

# Create the virtual environment if it doesn't exist yet
if [ ! -d "venv" ]; then
  echo "Creating virtual environment..."
  python3 -m venv venv
fi

# Activate it
source venv/bin/activate

# Install dependencies
echo "Installing dependencies..."
pip install --quiet --upgrade pip
pip install --quiet -r requirements.txt

# Run the test suite
echo "Running tests..."
pytest -v
