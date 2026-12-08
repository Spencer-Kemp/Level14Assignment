# work of Spencer Kemp

class TeamSeason:
    def __init__(
        self,
        team_name,
        year,
        wins,
        losses,
        overtime_losses,
        win_percentage,
        goals_for,
        goals_against
    ):
        self.team_name = team_name
        self.year = year
        self.wins = int(wins)
        self.losses = int(losses)
        self.overtime_losses = overtime_losses
        self.win_percentage = float(win_percentage)
        self.goals_for = int(goals_for)
        self.goals_against = int(goals_against)

    def goal_differential(self):
        return self.goals_for - self.goals_against

    def winning_record(self):
        if self.wins > self.losses:
            return True
        else:
            return False
        
    def make_dictionary(self):
        return {
           "Team Name" : self.team_name,
           "Year" : self.year,
           "Wins" : self.wins,
           "Losses" : self.losses,
           "Overtime Losses" : self.overtime_losses,
           "Win Percentage" : self.win_percentage,
           "Goals For" : self.goals_for,
           "Goals Against" : self.goals_against,
           "Goal Differential" : self.goal_differential(),
           "Winning Record" : self.winning_record()
        }