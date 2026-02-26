from pydantic import BaseModel
from typing import List, Optional

# --- Learning Module ---
class QuizScore(BaseModel):
    module_id: str
    score: int
    total_questions: int

class UserProgress(BaseModel):
    current_level: int
    unlocked_modules: List[str]

# --- Prediction Playground ---
class StockPrediction(BaseModel):
    ticker: str
    price_direction: str  # "UP" or "DOWN"
    time_horizon: str     # e.g., "1D", "1W"
    user_price_target: float

# --- Portfolio Analyzer ---
class StockHolding(BaseModel):
    ticker: str
    quantity: int
    avg_price: float

class PortfolioRequest(BaseModel):
    holdings: List[StockHolding]