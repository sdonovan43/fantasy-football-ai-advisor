    def get_weekly_analysis(self, week: int = None) -> Dict:
        """
        Get comprehensive weekly analysis including matchups and recommendations
        
        Args:
            week (int, optional): Week number to analyze
            
        Returns:
            dict: Weekly analysis report
        """
        try:
            # Fetch league data
            if self.platform == "espn":
                matchups = self.client.get_matchups()
                roster_data = self._get_espn_roster_data()
            else:  # sleeper
                matchups = self.client.get_matchups(week)
                roster_data = self._get_sleeper_roster_data()
            
            # Analyze matchups
            matchup_analysis = []
            for matchup in matchups['schedule']:
                analysis = self.analyze_matchup(matchup)
                matchup_analysis.append({
                    'matchup_id': matchup['id'],
                    'teams': matchup['teams'],
                    'analysis': analysis
                })
                
            # Generate lineup recommendations
            recommendations = self.generate_recommendations(roster_data)
            
            return {
                'week': week,
                'matchups': matchup_analysis,
                'recommendations': recommendations,
                'timestamp': self._get_current_timestamp()
            }
            
        except Exception as e:
            raise Exception(f"Error in weekly analysis: {str(e)}")
    
    def analyze_matchup(self, matchup_data: Dict) -> Dict:
        """
        Analyze a single matchup
        
        Args:
            matchup_data (dict): Matchup data from API
            
        Returns:
            dict: Analysis of the matchup
        """
        # This would implement detailed matchup analysis 
        # with integration with defensive stats and weather
        
        home_defense = self._get_team_defense(matchup_data['home_team_id'])
        away_offense = self._get_team_offense(matchup_data['away_team_id'])
        
        return self.matchup_analyzer.get_matchup_analysis(
            offense_team=away_offense,
            defense_team=home_defense
        )
    
    def generate_recommendations(self, roster_data: Dict) -> Dict:
        """
        Generate lineup and waiver wire recommendations
        
        Args:
            roster_data (dict): Current team roster data
            
        Returns:
            dict: Recommendations including lineups and waiver targets
        """
        # Get free agents for waiver wire analysis
        if self.platform == "espn":
            free_agents = self.client.get_free_agents()
        else:
            free_agents = self.client.get_free_agents(1)  # Week 1 default
            
        # Optimize lineup with AI reasoning 
        optimization_result = self.lineup_optimizer.optimize_with_ai_reasoning(
            team_roster=roster_data['roster'],
            matchup_info={"analysis": "Detailed matchup analysis"},
            free_agents=free_agents
        )
        
        return {
            'lineup_optimization': optimization_result,
            'waiver_wire_analysis': free_agents[:10]  # Top 10 waiver wire players
        }
    
    def _get_espn_roster_data(self) -> Dict:
        """Get ESPN roster data"""
        # Placeholder implementation 
        return {"roster": []}
    
    def _get_sleeper_roster_data(self) -> Dict:
        """Get Sleeper roster data"""
        # Placeholder implementation
        return {"roster": []}
    
    def _get_team_defense(self, team_id: str) -> Dict:
        """Get defense stats for a specific team"""
        # This would be implemented with real defensive database integration
        return {
            "overall_rating": 50.0,
            "pass_defense_rating": 50.0,
            "run_defense_rating": 50.0,
            "stadium": "Generic Stadium"
        }
    
    def _get_team_offense(self, team_id: str) -> Dict:
        """Get offense stats for a specific team"""
        # This would be implemented with real offensive database integration
        return {
            "overall_rating": 50.0,
            "passing_attack_rating": 50.0,
            "running_attack_rating": 50.0,
            "weakness_against_defense": 0.0,
            "usage_trend": 0.5,
            "is_passing_oriented": False
        }
    
    def _get_current_timestamp(self) -> str:
        """Get current timestamp"""
        from datetime import datetime
        return datetime.now().isoformat()