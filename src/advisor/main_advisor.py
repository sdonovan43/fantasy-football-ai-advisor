"""
Main Fantasy Football AI Advisor Class
"""
from typing import Dict, List, Optional
from src.api.espn_client import ESPNClient
from src.api.sleeper_client import SleeperClient
from src.analysis.matchup_analyzer import MatchupAnalyzer
from src.optimize.lineup_optimizer import SmartLineupOptimizer


class FantasyFootballAdvisor:
    """Main AI advisor system for fantasy football decisions"""
    
    def __init__(self, platform: str = "espn", **kwargs):
        """
        Initialize the fantasy football advisor
        
        Args:
            platform (str): Platform to use ("espn" or "sleeper")
            **kwargs: Authentication parameters for the platform
        """
        self.platform = platform.lower()
        self.client = self._initialize_client(**kwargs)
        self.matchup_analyzer = MatchupAnalyzer()
        self.lineup_optimizer = SmartLineupOptimizer()
        self.config = kwargs
        
    def _initialize_client(self, **kwargs) -> object:
        """Initialize the appropriate API client"""
        if self.platform == "espn":
            return ESPNClient(
                league_id=kwargs.get('league_id'),
                swid=kwargs.get('swid'),
                espn_s2=kwargs.get('espn_s2')
            )
        elif self.platform == "sleeper":
            return SleeperClient(league_id=kwargs.get('league_id'))
        else:
            raise ValueError("Unsupported platform. Use 'espn' or 'sleeper'")