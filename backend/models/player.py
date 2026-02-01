from pydantic import BaseModel

class Player(BaseModel):
    id: int
    team: str
    x: float
    y: float