from fastapi import APIRouter, HTTPException, Depends
from app.database import users_col
from pydantic import BaseModel
from typing import List

router = APIRouter(prefix="/learning", tags=["Learning Module"])

class QuizSubmission(BaseModel):
    email: str
    module_name: str
    score: int

@router.post("/update-progress")
async def update_progress(submission: QuizSubmission):
    # User ko dhundna
    user = await users_col.find_one({"email": submission.email})
    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    # Level logic: Har 100 points par level up
    new_xp = user.get("xp", 0) + submission.score
    new_level = (new_xp // 100) + 1

    await users_col.update_one(
        {"email": submission.email},
        {"$set": {"xp": new_xp, "level": new_level}}
    )

    return {
        "status": "Progress Saved",
        "current_xp": new_xp,
        "current_level": new_level
    }

@router.get("/modules/{level}")
async def get_unlocked_modules(level: int):
    # Level ke hisaab se content return karna
    modules = {
        1: ["Basics of Stock Market", "Intro to Candlesticks"],
        2: ["Technical Analysis", "RSI & MACD"],
        3: ["Advanced Option Chain", "Institutional Trading"]
    }
    return {"unlocked": modules.get(level, ["Basics of Stock Market"])}