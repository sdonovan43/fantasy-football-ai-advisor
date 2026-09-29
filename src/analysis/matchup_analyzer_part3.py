    def get_matchup_analysis(self, 
                           offense_team: Dict,
                           defense_team: Dict,
                           week: int = None) -> Dict:
        """
        Comprehensive matchup analysis
        
        Args:
            offense_team (dict): Offense information  
            defense_team (dict): Defense information
            week (int, optional): Current week
            
        Returns:
            dict: Detailed matchup analysis report
        """
        difficulty = self.calculate_matchup_difficulty(
            defense_team['defense'], 
            offense_team['offense'], 
            week
        )
        
        # Additional analytical components
        impact_factors = {
            'defensive_rating': defense_team['defense'].get('overall_rating', 50),
            'offense_weakness': offense_team['offense'].get('weakness_against_defense', 0),
            'weather_impact': self._calculate_weather_impact(defense_team['defense'], week),
            'usage_trend_impact': self._calculate_usage_trend_impact(offense_team['offense'])
        }
        
        return {
            'difficulty_score': difficulty,
            'risk_level': self._get_risk_level(difficulty),
            'analysis_factors': impact_factors,
            'recommendations': self._generate_recommendations(difficulty)
        }
    
    def _get_risk_level(self, score: float) -> str:
        """Convert difficulty score to risk level"""
        if score <= 30:
            return "Low Risk"
        elif score <= 60:
            return "Moderate Risk" 
        elif score <= 80:
            return "High Risk"
        else:
            return "Very High Risk"
    
    def _generate_recommendations(self, difficulty: float) -> List[str]:
        """Generate recommendations based on matchup difficulty"""
        recommendations = []
        
        if difficulty <= 30:
            recommendations.append("Safe to start your high-value players")
        elif difficulty <= 60:
            recommendations.append("Consider benching some players, especially those vulnerable against this defense")
        elif difficulty <= 80:
            recommendations.append("Be very selective about lineups - prioritize defensive struggles")
        else:
            recommendations.append("Extreme caution with lineup decisions")
            recommendations.append("Look for waiver wire pickups who can exploit this matchup")
            
        return recommendations