# Fantasy Football AI Advisor

An intelligent system that helps make better fantasy football predictions and moves week by week.

## Features

1. **Platform API Integration**: Connects to fantasy leagues (ESPN, Sleeper) to pull weekly matchup projections, current roster status, and available free agents.

2. **Matchup & Defense Ranking Analyzer**: Ingests defensive statistics, pass/run defense rankings, atmospheric weather forecasts, and usage trends to evaluate true match-up difficulty beyond basic projections.

3. **Smart Waiver & Lineup Optimizer**: Processes aggregated data and produces an actionable weekly digest with optimal starting lineups, high-upside bench swaps, and prioritized waiver wire targets with suggested FAAB bid percentages.

## System Architecture

```
fantasy-football-ai-advisor/
├── src/
│   ├── __init__.py
│   ├── api/
│   │   ├── __init__.py
│   │   ├── base_client.py
│   │   ├── espn_client.py
│   │   └── sleeper_client.py
│   ├── analysis/
│   │   ├── __init__.py
│   │   └── matchup_analyzer.py
│   ├── optimize/
│   │   ├── __init__.py
│   │   └── lineup_optimizer.py
│   ├── advisor/
│   │   ├── __init__.py
│   │   └── main_advisor.py
│   └── utils/
│       ├── __init__.py
│       └── data_loader.py
├── data/
│   └── cache/
├── requirements.txt
└── README.md
```

## Installation

1. Clone the repository
2. Create a virtual environment:
```bash
python -m venv venv
venv\Scripts\activate  # On Windows
# source venv/bin/activate  # On Linux/Mac
```
3. Install dependencies:
```bash
pip install -r requirements.txt
```

## Usage

```python
from src.advisor.main_advisor import FantasyFootballAdvisor

# Initialize the advisor with your platform and credentials
advisor = FantasyFootballAdvisor(
    platform="espn",
    league_id="YOUR_LEAGUE_ID",
    swid="YOUR_SWID_COOKIE",
    espn_s2="YOUR_ESPN_S2_COOKIE"
)

# Get weekly analysis
analysis = advisor.get_weekly_analysis(week=1)
```

## API Clients

- **ESPN Client**: Fetches data from ESPN Fantasy Football API
- **Sleeper Client**: Fetches data from Sleeper API

Both clients are designed for easy integration and include authentication handling.

## Data Analysis

The system analyzes:
- Defensive statistics and rankings
- Weather forecast impacts
- Usage trends
- Matchup difficulties beyond simple projections

## Optimization Engine

The lineup optimizer uses advanced algorithms to:
- Determine optimal starting lineups
- Suggest waiver wire targets
- Calculate FAAB bid percentages
- Provide actionable insights based on matchup difficulty

## Configuration

Configuration is handled through environment variables or direct initialization parameters.
