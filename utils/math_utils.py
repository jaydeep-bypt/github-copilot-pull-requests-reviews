"""
Mathematical utility functions for data analysis.
"""

from typing import List, Union
import math


def safe_divide(numerator: float, denominator: float, default: float = 0.0) -> float:
    """
    Safely divide two numbers, returning default if denominator is zero.
    
    Args:
        numerator: Number to divide
        denominator: Number to divide by
        default: Value to return if denominator is zero
        
    Returns:
        Result of division or default value
    """
    if denominator == 0:
        return default
    return numerator / denominator


def calculate_percentage(part: float, whole: float) -> float:
    """
    Calculate percentage of part relative to whole.
    
    Args:
        part: Part value
        whole: Whole value
        
    Returns:
        Percentage value
        
    Raises:
        ValueError: If whole is zero
    """
    if whole == 0:
        raise ValueError("Cannot calculate percentage with zero whole")
    return (part / whole) * 100


def round_to_precision(value: float, precision: int = 2) -> float:
    """
    Round value to specified decimal precision.
    
    Args:
        value: Value to round
        precision: Number of decimal places
        
    Returns:
        Rounded value
    """
    return round(value, precision)


def clamp(value: float, min_value: float, max_value: float) -> float:
    """
    Clamp value between minimum and maximum bounds.
    
    Args:
        value: Value to clamp
        min_value: Minimum bound
        max_value: Maximum bound
        
    Returns:
        Clamped value
    """
    return max(min_value, min(value, max_value))
