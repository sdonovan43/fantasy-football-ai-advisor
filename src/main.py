#!/usr/bin/env python3
"""
Main entry point for Fantasy Football AI Advisor
"""
import os
import sys
from dotenv import load_dotenv  # Add this import

# Load environment variables from .env file (this will work regardless of terminal settings)
load_dotenv()

from src.advisor.main_advisor import FantasyFootballAdvisor


def main():
    """Main function to run the fantasy football advisor"""
    
    # Check if we have the basic requirements
    print("Starting Fantasy Football AI Advisor...")
    
    # Debug: Show loaded environment variables
    league_id = os.getenv("ESPN_LEAGUE_ID")
    swid = os.getenv("ESPN_SWID") 
    espn_s2 = os.getenv("ESPN_S2")
    
    print(f"League ID from env: {league_id}")
    print(f"SWID present: {bool(swid)}")
    print(f"ESPN_S2 present: {bool(espn_s2)}")
    
    # Example usage - this shows how to set up the advisor
    try:
        if not all([league_id, swid, espn_s2]):
            print("WARNING: Some environment variables are missing!")
            print("Please check your .env file or make sure variables are set.")
            
        advisor = FantasyFootballAdvisor(
            platform="espn",
            league_id=league_id,
            swid=swid,
            espn_s2=espn_s2
        )
        
        # Get weekly analysis
        week_analysis = advisor.get_weekly_analysis(week=1)
        
        print("Week Analysis Completed")
        print(f"Analysis timestamp: {week_analysis['timestamp']}")
        
    except Exception as e:
        print(f"Error initializing advisor: {str(e)}")
        import traceback
        traceback.print_exc()
        sys.exit(1)
    
    print("Fantasy Football AI Advisor initialized successfully!")


if __name__ == "__main__":
    main()