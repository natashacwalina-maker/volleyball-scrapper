import requests
from bs4 import BeautifulSoup
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time
import json
from datetime import datetime
import sys

class VolleyballTournamentScraper:
    def __init__(self):
        self.headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        }
        self.tournaments = []
    
    def scrape_advanced_events_systems(self, team_name):
        """
        Scrape tournaments from Advanced Event Systems for a specific team
        """
        print(f"🔍 Scraping Advanced Event Systems for team: {team_name}...")
        try:
            url = "https://www.advancedeventsystems.com/events"
            response = requests.get(url, headers=self.headers, timeout=10)
            response.raise_for_status()
            
            soup = BeautifulSoup(response.text, 'html.parser')
            
            # Look for event containers
            events = soup.find_all('div', class_=['event', 'tournament', 'event-card'])
            
            if not events:
                events = soup.find_all('tr', class_='event-row')
            
            found_count = 0
            for event in events:
                try:
                    # Extract event details
                    title = event.find(['h3', 'h4', 'a', 'span'], class_=['title', 'event-name', 'name'])
                    date = event.find(['span', 'div'], class_=['date', 'event-date', 'start-date'])
                    location = event.find(['span', 'div'], class_=['location', 'venue'])
                    link = event.find('a', href=True)
                    
                    if title:
                        event_title = title.get_text(strip=True)
                        
                        # Check if team name is in the event title
                        if team_name.lower() in event_title.lower():
                            tournament = {
                                'source': 'Advanced Event Systems',
                                'title': event_title,
                                'date': date.get_text(strip=True) if date else 'N/A',
                                'location': location.get_text(strip=True) if location else 'N/A',
                                'url': link['href'] if link else url,
                                'scraped_at': datetime.now().isoformat()
                            }
                            self.tournaments.append(tournament)
                            found_count += 1
                
                except Exception as e:
                    continue
            
            print(f"✅ Found {found_count} tournaments for {team_name}")
        
        except Exception as e:
            print(f"❌ Error scraping Advanced Event Systems: {e}")
    
    def scrape_tm2sign(self, team_name):
        """
        Scrape tournaments from tm2sign for a specific team using Selenium
        """
        print(f"🔍 Scraping TM2Sign for team: {team_name}...")
        driver = None
        try:
            url = "https://tm2sign.com/app/events"
            
            # Use Selenium for dynamic content
            options = webdriver.ChromeOptions()
            options.add_argument('--start-maximized')
            options.add_argument('--disable-notifications')
            # Uncomment for headless mode (no browser window)
            # options.add_argument('--headless')
            
            driver = webdriver.Chrome(options=options)
            driver.get(url)
            
            # Wait for events to load
            wait = WebDriverWait(driver, 10)
            try:
                wait.until(EC.presence_of_all_elements_located((By.CLASS_NAME, 'event')))
            except:
                print("  ⚠️  Could not load events, checking for alternative selectors...")
            
            time.sleep(3)  # Additional wait for full load
            
            soup = BeautifulSoup(driver.page_source, 'html.parser')
            
            # Look for event containers
            events = soup.find_all('div', class_=['event', 'event-item', 'tournament-card'])
            
            found_count = 0
            for event in events:
                try:
                    # Extract event details
                    title = event.find(['h2', 'h3', 'h4', 'a'], class_=['name', 'title', 'event-name'])
                    date = event.find(['span', 'div'], class_=['date', 'start-date', 'when'])
                    status = event.find(['span', 'div'], class_=['status', 'event-status'])
                    link = event.find('a', href=True)
                    
                    if title:
                        event_title = title.get_text(strip=True)
                        
                        # Check if team name is in the event title
                        if team_name.lower() in event_title.lower():
                            tournament = {
                                'source': 'TM2Sign',
                                'title': event_title,
                                'date': date.get_text(strip=True) if date else 'N/A',
                                'status': status.get_text(strip=True) if status else 'Active',
                                'url': link['href'] if link else url,
                                'scraped_at': datetime.now().isoformat()
                            }
                            self.tournaments.append(tournament)
                            found_count += 1
                
                except Exception as e:
                    continue
            
            print(f"✅ Found {found_count} tournaments for {team_name}")
        
        except Exception as e:
            print(f"❌ Error scraping TM2Sign: {e}")
        
        finally:
            if driver:
                driver.quit()
    
    def get_team_tournaments(self, team_name):
        """
        Get all tournaments for a specific team from both sources
        """
        if not team_name or team_name.strip() == "":
            print("❌ Error: Team name cannot be empty!")
            return []
        
        print(f"\n{'='*80}")
        print(f"🏆 Fetching tournaments for team: {team_name}")
        print(f"{'='*80}\n")
        
        self.tournaments = []
        
        # Scrape both sources
        self.scrape_advanced_events_systems(team_name)
        self.scrape_tm2sign(team_name)
        
        return self.tournaments
    
    def display_tournaments(self):
        """
        Display tournaments in a formatted table
        """
        if not self.tournaments:
            print("\n❌ No tournaments found!")
            return
        
        print("\n" + "="*100)
        print(f"{'TOURNAMENT':<50} {'DATE':<20} {'SOURCE':<15}")
        print("="*100)
        
        for idx, tournament in enumerate(self.tournaments, 1):
            print(f"{tournament['title']:<50} {tournament['date']:<20} {tournament['source']:<15}")
        
        print("="*100)
        print(f"Total Tournaments Found: {len(self.tournaments)}\n")
    
    def save_to_json(self, filename='tournaments.json'):
        """
        Save scraped tournaments to JSON file
        """
        with open(filename, 'w') as f:
            json.dump(self.tournaments, f, indent=2)
        print(f"💾 Tournaments saved to {filename}")
    
    def display_details(self):
        """
        Display detailed tournament information
        """
        if not self.tournaments:
            print("\n❌ No tournaments found!")
            return
        
        print("\n" + "="*100)
        print("DETAILED TOURNAMENT INFORMATION")
        print("="*100 + "\n")
        
        for idx, tournament in enumerate(self.tournaments, 1):
            print(f"Tournament #{idx}")
            print(f"  Title:     {tournament['title']}")
            print(f"  Date:      {tournament['date']}")
            print(f"  Location:  {tournament.get('location', 'N/A')}")
            print(f"  Status:    {tournament.get('status', 'N/A')}")
            print(f"  Source:    {tournament['source']}")
            print(f"  URL:       {tournament['url']}")
            print(f"  Scraped:   {tournament['scraped_at']}")
            print("-" * 100 + "\n")


def main():
    """
    Main function to handle user input and execute scraper
    """
    print("="*80)
    print("🏐 VOLLEYBALL TOURNAMENT SCRAPER 🏐")
    print("="*80 + "\n")
    
    # Get team name from user input or command line argument
    if len(sys.argv) > 1:
        team_name = " ".join(sys.argv[1:])
    else:
        team_name = input("Enter team name to search for: ").strip()
    
    if not team_name:
        print("❌ Error: Please provide a team name!")
        sys.exit(1)
    
    # Initialize scraper and get tournaments
    scraper = VolleyballTournamentScraper()
    tournaments = scraper.get_team_tournaments(team_name)
    
    # Display results
    scraper.display_tournaments()
    
    # Ask if user wants to see details
    if tournaments:
        show_details = input("Would you like to see detailed information? (yes/no): ").strip().lower()
        if show_details in ['yes', 'y']:
            scraper.display_details()
        
        # Ask if user wants to save to file
        save_file = input("Would you like to save tournaments to a JSON file? (yes/no): ").strip().lower()
        if save_file in ['yes', 'y']:
            filename = f"{team_name}_tournaments.json"
            scraper.save_to_json(filename)


if __name__ == "__main__":
    main()
