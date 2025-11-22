#!/usr/bin/env python3
"""
Convenience script to run the LinkedIn job scraper.

This is a simple wrapper around src.main that can be run directly:
    python run_scraper.py
    python run_scraper.py --config custom_config.yaml
"""

import sys
from src.main import main

if __name__ == "__main__":
    main()


