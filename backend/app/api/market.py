"""
Market Data API Routes
"""
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
import random
from datetime import datetime

from app.core.database import get_db
from app.api.auth import get_current_user
from app.models.user import User

router = APIRouter()

# Mock stock data for demonstration
MOCK_STOCKS = [
    {"symbol": "600519.SH", "name": "贵州茅台", "base_price": 1700.0},
    {"symbol": "000858.SZ", "name": "五粮液", "base_price": 150.0},
    {"symbol": "601318.SH", "name": "中国平安", "base_price": 50.0},
    {"symbol": "600036.SH", "name": "招商银行", "base_price": 35.0},
    {"symbol": "000333.SZ", "name": "美的集团", "base_price": 60.0},
    {"symbol": "601888.SH", "name": "中国中免", "base_price": 80.0},
    {"symbol": "002415.SZ", "name": "海康威视", "base_price": 35.0},
    {"symbol": "600276.SH", "name": "恒瑞医药", "base_price": 45.0},
    {"symbol": "300750.SZ", "name": "宁德时代", "base_price": 200.0},
    {"symbol": "002594.SZ", "name": "比亚迪", "base_price": 250.0},
]

def generate_mock_quote(symbol: str, base_price: float) -> dict:
    """Generate mock real-time quote"""
    # Random price movement (-2% to +2%)
    change_ratio = random.uniform(-0.02, 0.02)
    current_price = base_price * (1 + change_ratio)
    
    return {
        "symbol": symbol,
        "current_price": round(current_price, 2),
        "open": round(base_price * random.uniform(0.98, 1.02), 2),
        "high": round(current_price * random.uniform(1.0, 1.03), 2),
        "low": round(current_price * random.uniform(0.97, 1.0), 2),
        "prev_close": round(base_price, 2),
        "change": round(current_price - base_price, 2),
        "change_ratio": round(change_ratio * 100, 2),
        "volume": random.randint(100000, 10000000),
        "amount": round(random.uniform(10000000, 1000000000), 2),
        "bid_price": round(current_price * 0.999, 2),
        "bid_volume": random.randint(100, 10000),
        "ask_price": round(current_price * 1.001, 2),
        "ask_volume": random.randint(100, 10000),
        "timestamp": datetime.now().isoformat()
    }

@router.get("/stocks")
async def get_stock_list():
    """Get list of available stocks"""
    return {
        "stocks": MOCK_STOCKS,
        "total": len(MOCK_STOCKS)
    }

@router.get("/quote/{symbol}")
async def get_quote(symbol: str):
    """Get real-time quote for a stock"""
    stock = next((s for s in MOCK_STOCKS if s["symbol"] == symbol), None)
    
    if not stock:
        raise HTTPException(
            status_code=404,
            detail=f"Stock {symbol} not found"
        )
    
    quote = generate_mock_quote(symbol, stock["base_price"])
    return quote

@router.get("/quotes")
async def get_multiple_quotes(symbols: str = None):
    """Get quotes for multiple stocks"""
    if not symbols:
        # Return all stocks
        symbols_list = [s["symbol"] for s in MOCK_STOCKS]
    else:
        symbols_list = symbols.split(",")
    
    quotes = []
    for symbol in symbols_list:
        stock = next((s for s in MOCK_STOCKS if s["symbol"] == symbol), None)
        if stock:
            quotes.append(generate_mock_quote(symbol, stock["base_price"]))
    
    return {"quotes": quotes}

@router.get("/search")
async def search_stocks(q: str):
    """Search stocks by symbol or name"""
    results = [
        s for s in MOCK_STOCKS 
        if q.lower() in s["symbol"].lower() or q.lower() in s["name"].lower()
    ]
    
    return {"results": results, "total": len(results)}
