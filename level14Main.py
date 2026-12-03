# work of Spencer Kemp

import requests
import pandas
from bs4 import BeautifulSoup
from urllib.parse import urljoin
from level14Class import TeamSeason

url = "https://www.scrapethissite.com/pages/forms/"
response = requests.get(url, timeout=10)
response.raise_for_status()

soup = BeautifulSoup(response.text, "html.parser")

teams_list = []
hockey_teams = soup.select("tr.team")

for i in hockey_teams:

    team_name = i.select_one("td.name").get_text(strip=True)
    
    year = i.select_one("td.year").get_text(strip=True)
    
    wins = i.select_one("td.wins").get_text(strip=True)

    losses = i.select_one("td.losses").get_text(strip=True)

    overtime_losses = i.select_one("td.ot-losses").get_text(strip=True)

    win_percentage = i.select_one("td.pct").get_text(strip=True)

    goals_for = i.select_one("td.gf").get_text(strip=True)
    
    goals_against = i.select_one("td.ga").get_text(strip=True)

    team = TeamSeason(
        team_name,
        year,
        wins,
        losses,
        overtime_losses,
        win_percentage,
        goals_for,
        goals_against
    )

    teams_list.append(team)
print(teams_list)