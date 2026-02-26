from fastapi import APIRouter, Depends
from app.services.news_iq import analyze_news_impact

router = APIRouter(prefix="/ai-advisor", tags=["AI Advisor"])

@router.post("/analyze-news")
async def get_news_intelligence(news_data: dict):
    # news_data expects {"title": "...", "summary": "..."}
    title = news_data.get("title", "")
    summary = news_data.get("summary", "")
    
    analysis = analyze_news_impact(title, summary)
    return analysis