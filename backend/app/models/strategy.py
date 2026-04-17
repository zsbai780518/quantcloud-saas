"""
Strategy Model
"""
from sqlalchemy import Column, Integer, String, Text, Boolean, DateTime, Float, ForeignKey
from sqlalchemy.sql import func
from app.core.database import Base

class Strategy(Base):
    __tablename__ = "strategies"
    
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    
    # Strategy info
    name = Column(String, nullable=False)
    description = Column(Text, nullable=True)
    
    # Strategy type
    strategy_type = Column(String, default="custom")  # custom, template
    template_id = Column(String, nullable=True)  # Reference to template if using one
    
    # Strategy code (Python)
    code = Column(Text, nullable=True)
    
    # Parameters (JSON string)
    parameters = Column(Text, nullable=True)
    
    # Status
    is_active = Column(Boolean, default=False)
    is_public = Column(Boolean, default=False)
    
    # Performance metrics
    total_return = Column(Float, default=0.0)
    sharpe_ratio = Column(Float, default=0.0)
    max_drawdown = Column(Float, default=0.0)
    
    # Timestamps
    created_at = Column(DateTime, server_default=func.now())
    updated_at = Column(DateTime, server_default=func.now(), onupdate=func.now())

class StrategyTemplate(Base):
    __tablename__ = "strategy_templates"
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    description = Column(Text, nullable=True)
    category = Column(String, nullable=True)  # trend, mean_reversion, arbitrage, etc.
    
    # Template code
    code = Column(Text, nullable=False)
    
    # Default parameters (JSON string)
    default_parameters = Column(Text, nullable=True)
    
    # Difficulty level
    difficulty = Column(String, default="beginner")  # beginner, intermediate, advanced
    
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime, server_default=func.now())
