"""
Utility functions and helper classes for Fantasy Football AI Advisor
"""

from typing import Dict, List, Optional

class WeatherHelper:
    """Helper class for weather-related calculations and data processing"""
    
    @staticmethod
    def calculate_weather_impact(weather_conditions: Dict, 
                               venue_elevation: float,
                               humidity: float) -> float:
        """
        Calculate weather impact on player performance
        
        Args:
            weather_conditions (dict): Weather forecast data
            venue_elevation (float): Game venue elevation in feet
            humidity (float): Humidity percentage
            
        Returns:
            float: Weather impact factor (0-100)
        """
        impact = 0.0
        
        # Base on temperature extremes
        temp = weather_conditions.get('temperature', 72)
        if temp < 40 or temp > 85:
            impact += 15  # Significant impact for extreme temperatures
            
        # Humidity impact
        if humidity > 70:
            impact += 5  # Additional impact for high humidity
            
        # Elevation impact - affects running games more than passing
        if venue_elevation > 200:  # Above 200ft elevation
            impact += min(20, venue_elevation / 20.0)  # Linear increase based on elevation
            
        return min(100, impact)
    
    @staticmethod 
    def get_venue_info(team_data: Dict) -> Dict:
        """
        Extract venue information from team data
        
        Args:
            team_data (dict): Team data including schedule/venue info
            
        Returns:
            dict: Venue information with elevation and humidity
        """
        # Placeholder - actual implementation would extract from the team/schedule data structure
        return {
            "elevation": 0,  # Would be extracted from real venue data
            "humidity": 0,   # Would be extracted from real weather API or team data
            "name": team_data.get('location', 'Unknown')
        }