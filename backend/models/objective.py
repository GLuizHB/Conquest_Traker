from pydantic import BaseModel

class Objective(BaseModel):
    id: str
    x: float
    y: float
    radius: float
    owner: str = "NEUTRAL"