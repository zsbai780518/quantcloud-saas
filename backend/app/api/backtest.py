"""
Backtest API Routes
"""
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
import random
from datetime import datetime, timedelta

from app.core.database import get_db
from app.api.auth import get_current_user
from app.models.user import User
from app.models.portfolio import BacktestResult

router = APIRouter()

def generate_mock_backtest_result(start_date: str, end_date: str, initial_capital: float) -> dict:
    """Generate mock backtest results"""
    # Random performance metrics
    total_return = random.uniform(-0.2, 0.5)  # -20% to +50%
    daily_returns = [random.uniform(-0.03, 0.03) for _ in range(100)]
    
    # Calculate equity curve
    equity = [initial_capital]
    for ret in daily_returns:
        equity.append(equity[-1] * (1 + ret))
    
    # Calculate metrics
    max_equity = max(equity)
    min_equity = min(equity)
    max_drawdown = (max_equity - min(equity[-len(daily_returns):])) / max_equity
    
    avg_return = sum(daily_returns) / len(daily_returns)
    std_return = (sum((r - avg_return) ** 2 for r in daily_returns) / len(daily_returns)) ** 0.5
    sharpe_ratio = (avg_return / std_return * (252 ** 0.5)) if std_return > 0 else 0
    
    winning_trades = sum(1 for r in daily_returns if r > 0)
    win_rate = winning_trades / len(daily_returns)
    
    avg_win = sum(r for r in daily_returns if r > 0) / winning_trades if winning_trades > 0 else 0
    avg_loss = sum(r for r in daily_returns if r < 0) / (len(daily_returns) - winning_trades) if (len(daily_returns) - winning_trades) > 0 else 0
    profit_loss_ratio = abs(avg_win / avg_loss) if avg_loss != 0 else 0
    
    return {
        "total_return": round(total_return * 100, 2),
        "annual_return": round(total_return * (252 / len(daily_returns)), 2),
        "sharpe_ratio": round(sharpe_ratio, 2),
        "max_drawdown": round(max_drawdown * 100, 2),
        "win_rate": round(win_rate * 100, 2),
        "profit_loss_ratio": round(profit_loss_ratio, 2),
        "total_trades": len([r for r in daily_returns if r != 0]),
        "equity_curve": equity[-50:],  # Last 50 data points
        "final_equity": round(equity[-1], 2)
    }

@router.post("/run")
async def run_backtest(
    backtest_config: dict,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """Run a backtest"""
    # Create backtest result record
    backtest_result = BacktestResult(
        user_id=current_user.id,
        strategy_id=backtest_config.get("strategy_id"),
        name=backtest_config.get("name", "Backtest"),
        start_date=backtest_config.get("start_date", "2023-01-01"),
        end_date=backtest_config.get("end_date", "2023-12-31"),
        initial_capital=backtest_config.get("initial_capital", 1000000.0),
        status="running"
    )
    
    db.add(backtest_result)
    await db.commit()
    await db.refresh(backtest_result)
    
    # Generate mock results (in production, this would run actual backtest engine)
    import asyncio
    await asyncio.sleep(2)  # Simulate processing time
    
    metrics = generate_mock_backtest_result(
        backtest_result.start_date,
        backtest_result.end_date,
        backtest_result.initial_capital
    )
    
    # Update backtest result
    backtest_result.total_return = metrics["total_return"]
    backtest_result.annual_return = metrics["annual_return"]
    backtest_result.sharpe_ratio = metrics["sharpe_ratio"]
    backtest_result.max_drawdown = metrics["max_drawdown"]
    backtest_result.win_rate = metrics["win_rate"]
    backtest_result.profit_loss_ratio = metrics["profit_loss_ratio"]
    backtest_result.total_trades = metrics["total_trades"]
    backtest_result.equity_curve = str(metrics["equity_curve"])
    backtest_result.status = "completed"
    backtest_result.completed_at = datetime.now()
    
    await db.commit()
    
    return {
        "backtest_id": backtest_result.id,
        "status": "completed",
        "metrics": metrics
    }

@router.get("/results")
async def list_backtest_results(
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """List user's backtest results"""
    result = await db.execute(
        select(BacktestResult).where(BacktestResult.user_id == current_user.id)
    )
    backtests = result.scalars().all()
    
    return {
        "backtests": [
            {
                "id": b.id,
                "name": b.name,
                "start_date": b.start_date,
                "end_date": b.end_date,
                "initial_capital": b.initial_capital,
                "total_return": b.total_return,
                "sharpe_ratio": b.sharpe_ratio,
                "max_drawdown": b.max_drawdown,
                "status": b.status,
                "created_at": b.created_at.isoformat()
            }
            for b in backtests
        ],
        "total": len(backtests)
    }

@router.get("/results/{backtest_id}")
async def get_backtest_result(
    backtest_id: int,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """Get detailed backtest result"""
    result = await db.execute(
        select(BacktestResult).where(
            (BacktestResult.id == backtest_id) & (BacktestResult.user_id == current_user.id)
        )
    )
    backtest = result.scalar_one_or_none()
    
    if not backtest:
        raise HTTPException(status_code=404, detail="Backtest result not found")
    
    # Parse equity curve
    equity_curve = []
    if backtest.equity_curve:
        try:
            equity_curve = eval(backtest.equity_curve)
        except:
            equity_curve = []
    
    return {
        "id": backtest.id,
        "name": backtest.name,
        "start_date": backtest.start_date,
        "end_date": backtest.end_date,
        "initial_capital": backtest.initial_capital,
        "total_return": backtest.total_return,
        "annual_return": backtest.annual_return,
        "sharpe_ratio": backtest.sharpe_ratio,
        "max_drawdown": backtest.max_drawdown,
        "win_rate": backtest.win_rate,
        "profit_loss_ratio": backtest.profit_loss_ratio,
        "total_trades": backtest.total_trades,
        "equity_curve": equity_curve,
        "status": backtest.status,
        "created_at": backtest.created_at.isoformat(),
        "completed_at": backtest.completed_at.isoformat() if backtest.completed_at else None
    }

@router.delete("/results/{backtest_id}")
async def delete_backtest_result(
    backtest_id: int,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """Delete a backtest result"""
    result = await db.execute(
        select(BacktestResult).where(
            (BacktestResult.id == backtest_id) & (BacktestResult.user_id == current_user.id)
        )
    )
    backtest = result.scalar_one_or_none()
    
    if not backtest:
        raise HTTPException(status_code=404, detail="Backtest result not found")
    
    await db.delete(backtest)
    await db.commit()
    
    return {"message": "Backtest result deleted successfully"}
