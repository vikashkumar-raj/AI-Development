from fastapi import APIRouter
import random

router = APIRouter(prefix="/market", tags=["Market Data"])

@router.get("/ticker/{symbol}")
async def get_ticker_data(symbol: str):
    # Real world mein yahan Yahoo Finance ya Alpha Vantage API call hogi
    # Filhaal hum institutional terminal feel ke liye mock data bhej rahe hain
    current_price = random.uniform(150, 2500)
    change = random.uniform(-5, 5)
    
    return {
        "symbol": symbol.upper(),
        "price": round(current_price, 2),
        "change_percent": f"{round(change, 2)}%",
        "volume": "1.2M",
        "market_status": "OPEN" if random.choice([True, False]) else "CLOSED"
    }

@router.get("/trending")
async def get_trending_stocks():
    # Trending stocks ki list
    stocks = ["RELIANCE", "TATASTEEL", "NVIDIA", "AAPL", "TSLA"]
    return [{"symbol": s, "price": round(random.uniform(100, 500), 2)} for s in stocks]