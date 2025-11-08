"""
Data utility functions for CSV processing and validation.
"""

import csv
from typing import List, Dict, Any, Optional


def load_csv(filepath: str) -> List[Dict[str, Any]]:
    """
    Load CSV file and return list of dictionaries.
    
    Args:
        filepath: Path to CSV file
        
    Returns:
        List of dictionaries representing CSV rows
        
    Raises:
        FileNotFoundError: If file does not exist
        ValueError: If CSV is malformed
    """
    try:
        with open(filepath, 'r', encoding='utf-8') as file:
            reader = csv.DictReader(file)
            return list(reader)
    except FileNotFoundError:
        raise FileNotFoundError(f"File not found: {filepath}")
    except csv.Error as e:
        raise ValueError(f"CSV parsing error: {e}")


def save_csv(data: List[Dict[str, Any]], filepath: str) -> None:
    """
    Save data to CSV file.
    
    Args:
        data: List of dictionaries to save
        filepath: Output file path
        
    Raises:
        ValueError: If data is empty or invalid
    """
    if not data:
        raise ValueError("Cannot save empty data")
    
    try:
        with open(filepath, 'w', encoding='utf-8', newline='') as file:
            writer = csv.DictWriter(file, fieldnames=data[0].keys())
            writer.writeheader()
            writer.writerows(data)
    except IOError as e:
        raise IOError(f"Failed to write file: {e}")


def validate_required_columns(data: List[Dict[str, Any]], required_columns: List[str]) -> bool:
    """
    Validate that required columns exist in data.
    
    Args:
        data: List of dictionaries to validate
        required_columns: List of required column names
        
    Returns:
        True if all required columns exist
        
    Raises:
        ValueError: If required columns are missing
    """
    if not data:
        raise ValueError("Data is empty")
    
    existing_columns = set(data[0].keys())
    missing_columns = set(required_columns) - existing_columns
    
    if missing_columns:
        raise ValueError(f"Missing required columns: {missing_columns}")
    
    return True
