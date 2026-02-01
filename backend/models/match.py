from typing import Dict
from models.player import Player
from models.objective import Objective

class Match:
    def __init__(self):
        self.players: Dict[int, Player] = {}
        self.objectives: Dict[str, Objective] = {}
        self.score = {
            "RED": 0,
            "BLUE": 0
        }