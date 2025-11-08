"""
Data cleaning module for processing and sanitizing CSV data.

This module provides comprehensive data cleaning operations including
duplicate removal, empty row handling, and column standardization.
"""

from typing import List, Dict, Any, Optional
import logging
from utils.logging_utils import setup_logger

logger = setup_logger(__name__)


def validate_data_not_empty(data: List[Dict[str, Any]]) -> None:
    """
    Validate that data list is not empty.
    
    Args:
        data: List of data dictionaries
        
    Raises:
        ValueError: If data is empty
    """
    if not data:
        raise ValueError("Cannot process empty dataset")


def remove_duplicates(data: List[Dict[str, Any]], key_column: str) -> List[Dict[str, Any]]:
    """
    Remove duplicate rows based on key column.
    
    Args:
        data: List of data dictionaries
        key_column: Column name to use for duplicate detection
        
    Returns:
        List with duplicates removed
        
    Raises:
        ValueError: If data is empty or key_column doesn't exist
    """
    if not data:
        logger.warning("Received empty data for duplicate removal")
        return data
    
    if key_column not in data[0]:
        raise ValueError(f"Key column '{key_column}' not found in data")
    
    seen = set()
    cleaned = []
    duplicates_count = 0
    
    for row in data:
        key_value = row[key_column]
        if key_value not in seen:
            seen.add(key_value)
            cleaned.append(row)
        else:
            duplicates_count += 1
    
    logger.info(f"Removed {duplicates_count} duplicate rows based on '{key_column}'")
    return cleaned


def remove_empty_rows(data: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    """
    Remove rows where all values are empty or None.
    
    Args:
        data: List of data dictionaries
        
    Returns:
        List with empty rows removed
    """
    if not data:
        return data
    
    cleaned = []
    empty_count = 0
    
    for row in data:
        if any(value and str(value).strip() for value in row.values()):
            cleaned.append(row)
        else:
            empty_count += 1
    
    logger.info(f"Removed {empty_count} empty rows")
    return cleaned


def standardize_column_names(data: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    """
    Standardize column names to lowercase with underscores.
    
    Args:
        data: List of data dictionaries
        
    Returns:
        List with standardized column names
    """
    if not data:
        return data
    
    standardized = []
    for row in data:
        new_row = {}
        for key, value in row.items():
            new_key = key.lower().strip().replace(' ', '_')
            new_row[new_key] = value
        standardized.append(new_row)
    
    logger.info("Standardized column names")
    return standardized


def clean_data(data: List[Dict[str, Any]], key_column: Optional[str] = None) -> List[Dict[str, Any]]:
    """
    Apply all cleaning operations to data.
    
    Args:
        data: List of data dictionaries
        key_column: Optional column for duplicate removal
        
    Returns:
        Cleaned data
        
    Raises:
        ValueError: If data is empty
    """
    # Validate input data
    validate_data_not_empty(data)
    
    logger.info(f"Starting data cleaning. Initial rows: {len(data)}")
    
    cleaned = standardize_column_names(data)
    cleaned = remove_empty_rows(cleaned)
    
    if key_column:
        cleaned = remove_duplicates(cleaned, key_column)
    
    logger.info(f"Data cleaning complete. Final rows: {len(cleaned)}")
    return cleaned
