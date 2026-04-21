"""
utils.py

This module contains helper functions that provide utility across the project.
"""
from datetime import datetime

def get_current_timestamp() -> str:
    """
    Returns the full timestamp for data logging.
    Format: YYYY-MM-DD HH:MM:SS
    """
    now = datetime.now()
    return now.strftime("%Y-%m-%d %H:%M:%S")

def get_time_hhmm() -> str:
    """
    Returns just the Hour:Minute for UI display.
    Format: HH:MM
    """
    return datetime.now().strftime("%H:%M")

def format_message(sender: str, text: str) -> str:
    """
    Formats a chat message to include the sender and an HH:MM time.
    """
    hh_mm = get_time_hhmm()
    return f"[{hh_mm}] {sender}: {text}"
