"""
Data loading utilities for Fantasy Football AI Advisor
"""
import pandas as pd
import json
import os
from typing import Dict, Any


class DataCache:
    """Caching system for fantasy football data"""
    
    def __init__(self, cache_dir: str = "data/cache"):
        self.cache_dir = cache_dir
        os.makedirs(cache_dir, exist_ok=True)
    
    def load_data(self, filename: str) -> Dict[str, Any]:
        """Load cached data"""
        filepath = os.path.join(self.cache_dir, filename)
        try:
            with open(filepath, 'r') as f:
                return json.load(f)
        except FileNotFoundError:
            return {}
    
    def save_data(self, filename: str, data: Dict[str, Any]):
        """Save data to cache"""
        filepath = os.path.join(self.cache_dir, filename)
        with open(filepath, 'w') as f:
            json.dump(data, f, indent=2)
    
    def clear_cache(self):
        """Clear all cached data"""
        for file in os.listdir(self.cache_dir):
            os.remove(os.path.join(self.cache_dir, file))


class DataProcessor:
    """Utility class for processing fantasy football data"""
    
    @staticmethod
    def process_defense_stats(df: pd.DataFrame) -> pd.DataFrame:
        """Process defensive statistics into useful rankings"""
        # This would be expanded with actual logic to rank defenses
        return df
    
    @staticmethod
    def process_weather_forecast(df: pd.DataFrame) -> pd.DataFrame:
        """Process weather forecast data"""
        # This would be expanded with actual logic to interpret weather data
        return df
    
    @staticmethod
    def merge_player_data(players_data: list, projections_data: list) -> list:
        """Merge player data with projections"""
        # This would be expanded with actual merging logic
        return players_data