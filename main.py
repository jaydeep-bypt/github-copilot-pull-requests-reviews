"""
Main application module - CLI entry point for data analysis pipeline.
"""

import sys
from typing import Optional
import logging
from utils.logging_utils import setup_logger
from utils.data_utils import load_csv, save_csv
from data_cleaner import clean_data
from analyzer import analyze_numeric_column, generate_summary_report
from report_generator import generate_full_report, print_report

# Global logger
logger = setup_logger(__name__)


def process_data(input_file: str, output_file: Optional[str] = None) -> None:
    """
    Execute complete data processing pipeline.
    
    Args:
        input_file: Path to input CSV file
        output_file: Optional path to save cleaned data
    """
    logger.info(f"Starting data processing pipeline for {input_file}")
    
    # Load data
    logger.info("Loading data...")
    data = load_csv(input_file)
    logger.info(f"Loaded {len(data)} rows")
    
    # Clean data
    logger.info("Cleaning data...")
    cleaned_data = clean_data(data)
    
    # Save cleaned data if output specified
    if output_file:
        logger.info(f"Saving cleaned data to {output_file}")
        save_csv(cleaned_data, output_file)
    
    # Generate summary
    logger.info("Generating summary report...")
    summary = generate_summary_report(cleaned_data)
    
    logger.info("Data processing pipeline complete")


def main() -> int:
    """
    Main entry point.
    
    Returns:
        Exit code (0 for success, 1 for error)
    """
    logger.info("Application started")
    
    if len(sys.argv) < 2:
        print("Usage: python main.py <input_file> [output_file]")
        return 1
    
    input_file = sys.argv[1]
    output_file = sys.argv[2] if len(sys.argv) > 2 else None
    
    try:
        process_data(input_file, output_file)
        logger.info("Application completed successfully")
        return 0
    except Exception as e:
        logger.error(f"Application error: {e}")
        return 1


if __name__ == "__main__":
    sys.exit(main())
