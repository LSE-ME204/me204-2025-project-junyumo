"""
Configuration module for the Echo Chamber Analysis project.
This module centralizes all configuration settings and environment variables.
"""

import os
from pathlib import Path
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Get the project root directory
PROJECT_ROOT = Path(__file__).parent.absolute()

# Data directories
DATA_DIR = PROJECT_ROOT / os.getenv('DATA_DIR', 'data')
RAW_DATA_DIR = PROJECT_ROOT / os.getenv('RAW_DATA_DIR', 'data/raw')
DB_PATH = PROJECT_ROOT / os.getenv('DB_PATH', 'data/database.db')

# Create directories if they don't exist
DATA_DIR.mkdir(parents=True, exist_ok=True)
RAW_DATA_DIR.mkdir(parents=True, exist_ok=True)

# Reddit API Configuration
REDDIT_CONFIG = {
    'client_id': os.getenv('REDDIT_CLIENT_ID'),
    'client_secret': os.getenv('REDDIT_CLIENT_SECRET'),
    'user_agent': os.getenv('REDDIT_USER_AGENT', 'EchoChamberAnalysis/1.0'),
    'username': os.getenv('REDDIT_USERNAME'),
    'password': os.getenv('REDDIT_PASSWORD'),
}

# Default Subreddits to analyze
DEFAULT_SUBREDDITS = [
    "Conservative",      # American Right-leaning community
    "politics",          # American Left-leaning community
    "unitedkingdom",     # British neutral community
    "LabourUK"          # British Left-leaning community
]

# Data Collection Settings
COLLECTION_SETTINGS = {
    'endpoint': 'top',
    'time_period': 'month',
    'num_posts': 250,
}

# Political Bias Mapping
BIAS_MAP = {
    'Conservative': ': Right_leaning',
    'politics': ': Left_leaning',
    'unitedkingdom': ': Neutral',
    'LabourUK': ': Left_leaning'
}

# Visualization Settings
VIZ_SETTINGS = {
    'dpi': 300,
    'figure_size': (15, 10),
    'style': 'whitegrid',
}

# News Source Bias Colors for Visualizations
BIAS_COLORS_MAP = {
    'left': (38/255, 70/255, 83/255, 0.7),
    'left-center': (42/255, 157/255, 143/255, 0.7),
    'neutral': (233/255, 196/255, 106/255, 0.7),
    'right-center': (244/255, 162/255, 97/255, 0.7),
    'right': (231/255, 111/255, 87/255, 0.7)
}

# Factual Reporting Labels
FACTUAL_REPORTING_MAP = {
    'high': 'High Facts',
    'mixed': 'Mixed Facts',
    'low': 'Low Facts'
}

def get_reddit_config():
    """
    Returns Reddit API configuration.
    Raises ValueError if required credentials are missing.
    """
    if not REDDIT_CONFIG['client_id'] or not REDDIT_CONFIG['client_secret']:
        raise ValueError(
            "Reddit API credentials not found. Please set REDDIT_CLIENT_ID and "
            "REDDIT_CLIENT_SECRET in your .env file. Copy .env.example to .env "
            "and fill in your credentials."
        )
    return REDDIT_CONFIG

def ensure_directories():
    """Ensure all required directories exist."""
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    RAW_DATA_DIR.mkdir(parents=True, exist_ok=True)

def get_db_connection_string():
    """Returns the SQLite database connection string."""
    return f'sqlite:///{DB_PATH}'

__all__ = [
    'PROJECT_ROOT',
    'DATA_DIR',
    'RAW_DATA_DIR',
    'DB_PATH',
    'REDDIT_CONFIG',
    'DEFAULT_SUBREDDITS',
    'COLLECTION_SETTINGS',
    'BIAS_MAP',
    'VIZ_SETTINGS',
    'BIAS_COLORS_MAP',
    'FACTUAL_REPORTING_MAP',
    'get_reddit_config',
    'ensure_directories',
    'get_db_connection_string',
]