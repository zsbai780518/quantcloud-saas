"""
User API Routes
"""
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select

from app.core.database import get_db
from app.api.auth import get_current_user
from app.models.user import User
from app.models.order import Position
from app.schemas.auth import UserResponse

router = APIRouter()

@router.get("/profile", response_model=UserResponse)
async def get_profile(
    current_user: User = Depends(get_current_user)
):
    """Get user profile"""
    return current_user

@router.get("/portfolio")
async def get_portfolio(
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """Get user portfolio summary"""
    # Get positions
    result = await db.execute(
        select(Position).where(Position.user_id == current_user.id)
    )
    positions = result.scalars().all()
    
    # Calculate portfolio value
    total_market_value = sum(pos.market_value for pos in positions)
    total_cost = sum(pos.avg_cost * pos.quantity for pos in positions)
    total_unrealized_pnl = sum(pos.unrealized_pnl for pos in positions)
    
    return {
        "user_id": current_user.id,
        "available_cash": current_user.available_cash,
        "total_market_value": total_market_value,
        "total_asset": current_user.available_cash + total_market_value,
        "total_cost": total_cost,
        "total_unrealized_pnl": total_unrealized_pnl,
        "total_unrealized_pnl_ratio": (total_unrealized_pnl / total_cost * 100) if total_cost > 0 else 0,
        "positions_count": len(positions)
    }

@router.get("/positions")
async def get_positions(
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """Get user positions"""
    result = await db.execute(
        select(Position).where(Position.user_id == current_user.id)
    )
    positions = result.scalars().all()
    
    return {
        "positions": [
            {
                "symbol": pos.symbol,
                "quantity": pos.quantity,
                "available_quantity": pos.available_quantity,
                "avg_cost": pos.avg_cost,
                "current_price": pos.current_price,
                "market_value": pos.market_value,
                "unrealized_pnl": pos.unrealized_pnl,
                "unrealized_pnl_ratio": pos.unrealized_pnl_ratio
            }
            for pos in positions
        ]
    }
