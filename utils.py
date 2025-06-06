"""
Utility functions for the YouTube Video Question Answering System.
Contains common functionality used across modules.
"""
from dotenv import load_dotenv
import os

def load_api_key():
    """Load Google API key from environment variables."""
    load_dotenv()  # Load environment variables from .env
    api_key = os.getenv("GOOGLE_API_KEY")
    
    if not api_key:
        raise ValueError("GOOGLE_API_KEY is not set in the .env file.")
    
    return api_key
