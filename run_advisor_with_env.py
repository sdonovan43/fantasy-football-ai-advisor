# save as run_advisor_with_env.py
import os
from dotenv import load_dotenv
from src.advisor.main_advisor import FantasyFootballAdvisor

# Load environment variables from .env file
load_dotenv()

# Get credentials from environment
league_id = os.getenv('ESPN_LEAGUE_ID')
swid = os.getenv('ESPN_SWID') 
espn_s2 = os.getenv('ESPN_S2')

# Create advisor with credentials
advisor = FantasyFootballAdvisor(
    platform="espn",
    league_id=league_id,
    swid=swid,
    espn_s2=espn_s2
)

# Run weekly analysis
print("Running fantasy football analysis with your credentials...")
analysis = advisor.get_weekly_analysis()
print(f"Status: {analysis['status']}")
print(f"Week: {analysis['week']}")
print("Analysis completed successfully!")
