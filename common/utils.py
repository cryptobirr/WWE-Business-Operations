"""Common utility functions for Well With Eden operations."""

import os
from datetime import datetime
from typing import Any, Dict


def get_timestamp() -> str:
    """
    Get current timestamp in ISO 8601 format.
    
    Returns:
        Timestamp string (YYYY-MM-DDTHH:MM:SSZ)
    """
    return datetime.utcnow().strftime("%Y-%m-%dT%H:%M:%SZ")


def get_timestamp_filename() -> str:
    """
    Get timestamp suitable for filenames (no colons).
    
    Returns:
        Timestamp string (YYYY-MM-DD-HHMMSS)
    """
    return datetime.utcnow().strftime("%Y-%m-%d-%H%M%S")


def ensure_dir(path: str) -> None:
    """
    Ensure directory exists, create if not.
    
    Args:
        path: Directory path
    """
    os.makedirs(path, exist_ok=True)


def load_config(config_name: str) -> Dict[str, Any]:
    """
    Load configuration from environment or Vault.
    
    Args:
        config_name: Configuration identifier
        
    Returns:
        Configuration dictionary
    """
    # Placeholder for future configuration loading
    return {}


def format_currency(amount: float) -> str:
    """
    Format amount as USD currency.
    
    Args:
        amount: Dollar amount
        
    Returns:
        Formatted string (e.g., "$1,234.56")
    """
    return f"${amount:,.2f}"
