"""
Main application module - CLI entry point for data analysis pipeline.

This module provides a command-line interface for processing CSV data,
performing statistical analysis, and generating comprehensive reports.
"""

import sys
import argparse
from typing import Optional, List, Dict, Any
import logging
from utils.logging_utils import setup_logger
from utils.data_utils import load_csv, save_csv, validate_required_columns
from utils.statistics_utils import mean, median, stddev, variance, correlation, quartiles
from data_cleaner import clean_data
from analyzer import analyze_numeric_column, generate_summary_report, calculate_frequency_distribution
from report_generator import generate_full_report, print_report, format_statistics_report

# Global logger
logger = None


def setup_logging(log_level: str = "INFO", log_file: Optional[str] = None) -> logging.Logger:
    """
    Configure application-wide logging.
    
    Args:
        log_level: Logging level (DEBUG, INFO, WARNING, ERROR, CRITICAL)
        log_file: Optional file path for log output
        
    Returns:
        Configured logger instance
    """
    global logger
    logger = setup_logger(__name__, level=log_level, log_file=log_file)
    return logger


def analyze_numeric_columns(
    data: List[Dict[str, Any]],
    columns: Optional[List[str]] = None
) -> Dict[str, Dict[str, float]]:
    """
    Perform statistical analysis on numeric columns.
    
    Args:
        data: List of data dictionaries
        columns: Optional list of column names to analyze
        
    Returns:
        Dictionary mapping column names to their statistics
    """
    if not data:
        logger.warning("No data to analyze")
        return {}
    
    results = {}
    
    # If no columns specified, try to detect numeric columns
    if columns is None:
        columns = []
        for key in data[0].keys():
            try:
                float(data[0][key])
                columns.append(key)
            except (ValueError, TypeError):
                continue
    
    logger.info(f"Analyzing {len(columns)} numeric columns")
    
    for column in columns:
        try:
            # Extract numeric values
            values = []
            for row in data:
                try:
                    value = float(row[column])
                    values.append(value)
                except (ValueError, TypeError, KeyError):
                    continue
            
            if values:
                # Calculate comprehensive statistics
                stats = {
                    "count": len(values),
                    "mean": mean(values),
                    "median": median(values),
                    "stddev": stddev(values),
                    "variance": variance(values),
                    "min": min(values),
                    "max": max(values),
                    "range": max(values) - min(values)
                }
                
                # Add quartiles
                q1, q2, q3 = quartiles(values)
                stats.update({
                    "q1": q1,
                    "q2": q2,
                    "q3": q3,
                    "iqr": q3 - q1
                })
                
                results[column] = stats
                logger.info(f"Analyzed column '{column}': mean={stats['mean']:.2f}, stddev={stats['stddev']:.2f}")
            else:
                logger.warning(f"No valid numeric values in column '{column}'")
                
        except Exception as e:
            logger.error(f"Error analyzing column '{column}': {e}")
            continue
    
    return results


