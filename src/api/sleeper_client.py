"""
Sleeper Fantasy Football API Client
"""
from .base_client import BaseFantasyClient
import json


class SleeperClient(BaseFantasyClient):
    """Sleeper API client for fantasy football data"""
    
    def __init__(self, league_id: str = None):
        """
        Initialize Sleeper client
        
        Args:
            league_id (str, optional): Sleeper league ID
        """
        super().__init__()
        self.base_url = "https://api.sleeper.app/v1"
        self.league_id = league_id
        
    def get_league_info(self) -> dict:
        """Get basic league information"""
        if not self.league_id:
            raise ValueError("League ID is required for this operation")
            
        url = f"{self.base_url}/league/{self.league_id}"
        return self._make_request(url)
    
    def get_roster(self, roster_id: str) -> dict:
        """Get a specific team's roster"""
        url = f"{self.base_url}/roster/{roster_id}"
        return self._make_request(url)
    
    def get_matchups(self, week: int) -> dict:
        """Get matchups for a specific week"""
        if not self.league_id:
            raise ValueError("League ID is required for this operation")
            
        url = f"{self.base_url}/league/{self.league_id}/matchups/{week}"
        return self._make_request(url)
    
    def get_free_agents(self, week: int) -> dict:
        """Get available free agents"""
        url = f"{self.base_url}/players/nfl"
        return self._make_request(url)
    
    def get_player_info(self, player_id: str) -> dict:
        """Get detailed information about a specific player"""
        url = f"{self.base_url}/player/{player_id}"
        return self._make_request(url)
    
    def get_league_users(self) -> dict:
        """Get all users in the league"""
        if not self.league_id:
            raise ValueError("League ID is required for this operation")
            
        url = f"{self.base_url}/league/{self.league_id}/users"
        return self._make_request(url)
    
    def get_state(self) -> dict:
        """Get current league state"""
        url = f"{self.base_url}/state/nfl"
        return self._make_request(url)