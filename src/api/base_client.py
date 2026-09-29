"""
Base API Client for Fantasy Football Platforms
"""
import requests
import asyncio
from typing import Dict, Any, Optional
import time


class BaseFantasyClient:
    """Base class for fantasy football API clients"""
    
    def __init__(self, api_key: Optional[str] = None):
        self.api_key = api_key
        self.session = requests.Session()
        self.base_url = ""
        
    def _make_request(self, url: str, params: Optional[Dict] = None) -> Dict[str, Any]:
        """
        Make a request to the API
        
        Args:
            url (str): The URL to make the request to
            params (dict, optional): Query parameters for the request
            
        Returns:
            dict: Response data from the API
        """
        try:
            response = self.session.get(url, params=params)
            response.raise_for_status()
            return response.json()
        except requests.exceptions.RequestException as e:
            raise Exception(f"API request failed: {str(e)}")
    
    def _async_request(self, url: str, params: Optional[Dict] = None) -> Dict[str, Any]:
        """
        Make an asynchronous API request
        
        Args:
            url (str): The URL to make the request to
            params (dict, optional): Query parameters for the request
            
        Returns:
            dict: Response data from the API
        """
        try:
            # This is a minimal async implementation - in practice,
            # you'd use aiohttp for real async requests
            response = self.session.get(url, params=params)
            response.raise_for_status()
            return response.json()
        except requests.exceptions.RequestException as e:
            raise Exception(f"Async API request failed: {str(e)}")