def process_data(
    input_file: str,
    output_file: Optional[str] = None,
    report_file: Optional[str] = None,
    analyze_columns: Optional[List[str]] = None,
    key_column: Optional[str] = None
) -> None:
    """
    Execute complete data processing pipeline.
    
    Args:
        input_file: Path to input CSV file
        output_file: Optional path to save cleaned data
        report_file: Optional path to save analysis report
        analyze_columns: Optional list of columns to analyze
        key_column: Optional column for duplicate detection
    """
    logger.info(f"Starting data processing pipeline for {input_file}")
    logger.info(f"Configuration: output={output_file}, report={report_file}, columns={analyze_columns}")
    
    try:
        # Load data
        logger.info("Loading data...")
        data = load_csv(input_file)
        logger.info(f"Loaded {len(data)} rows")
        
        if not data:
            logger.error("No data loaded from input file")
            return
        
        # Clean data
        logger.info("Cleaning data...")
        cleaned_data = clean_data(data, key_column=key_column)
        logger.info(f"Cleaning complete. Final row count: {len(cleaned_data)}")
        
        # Save cleaned data if output specified
        if output_file:
            logger.info(f"Saving cleaned data to {output_file}")
            save_csv(cleaned_data, output_file)
            logger.info("Cleaned data saved successfully")
        
        # Perform statistical analysis
        logger.info("Performing statistical analysis...")
        statistics = analyze_numeric_columns(cleaned_data, columns=analyze_columns)
        
        # Generate summary
        logger.info("Generating summary report...")
        summary = generate_summary_report(cleaned_data)
        
        # Generate and save full report if specified
        if report_file and statistics:
            logger.info(f"Generating full report to {report_file}")
            generate_full_report(summary, statistics, report_file)
            logger.info("Report generated successfully")
        
        # Print summary to console
        print("\n" + "="*60)
        print("DATA PROCESSING SUMMARY")
        print("="*60)
        print(f"Input File:        {input_file}")
        print(f"Original Rows:     {len(data)}")
        print(f"Cleaned Rows:      {len(cleaned_data)}")
        print(f"Columns:           {len(cleaned_data[0].keys())}")
        
        if statistics:
            print(f"\nAnalyzed Columns:  {', '.join(statistics.keys())}")
            for col, stats in statistics.items():
                print(f"\n{col}:")
                print(f"  Mean:   {stats['mean']:.2f}")
                print(f"  Median: {stats['median']:.2f}")
                print(f"  StdDev: {stats['stddev']:.2f}")
                print(f"  Range:  {stats['min']:.2f} - {stats['max']:.2f}")
        
        print("="*60 + "\n")
        
        logger.info("Data processing pipeline complete")
        
    except FileNotFoundError as e:
        logger.error(f"File not found: {e}")
        raise
    except ValueError as e:
        logger.error(f"Data validation error: {e}")
        raise
    except Exception as e:
        logger.error(f"Unexpected error in data processing: {e}")
        raise


def parse_arguments() -> argparse.Namespace:
    """
    Parse command-line arguments.
    
    Returns:
        Parsed arguments namespace
    """
    parser = argparse.ArgumentParser(
        description="Data Analysis Pipeline - Process and analyze CSV data",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python main.py --input data/sample.csv
  python main.py --input data/sales.csv --output data/cleaned.csv --log DEBUG
  python main.py --input data/metrics.csv --report report.txt --columns value revenue
  python main.py --input data/users.csv --key-column id --log-file app.log
        """
    )
    
    # Required arguments
    parser.add_argument(
        "--input", "-i",
        required=True,
        help="Path to input CSV file"
    )
    
    # Optional arguments
    parser.add_argument(
        "--output", "-o",
        help="Path to save cleaned CSV data"
    )
    
    parser.add_argument(
        "--report", "-r",
        help="Path to save analysis report"
    )
    
    parser.add_argument(
        "--columns", "-c",
        nargs="+",
        help="Specific columns to analyze (default: auto-detect numeric columns)"
    )
    
    parser.add_argument(
        "--key-column", "-k",
        help="Column name for duplicate detection during cleaning"
    )
    
    parser.add_argument(
        "--log",
        default="INFO",
        choices=["DEBUG", "INFO", "WARNING", "ERROR", "CRITICAL"],
        help="Logging level (default: INFO)"
    )
    
    parser.add_argument(
        "--log-file",
        help="Path to log file (default: console only)"
    )
    
    parser.add_argument(
        "--version",
        action="version",
        version="Data Analysis Pipeline v1.0.0"
    )
    
    return parser.parse_args()


def main() -> int:
    """
    Main entry point with argument parsing.
    
    Returns:
        Exit code (0 for success, 1 for error)
    """
    try:
        # Parse arguments
        args = parse_arguments()
        
        # Setup logging
        setup_logging(log_level=args.log, log_file=args.log_file)
        logger.info("="*60)
        logger.info("Data Analysis Pipeline Started")
        logger.info("="*60)
        
        # Process data
        process_data(
            input_file=args.input,
            output_file=args.output,
            report_file=args.report,
            analyze_columns=args.columns,
            key_column=args.key_column
        )
        
        logger.info("="*60)
        logger.info("Application completed successfully")
        logger.info("="*60)
        return 0
        
    except KeyboardInterrupt:
        print("\n\nOperation cancelled by user")
        return 130
    except Exception as e:
        if logger:
            logger.error(f"Application error: {e}")
        else:
            print(f"ERROR: {e}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
