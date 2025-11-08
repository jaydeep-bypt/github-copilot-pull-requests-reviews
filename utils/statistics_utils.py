"""
Statistical utility functions for advanced data analysis.

This module provides comprehensive statistical analysis functions including
measures of central tendency, dispersion, and correlation.
"""

from typing import List, Union, Optional
import math


def mean(values: List[Union[int, float]]) -> float:
    """
    Calculate arithmetic mean (average) of values.
    
    Args:
        values: List of numeric values
        
    Returns:
        Mean value
        
    Raises:
        ValueError: If list is empty
        
    Examples:
        >>> mean([1, 2, 3, 4, 5])
        3.0
        >>> mean([10, 20, 30])
        20.0
    """
    if not values:
        raise ValueError("Cannot calculate mean of empty list")
    
    return sum(values) / len(values)


def median(values: List[Union[int, float]]) -> float:
    """
    Calculate median (middle value) of values.
    
    Args:
        values: List of numeric values
        
    Returns:
        Median value
        
    Raises:
        ValueError: If list is empty
        
    Examples:
        >>> median([1, 2, 3, 4, 5])
        3.0
        >>> median([1, 2, 3, 4])
        2.5
    """
    if not values:
        raise ValueError("Cannot calculate median of empty list")
    
    sorted_values = sorted(values)
    n = len(sorted_values)
    
    if n % 2 == 0:
        # Even number of values - average the two middle values
        return (sorted_values[n // 2 - 1] + sorted_values[n // 2]) / 2
    else:
        # Odd number of values - return the middle value
        return float(sorted_values[n // 2])


def variance(values: List[Union[int, float]], sample: bool = True) -> float:
    """
    Calculate variance (measure of spread) of values.
    
    Args:
        values: List of numeric values
        sample: If True, calculate sample variance (n-1), else population variance (n)
        
    Returns:
        Variance value
        
    Raises:
        ValueError: If list is empty or has insufficient data for sample variance
        
    Examples:
        >>> variance([1, 2, 3, 4, 5])
        2.5
        >>> variance([10, 20, 30], sample=False)
        66.66666666666667
    """
    if not values:
        raise ValueError("Cannot calculate variance of empty list")
    
    if sample and len(values) < 2:
        raise ValueError("Sample variance requires at least 2 values")
    
    mean_value = mean(values)
    squared_diffs = [(x - mean_value) ** 2 for x in values]
    
    divisor = len(values) - 1 if sample else len(values)
    return sum(squared_diffs) / divisor


def stddev(values: List[Union[int, float]], sample: bool = True) -> float:
    """
    Calculate standard deviation (square root of variance).
    
    Args:
        values: List of numeric values
        sample: If True, calculate sample stddev, else population stddev
        
    Returns:
        Standard deviation value
        
    Raises:
        ValueError: If list is empty or has insufficient data
        
    Examples:
        >>> stddev([1, 2, 3, 4, 5])
        1.5811388300841898
        >>> round(stddev([10, 20, 30]), 2)
        10.0
    """
    return math.sqrt(variance(values, sample=sample))


def mode(values: List[Union[int, float]]) -> Union[int, float, None]:
    """
    Calculate mode (most frequent value) of values.
    
    Args:
        values: List of numeric values
        
    Returns:
        Most frequent value, or None if list is empty
        
    Examples:
        >>> mode([1, 2, 2, 3, 4])
        2
        >>> mode([5, 5, 5, 10, 10, 15])
        5
    """
    if not values:
        return None
    
    frequency = {}
    for value in values:
        frequency[value] = frequency.get(value, 0) + 1
    
    max_freq = max(frequency.values())
    modes = [value for value, freq in frequency.items() if freq == max_freq]
    
    # Return single mode if unique, otherwise return first one
    return modes[0]


def range_value(values: List[Union[int, float]]) -> float:
    """
    Calculate range (difference between max and min) of values.
    
    Args:
        values: List of numeric values
        
    Returns:
        Range value
        
    Raises:
        ValueError: If list is empty
        
    Examples:
        >>> range_value([1, 2, 3, 4, 5])
        4
        >>> range_value([10, 50, 30])
        40
    """
    if not values:
        raise ValueError("Cannot calculate range of empty list")
    
    return max(values) - min(values)


def correlation(x_values: List[Union[int, float]], y_values: List[Union[int, float]]) -> float:
    """
    Calculate Pearson correlation coefficient between two datasets.
    
    Args:
        x_values: First list of numeric values
        y_values: Second list of numeric values
        
    Returns:
        Correlation coefficient (-1 to 1)
        
    Raises:
        ValueError: If lists are empty, different lengths, or have zero variance
        
    Examples:
        >>> correlation([1, 2, 3, 4], [2, 4, 6, 8])
        1.0
        >>> correlation([1, 2, 3], [3, 2, 1])
        -1.0
    """
    if not x_values or not y_values:
        raise ValueError("Cannot calculate correlation of empty lists")
    
    if len(x_values) != len(y_values):
        raise ValueError("Lists must have equal length for correlation")
    
    if len(x_values) < 2:
        raise ValueError("Correlation requires at least 2 data points")
    
    n = len(x_values)
    mean_x = mean(x_values)
    mean_y = mean(y_values)
    
    # Calculate covariance
    covariance = sum((x_values[i] - mean_x) * (y_values[i] - mean_y) for i in range(n))
    
    # Calculate standard deviations
    std_x = math.sqrt(sum((x - mean_x) ** 2 for x in x_values))
    std_y = math.sqrt(sum((y - mean_y) ** 2 for y in y_values))
    
    if std_x == 0 or std_y == 0:
        raise ValueError("Cannot calculate correlation with zero variance")
    
    return covariance / (std_x * std_y)


def percentile(values: List[Union[int, float]], percent: float) -> float:
    """
    Calculate percentile value from dataset.
    
    Args:
        values: List of numeric values
        percent: Percentile to calculate (0-100)
        
    Returns:
        Value at specified percentile
        
    Raises:
        ValueError: If list is empty or percent is invalid
        
    Examples:
        >>> percentile([1, 2, 3, 4, 5], 50)
        3.0
        >>> percentile([1, 2, 3, 4, 5, 6, 7, 8, 9, 10], 90)
        9.1
    """
    if not values:
        raise ValueError("Cannot calculate percentile of empty list")
    
    if not 0 <= percent <= 100:
        raise ValueError("Percentile must be between 0 and 100")
    
    sorted_values = sorted(values)
    k = (len(sorted_values) - 1) * (percent / 100)
    f = math.floor(k)
    c = math.ceil(k)
    
    if f == c:
        return float(sorted_values[int(k)])
    
    d0 = sorted_values[int(f)] * (c - k)
    d1 = sorted_values[int(c)] * (k - f)
    return d0 + d1


def quartiles(values: List[Union[int, float]]) -> tuple:
    """
    Calculate first, second (median), and third quartiles.
    
    Args:
        values: List of numeric values
        
    Returns:
        Tuple of (Q1, Q2, Q3)
        
    Raises:
        ValueError: If list is empty
        
    Examples:
        >>> quartiles([1, 2, 3, 4, 5])
        (2.0, 3.0, 4.0)
    """
    if not values:
        raise ValueError("Cannot calculate quartiles of empty list")
    
    q1 = percentile(values, 25)
    q2 = percentile(values, 50)
    q3 = percentile(values, 75)
    
    return (q1, q2, q3)


def interquartile_range(values: List[Union[int, float]]) -> float:
    """
    Calculate interquartile range (IQR = Q3 - Q1).
    
    Args:
        values: List of numeric values
        
    Returns:
        Interquartile range value
        
    Raises:
        ValueError: If list is empty
        
    Examples:
        >>> interquartile_range([1, 2, 3, 4, 5])
        2.0
    """
    q1, _, q3 = quartiles(values)
    return q3 - q1
