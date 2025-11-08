"""
Data analysis module for computing statistics and insights.
"""

from typing import List, Dict, Any, Optional
import logging
from utils.logging_utils import setup_logger
from utils.math_utils import safe_divide, calculate_percentage

logger = setup_logger(__name__)


def analyze_numeric_column(data: List[Dict[str, Any]], column: str) -> Dict[str, float]:
    """
    Analyze numeric column and return statistics.
    
    Args:
        data: List of data dictionaries
        column: Column name to analyze
        
    Returns:
        Dictionary of statistics
        
    Raises:
        ValueError: If column doesn't exist or is not numeric
    """
    if not data:
        raise ValueError("Data is empty")
    
    if column not in data[0]:
        raise ValueError(f"Column '{column}' not found in data")
    
    values = []
    for row in data:
        try:
            value = float(row[column])
            values.append(value)
        except (ValueError, TypeError):
            continue
    
    if not values:
        raise ValueError(f"No valid numeric values in column '{column}'")
    
    total = sum(values)
    count = len(values)
    mean = total / count
    sorted_values = sorted(values)
    
    # Calculate median
    if count % 2 == 0:
        median = (sorted_values[count // 2 - 1] + sorted_values[count // 2]) / 2
    else:
        median = sorted_values[count // 2]
    
    stats = {
        "count": count,
        "sum": total,
        "mean": mean,
        "median": median,
        "min": min(values),
        "max": max(values)
    }
    
    logger.info(f"Analyzed column '{column}': {stats}")
    return stats


def calculate_frequency_distribution(
    data: List[Dict[str, Any]],
    column: str
) -> Dict[str, int]:
    """
    Calculate frequency distribution for a column.
    
    Args:
        data: List of data dictionaries
        column: Column name to analyze
        
    Returns:
        Dictionary mapping values to frequencies
    """
    if not data or column not in data[0]:
        return {}
    
    frequency = {}
    for row in data:
        value = str(row[column])
        frequency[value] = frequency.get(value, 0) + 1
    
    logger.info(f"Calculated frequency distribution for '{column}': {len(frequency)} unique values")
    return frequency


def generate_summary_report(data: List[Dict[str, Any]]) -> Dict[str, Any]:
    """
    Generate comprehensive summary report of dataset.
    
    Args:
        data: List of data dictionaries
        
    Returns:
        Summary report dictionary
    """
    if not data:
        return {"error": "No data to analyze"}
    
    report = {
        "total_rows": len(data),
        "columns": list(data[0].keys()),
        "column_count": len(data[0].keys())
    }
    
    logger.info(f"Generated summary report: {report['total_rows']} rows, {report['column_count']} columns")
    return report
