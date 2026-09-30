$testCode = @"
import sys
sys.path.insert(0, '.')
from src.advisor.main_advisor import FantasyFootballAdvisor
print('✅ SUCCESS: Import works!')
advisor = FantasyFootballAdvisor(platform='espn')
print('✅ SUCCESS: Advisor initialized!')
"@

$testCode | Out-File -FilePath test_advisor.py -Encoding ASCII