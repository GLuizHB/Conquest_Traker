from fastapi import FastAPI
from config import APP_NAME, VERSION
from models.player import Player

from models.match import Match
from models.objective import Objective
from services.game_engine import GameEngine

app = FastAPI(title=APP_NAME, version=VERSION)

# Estado global (v0.01)
match = Match()
engine = GameEngine(match)

# Objetivo de teste
match.objectives["A"] = Objective(
    id="A",
    x=10,
    y=10,
    radius=5
)

@app.get("/status")
def status():
    return {
        "app": APP_NAME,
        "version": VERSION,
        "status": "running"
    }

@app.get("/objectives")
def get_objectives():
    return match.objectives

@app.get("/score")
def get_score():
    return match.score

@app.post("/players/update")
def update_player(player: Player):
    match.players[player.id] = player

    engine.update_objectives()
    engine.update_score()

    return {
        "message": "Player updated",
        "player": player,
        "score": match.score,
        "objectives": match.objectives
    }
