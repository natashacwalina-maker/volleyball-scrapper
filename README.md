# Volleyball Tournament Scraper

A Python-based web scraper to find volleyball tournaments for a specific team from Advanced Event Systems and TM2Sign.

## Features

- 🔍 Search for tournaments by team name
- 📊 Scrapes from multiple event platforms:
  - Advanced Event Systems (advancedeventsystems.com)
  - TM2Sign (tm2sign.com)
- 💾 Save results to JSON file
- 📋 Display formatted tournament information
- 🖥️ Command-line interface with interactive prompts

## Requirements

- Python 3.7+
- `requests`
- `beautifulsoup4`
- `selenium`
- Chrome/Chromium browser and ChromeDriver

## Installation

1. Clone the repository:
```bash
git clone https://github.com/natashacwalina-maker/volleyball-scrapper.git
cd volleyball-scrapper
```

2. Install dependencies:
```bash
pip install requests beautifulsoup4 selenium
```

3. Download ChromeDriver from [https://chromedriver.chromium.org/](https://chromedriver.chromium.org/) or install via webdriver-manager:
```bash
pip install webdriver-manager
```

Then update the script to use webdriver-manager:
```python
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.service import Service

driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
```

## Usage

### Interactive Mode
```bash
python scraper.py
```
Then enter the team name when prompted.

### Command Line Arguments
```bash
python scraper.py "Your Team Name"
```

### Example
```bash
python scraper.py "My Volleyball Club"
```

## Output

The scraper will display:
- 📋 A formatted table of all tournaments found
- 🔗 Links to each tournament
- 📅 Tournament dates and locations
- 💾 Option to save results to JSON file

## Example Output

```
================================================================================
🏐 VOLLEYBALL TOURNAMENT SCRAPER 🏐
================================================================================

🏆 Fetching tournaments for team: Team A

🔍 Scraping Advanced Event Systems for team: Team A...
✅ Found 3 tournaments for Team A
🔍 Scraping TM2Sign for team: Team A...
✅ Found 2 tournaments for Team A

====================================================================================================
TOURNAMENT                                     DATE                 SOURCE         
====================================================================================================
Team A Invitational 2026                       March 15, 2026       Advanced Event Systems
Team A Regional Championship                   April 10, 2026       TM2Sign
Team A Spring Tournament                       May 3, 2026          Advanced Event Systems
```

## Notes

- The script respects website Terms of Service and includes proper delays
- Results are filtered to only show tournaments matching the team name
- Some websites may require authentication or have rate limiting
- CSS selectors may need adjustment if website structure changes

## Troubleshooting

- **Chrome Driver Issues**: Make sure ChromeDriver version matches your Chrome browser version
- **No Results Found**: Team name might not be listed exactly - try variations
- **Connection Timeout**: Check your internet connection or try again later
- **Selector Not Found**: Website structure may have changed - update CSS selectors in the code

## Contributing

Feel free to submit issues or pull requests to improve the scraper!

## License

MIT License - see LICENSE file for details
