"""
Portfolio and Backtest Result Models
"""
from sqlalchemy import Column, Integer, String, Float, DateTime, ForeignKey, Text
from sqlalchemy.sql import func
from app.core.database import Base

class Portfolio(Base):
    __tablename__ = "portfolios"
    
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    strategy_id = Column(Integer, ForeignKey("strategies.id"), nullable=True)
    
    # Portfolio info
    name = Column(String, nullable=False)
    description = Column(Text, nullable=True)
    
    # Initial and current value
    initial_value = Column(Float, default=1000000.0)
    current_value = Column(Float, default=1000000.0)
    cash = Column(Float, default=1000000.0)
    
    # Performance
    total_return = Column(Float, default=0.0)
    total_return_ratio = Column(Float, default=0.0)
    
    # Timestamps
    created_at = Column(DateTime, server_default=func.now())
    updated_at = Column(DateTime, server_default=func.now(), onupdate=func.now())

class BacktestResult(Base):
    __tablename__ = "backtest_results"
    
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    strategy_id = Column(Integer, ForeignKey("strategies.id"), nullable=True)
    
    # Backtest config
    name = Column(String, nullable=False)
    start_date = Column(String, nullable=False)  # YYYY-MM-DD
    end_date = Column(String, nullable=False)
    initial_capital = Column(Float, default=1000000.0)
    
    # Performance metrics
    total_return = Column(Float, default=0.0)
    annual_return = Column(Float, default=0.0)
    sharpe_ratio = Column(Float, default=0.0)
    max_drawdown = Column(Float, default=0.0)
    win_rate = Column(Float, default=0.0)
    profit_loss_ratio = Column(Float, default=0.0)
    total_trades = Column(Integer, default=0)
    
    # Result data (JSON)
    equity_curve = Column(Text, nullable=True)  # Daily equity values
    trades_log = Column(Text, nullable=True)  # Trade details
    
    # Status
    status = Column(String, default="pending")  # pending, running, completed, failed
    
    # Timestamps
    created_at = Column(DateTime, server_default=func.now())
    completed_at = Column(DateTime, nullable=True)
