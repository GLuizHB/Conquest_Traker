# services/conquest_rules.py

import math
from models.player import Player
from models.objective import Objective


def is_player_in_objective(player: Player, objective: Objective) -> bool:
    distance = math.sqrt(
        (player.x - objective.x) ** 2 +
        (player.y - objective.y) ** 2
    )
    return distance <= objective.radius


def determine_owner(players_in_zone: list[Player]) -> str:
    teams = {player.team for player in players_in_zone}

    if len(teams) == 1:
        return teams.pop()

    if len(teams) > 1:
        return "CONTESTED"

    return "NEUTRAL"
