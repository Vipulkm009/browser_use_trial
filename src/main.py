#!/usr/bin/env python3
"""
LinkedIn Job Scraper CLI

Main entry point for the LinkedIn job scraper application.
"""

import argparse
import asyncio
import logging
import sys
from pathlib import Path

from .linkedin_job_scraper import main as scraper_main

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


def parse_args():
    """Parse command line arguments."""
    parser = argparse.ArgumentParser(
        description="LinkedIn Job Scraper using Browser-Use and Playwright",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python -m src.main
  python -m src.main --config config/jobs.yaml
  python -m src.main --config custom_config.yaml

For more information, see README.md
        """
    )
    
    parser.add_argument(
        '--config',
        '-c',
        type=str,
        default='config/jobs.yaml',
        help='Path to YAML configuration file (default: config/jobs.yaml)'
    )
    
    parser.add_argument(
        '--verbose',
        '-v',
        action='store_true',
        help='Enable verbose logging'
    )
    
    return parser.parse_args()


def main():
    """Main CLI entry point."""
    args = parse_args()
    
    # Set logging level
    if args.verbose:
        logging.getLogger().setLevel(logging.DEBUG)
    
    # Verify config file exists
    config_path = Path(args.config)
    if not config_path.exists():
        logger.error(f"Configuration file not found: {config_path}")
        logger.info("Please create a configuration file. See config/jobs.sample.yaml for an example.")
        sys.exit(1)
    
    logger.info("=" * 60)
    logger.info("LinkedIn Job Scraper with Browser-Use")
    logger.info("=" * 60)
    logger.info(f"Configuration: {config_path}")
    logger.info("")
    
    try:
        # Run the scraper
        asyncio.run(scraper_main(str(config_path)))
        
        logger.info("")
        logger.info("=" * 60)
        logger.info("Scraping completed successfully!")
        logger.info("=" * 60)
        
    except KeyboardInterrupt:
        logger.info("\nScraping interrupted by user")
        sys.exit(0)
    except Exception as e:
        logger.error(f"\nScraping failed: {e}")
        if args.verbose:
            import traceback
            traceback.print_exc()
        sys.exit(1)


if __name__ == "__main__":
    main()


