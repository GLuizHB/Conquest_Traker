# services/game_engine.py

from models.match import Match
from services.conquest_rules import is_player_in_objective, determine_owner

class GameEngine:
    def __init__(self, match: Match):
        self.match = match

    def update_objectives(self):
        for objective in self.match.objectives.values():
            players_in_zone = []

            for player in self.match.players.values():
                if is_player_in_objective(player, objective):
                    players_in_zone.append(player)

            new_owner = determine_owner(players_in_zone)

            if new_owner != objective.owner:
                objective.owner = new_owner

    def update_score(self):
        for objective in self.match.objectives.values():
            if objective.owner in self.match.score:
                self.match.score[objective.owner] += 1
