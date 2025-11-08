"""
Report generation module for creating formatted analysis reports.
"""

from typing import List, Dict, Any
import logging
from datetime import datetime
from utils.logging_utils import setup_logger

logger = setup_logger(__name__)


def format_statistics_report(stats: Dict[str, float], column_name: str) -> str:
    """
    Format statistics into readable report text.
    
    Args:
        stats: Statistics dictionary
        column_name: Name of analyzed column
        
    Returns:
        Formatted report string
    """
    report = f"\n{'='*60}\n"
    report += f"Statistical Analysis: {column_name}\n"
    report += f"{'='*60}\n"
    report += f"Count:  {stats.get('count', 0):.0f}\n"
    report += f"Sum:    {stats.get('sum', 0):.2f}\n"
    report += f"Mean:   {stats.get('mean', 0):.2f}\n"
    report += f"Median: {stats.get('median', 0):.2f}\n"
    report += f"Min:    {stats.get('min', 0):.2f}\n"
    report += f"Max:    {stats.get('max', 0):.2f}\n"
    report += f"{'='*60}\n"
    
    return report


def format_frequency_report(frequency: Dict[str, int], column_name: str, top_n: int = 10) -> str:
    """
    Format frequency distribution into readable report.
    
    Args:
        frequency: Frequency distribution dictionary
        column_name: Name of analyzed column
        top_n: Number of top items to include
        
    Returns:
        Formatted report string
    """
    report = f"\n{'='*60}\n"
    report += f"Frequency Distribution: {column_name}\n"
    report += f"{'='*60}\n"
    
    sorted_items = sorted(frequency.items(), key=lambda x: x[1], reverse=True)
    
    for value, count in sorted_items[:top_n]:
        report += f"{value}: {count}\n"
    
    if len(sorted_items) > top_n:
        report += f"... and {len(sorted_items) - top_n} more\n"
    
    report += f"{'='*60}\n"
    
    return report


def generate_full_report(
    summary: Dict[str, Any],
    statistics: Dict[str, Dict[str, float]],
    output_file: str
) -> None:
    """
    Generate complete analysis report and save to file.
    
    Args:
        summary: Dataset summary
        statistics: Dictionary of column statistics
        output_file: Path to output file
    """
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    report = f"\n{'#'*60}\n"
    report += f"# Data Analysis Report\n"
    report += f"# Generated: {timestamp}\n"
    report += f"{'#'*60}\n\n"
    
    # Summary section
    report += "## Dataset Summary\n"
    report += f"Total Rows: {summary.get('total_rows', 0)}\n"
    report += f"Total Columns: {summary.get('column_count', 0)}\n"
    report += f"Columns: {', '.join(summary.get('columns', []))}\n\n"
    
    # Statistics sections
    for column, stats in statistics.items():
        report += format_statistics_report(stats, column)
    
    try:
        with open(output_file, 'w', encoding='utf-8') as f:
            f.write(report)
        logger.info(f"Report saved to {output_file}")
    except IOError as e:
        logger.error(f"Failed to save report: {e}")
        raise


def print_report(report_content: str) -> None:
    """
    Print report content to console.
    
    Args:
        report_content: Report text to print
    """
    print(report_content)
