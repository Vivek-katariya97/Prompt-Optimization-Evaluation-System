"""
Utility functions for automation tasks
Common helper functions used throughout the project
"""

import os
from pathlib import Path
from datetime import datetime


def get_file_size(file_path):
    """Convert file size to readable format (KB, MB, etc)"""
    size = os.path.getsize(file_path)
    
    # Convert to appropriate unit
    for unit in ['B', 'KB', 'MB', 'GB']:
        if size < 1024.0:
            return f"{size:.2f} {unit}"
        size /= 1024.0
    return f"{size:.2f} TB"


def get_timestamp():
    """Get current timestamp for naming files"""
    return datetime.now().strftime('%Y%m%d_%H%M%S')


def ensure_directory(directory):
    """Make sure a directory exists, create if needed"""
    path = Path(directory)
    path.mkdir(parents=True, exist_ok=True)
    return path


def count_files_by_type(directory):
    """Count how many files of each type exist"""
    file_counts = {}
    
    for file_path in Path(directory).rglob('*'):
        if file_path.is_file():
            ext = file_path.suffix.lower() or 'no_extension'
            
            if ext in file_counts:
                file_counts[ext] += 1
            else:
                file_counts[ext] = 1
    
    return file_counts


def get_directory_size(directory):
    """Calculate total size of a directory"""
    total = 0
    
    for file_path in Path(directory).rglob('*'):
        if file_path.is_file():
            total += file_path.stat().st_size
    
    return total


def safe_filename(filename):
    """Remove invalid characters from filename"""
    # Characters that aren't allowed in filenames
    invalid = '<>:"/\\|?*'
    
    for char in invalid:
        filename = filename.replace(char, '_')
    
    return filename


def log_activity(message, log_file='automation.log'):
    """Log activities to a file for tracking"""
    timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    log_entry = f"[{timestamp}] {message}\n"
    
    # Append to log file
    with open(log_file, 'a', encoding='utf-8') as f:
        f.write(log_entry)
