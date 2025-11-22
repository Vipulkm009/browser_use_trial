#!/bin/bash

# LinkedIn Job Scraper Setup Script

echo "=================================="
echo "LinkedIn Job Scraper Setup"
echo "=================================="
echo ""

# Check Python version
echo "Checking Python version..."
python3 --version

if [ $? -ne 0 ]; then
    echo "Error: Python 3 is not installed"
    exit 1
fi

echo ""
# Create virtual environment if it doesn't exist
if [ ! -d ".venv" ]; then
    echo "Creating virtual environment (.venv)..."
    python3 -m venv .venv
    
    if [ $? -ne 0 ]; then
        echo "Error: Failed to create virtual environment"
        exit 1
    fi
    echo "Virtual environment created successfully"
else
    echo "Virtual environment (.venv) already exists"
fi

echo ""
echo "Activating virtual environment..."
source .venv/bin/activate

if [ $? -ne 0 ]; then
    echo "Error: Failed to activate virtual environment"
    exit 1
fi

echo "Virtual environment activated: $VIRTUAL_ENV"

echo ""
echo "Installing Python dependencies..."
pip install --upgrade pip
pip install -r requirements.txt

if [ $? -ne 0 ]; then
    echo "Error: Failed to install dependencies"
    exit 1
fi

echo ""
echo "Installing Playwright browsers..."
playwright install chromium

if [ $? -ne 0 ]; then
    echo "Error: Failed to install Playwright browsers"
    exit 1
fi

echo ""
echo "Setting up configuration files..."

# Create .env if it doesn't exist
if [ ! -f .env ]; then
    cp .env.example .env
    echo "Created .env file from .env.example"
    echo "Please edit .env and add your credentials:"
    echo "  - LI_AT (LinkedIn authentication token)"
    echo "  - OPENAI_API_KEY (OpenAI API key)"
else
    echo ".env file already exists"
fi

# Create config/jobs.yaml if it doesn't exist
if [ ! -f config/jobs.yaml ]; then
    cp config/jobs.sample.yaml config/jobs.yaml
    echo "Created config/jobs.yaml from sample"
    echo "Please edit config/jobs.yaml to customize your job searches"
else
    echo "config/jobs.yaml already exists"
fi

# Create data directory
mkdir -p data
echo "Created data directory for output"

echo ""
echo "=================================="
echo "Setup completed successfully!"
echo "=================================="
echo ""
echo "Next steps:"
echo "1. Edit .env and add your LI_AT and OPENAI_API_KEY"
echo "2. Edit config/jobs.yaml to configure your job searches"
echo "3. Activate the virtual environment: source .venv/bin/activate"
echo "4. Run the scraper: python -m src.main"
echo ""
echo "Note: Remember to activate the virtual environment before running the scraper:"
echo "  source .venv/bin/activate"
echo ""
echo "For more information, see README.md"

