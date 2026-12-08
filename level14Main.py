# work of Spencer Kemp

import requests
import pandas
from bs4 import BeautifulSoup
from urllib.parse import urljoin
from level14Class import TeamSeason

url = "https://www.scrapethissite.com/pages/forms/"

page_number = 1
teams_list = []

while True:
    response = requests.get(url, params={"page_num" : page_number}, timeout=10)
    response.raise_for_status()

    soup = BeautifulSoup(response.text, "html.parser")

    
    hockey_teams = soup.select("tr.team")

    if not hockey_teams:
        break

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
        
    page_number += 1

print(f"teams scrapped {len(teams_list)}")
print(teams_list[0].goal_differential())
print(teams_list[0].winning_record())

print(teams_list[0].make_dictionary())

team_dictionary = []
for i in teams_list:
    dict = i.make_dictionary()
    team_dictionary.append(dict)

print(team_dictionary)    

pd = pandas.DataFrame(team_dictionary)
print(pd)