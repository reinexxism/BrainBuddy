from fastapi import APIRouter
from pydantic import BaseModel
from typing import List

router = APIRouter()

class Ranking(BaseModel):
  rank: int
  nickname: str
  score: float
  sessions: int
  trend: str

@router.get("/rankings", response_model=List[Ranking])
def get_ranking():
  return [
    {"rank": 1, "nickname": "Player1", "score": 1500.0, "sessions": 10, "trend": "up"},
    {"rank": 2, "nickname": "Player2", "score":  1450.0, "sessions": 8, "trend": "up"},
    {"rank": 3, "nickname": "Player3", "score": 1400.0, "sessions": 12, "trend": "down"},
    {"rank": 4, "nickname": "Player4", "score": 1350.0, "sessions": 5, "trend": "up"},
    {"rank": 5, "nickname": "Player5", "score": 1300.0, "sessions": 7, "trend": "down"},
    {"rank": 6, "nickname": "Player6", "score": 1250.0, "sessions": 6, "trend": "up"}
  ]