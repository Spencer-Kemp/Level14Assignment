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
        self.wins = wins
        self.losses = losses
        self.overtime_losses = overtime_losses
        self.win_percentage = win_percentage
        self.goals_for = goals_for
        self.goals_against = goals_against