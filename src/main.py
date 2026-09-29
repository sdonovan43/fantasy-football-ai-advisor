#!/usr/bin/env python3
"""
Main entry point for Fantasy Football AI Advisor
"""
import os
import sys
from src.advisor.main_advisor import FantasyFootballAdvisor


def main():
    """Main function to run the fantasy football advisor"""
    
    # Check if we have the basic requirements
    print("Starting Fantasy Football AI Advisor...")
    
    # Example usage - this shows how to set up the advisor
    # For actual use, you would provide proper credentials
    
    # Initialize the advisor with ESPN
    try:
        advisor = FantasyFootballAdvisor(
            platform="espn",
            league_id="123456",
            swid="your_swid_here",
            espn_s2="your_espn_s2_here"
        )
        
        # Get weekly analysis
        week_analysis = advisor.get_weekly_analysis(week=1)
        
        print("Week Analysis Completed")
        print(f"Analysis timestamp: {week_analysis['timestamp']}")
        
    except Exception as e:
        print(f"Error initializing advisor: {str(e)}")
        sys.exit(1)
    
    print("Fantasy Football AI Advisor initialized successfully!")


if __name__ == "__main__":
    main()