    def calculate_matchup_difficulty(self, 
                                   home_team_defense: Dict,
                                   away_team_offense: Dict,
                                   week: int = None) -> float:
        """
        Calculate matchup difficulty score
        
        Args:
            home_team_defense (dict): Defense statistics for the home team
            away_team_offense (dict): Offense statistics for the visiting team  
            week (int, optional): Current week for context
            
        Returns:
            float: Matchup difficulty score (0-100)
        """
        # Base defensive rating (0-100 scale)
        defense_rating = home_team_defense.get('overall_rating', 50.0)
        
        # Factor in the offense's weakness against this defense type
        offense_weakness = away_team_offense.get('weakness_against_defense', 0.0)
        
        # Consider weather impact if available (0 = good weather, 100 = poor weather)
        weather_impact = self._calculate_weather_impact(home_team_defense, week)
        
        # Consider current usage trends 
        usage_impact = self._calculate_usage_trend_impact(away_team_offense)
        
        # Calculate final score
        difficulty_score = (
            defense_rating * 0.4 +
            offense_weakness * 0.3 +
            weather_impact * 0.2 + 
            usage_impact * 0.1
        )
        
        return min(max(difficulty_score, 0), 100)
    
    def _calculate_weather_impact(self, defense_data: Dict, week: int) -> float:
        """
        Calculate weather impact on matchup
        
        Args:
            defense_data (dict): Defense statistics for the team
            week (int): Current week
            
        Returns:
            float: Weather impact score (0-100)
        """
        if self.weather_data is None or week is None:
            return 0.0
            
        # Find weather data for this week
        week_weather = self.weather_data.get(week, {})
        
        # Get the team's home stadium weather conditions 
        stadium = defense_data.get('stadium', '')
        temperature = week_weather.get('temperature', 70)
        precipitation = week_weather.get('precipitation', 0) 
        
        # Weather impacts based on conditions
        temp_impact = abs(temperature - 70) * 0.5  # Optimal temp is around 70°F
        precip_impact = min(precipitation * 2, 100)  # 2 points per percent precipitation
        
        return min(temp_impact + precip_impact, 100)
    
    def _calculate_usage_trend_impact(self, offense_data: Dict) -> float:
        """
        Calculate impact of usage trends on matchup
        
        Args:
            offense_data (dict): Offense statistics
            
        Returns:
            float: Usage trend impact score (0-100)
        """
        # This would analyze how the offense's current playing style affects matchups
        usage_trend = offense_data.get('usage_trend', 0.5)  # 0.5 is baseline
        
        # If offense is highly dependent on running, pass defense has more impact
        # If offense is heavily passing, pass defense more important
        if offense_data.get('is_passing_oriented', False):
            return usage_trend * 50  # Pass-oriented offenses are more impacted by pass defense
        else:
            return usage_trend * 50  # Running-oriented offenses affected by run defense