"""
ESPN Fantasy Football API Client
"""
from .base_client import BaseFantasyClient
import os


class ESPNClient(BaseFantasyClient):
    """ESPN API client for fantasy football data"""
    
    def __init__(self, league_id: str, swid: str, espn_s2: str):
        """
        Initialize ESPN client
        
        Args:
            league_id (str): ESPN league ID
            swid (str): ESPN SWID cookie value
            espn_s2 (str): ESPN S2 cookie value
        """
        super().__init__()
        self.league_id = league_id
        self.base_url = "https://fantasy.espn.com/apis/v3/games/ffl"
        
        # Set cookies for authentication
        if swid and espn_s2:
            self.session.cookies.set("SWID", swid)
            self.session.cookies.set("espn_s2", espn_s2)
    
    def get_league_info(self) -> dict:
        """Get basic league information"""
        url = f"{self.base_url}/league/{self.league_id}"
        params = {
            "view": "mSettings"
        }
        return self._make_request(url, params)
    
    def get_roster(self, team_id: str) -> dict:
        """Get a specific team's roster"""
        url = f"{self.base_url}/league/{self.league_id}/teams/{team_id}"
        params = {
            "view": "mRoster"
        }
        return self._make_request(url, params)
    
    def get_matchups(self) -> dict:
        """Get current week's matchups"""
        url = f"{self.base_url}/league/{self.league_id}"
        params = {
            "view": "mMatchup"
        }
        return self._make_request(url, params)
    
    def get_free_agents(self) -> dict:
        """Get available free agents"""
        url = f"{self.base_url}/league/{self.league_id}"
        params = {
            "view": "kona_player_info"
        }
        return self._make_request(url, params)
    
    def get_player_details(self, player_id: str) -> dict:
        """Get detailed information about a specific player"""
        url = f"{self.base_url}/player/{player_id}"
        params = {
            "view": "kona_player_info"
        }
        return self._make_request(url, params)