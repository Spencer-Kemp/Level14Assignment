# work of Spencer Kemp

import requests
import pandas as pd
from bs4 import BeautifulSoup
from urllib.parse import urljoin
from level14Class import TeamSeason

url = "https://www.scrapethissite.com/pages/forms/"

page_number = 1
teams_list = []

#allows the code to move to the next page
while True:
    response = requests.get(url, params={"page_num" : page_number}, timeout=10)
    response.raise_for_status()

    soup = BeautifulSoup(response.text, "html.parser")

    
    hockey_teams = soup.select("tr.team")
    #goes until it can't find any more teams
    if not hockey_teams:
        break
    #creates an instance of the TeamSeason class for as many teams there are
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

#turns the list into a dictionary with a method
team_dictionary = []
for i in teams_list:
    dict = i.make_dictionary()
    team_dictionary.append(dict)

#finds the number of teams with a winning record
winning_teams = 0
for i in teams_list:
    if i.winning_record() == True:
            winning_teams += 1

#finds the team with the most wins
most_wins = 0
most_wins_team = None
for i in team_dictionary:
     if i["Wins"] > most_wins:
          most_wins = i["Wins"]
          most_wins_team = i

#finds the team with the highest win percentage
highest_win_percentage = 0
team_percent = None
for i in team_dictionary:
     if i["Win Percentage"] > highest_win_percentage:
        highest_win_percentage = i["Win Percentage"]
        team_percent = i

#finds the team with the highest goal differential
highest_goal_dif = 0
team_dif = None
for i in team_dictionary:
     if i["Goal Differential"] > highest_goal_dif:
          highest_goal_dif = i["Goal Differential"]
          team_dif = i
     
team_display = pd.DataFrame(team_dictionary)

#adds the data from the website into a csv file
team_display.to_csv("hockey_team_statistics.csv", index=False)

#prints the hockey season summary
print("Hockey Seasons Summary")
print("\n"f"Amount Of Records: {len(teams_list)}")
print("\n"f"Number Of Teams With Winning Records: {winning_teams}")
print("\n"f"Team With The Most Wins: {most_wins_team["Team Name"]} ({most_wins_team["Year"]})")
print("\n"f"Team With Highest Win Percentage: {team_percent["Team Name"]} ({team_percent["Year"]})")
print("\n"f"Team With The Greatest Goal Differential: {team_dif["Team Name"]} ({team_dif["Year"]})")