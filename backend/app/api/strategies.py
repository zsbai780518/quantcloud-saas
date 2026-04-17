"""
Strategy API Routes
"""
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select

from app.core.database import get_db
from app.api.auth import get_current_user
from app.models.user import User
from app.models.strategy import Strategy, StrategyTemplate

router = APIRouter()

# Default strategy templates
DEFAULT_TEMPLATES = [
    {
        "name": "双均线策略",
        "description": "基于短期均线上穿/下穿长期均线的趋势跟踪策略",
        "category": "trend",
        "difficulty": "beginner",
        "code": """
# 双均线策略示例
def initialize(context):
    context.short_period = 5  # 短期均线周期
    context.long_period = 20  # 长期均线周期
    context.symbol = '600519.SH'

def handle_data(context, data):
    # 获取历史收盘价
    prices = data['close']
    
    if len(prices) < context.long_period:
        return
    
    # 计算均线
    short_ma = sum(prices[-context.short_period:]) / context.short_period
    long_ma = sum(prices[-context.long_period:]) / context.long_period
    
    # 金叉买入
    if short_ma > long_ma and context.position == 0:
        order_target_percent(context.symbol, 1.0)
    
    # 死叉卖出
    elif short_ma < long_ma and context.position > 0:
        order_target_percent(context.symbol, 0)
"""
    },
    {
        "name": "网格交易策略",
        "description": "在预设价格区间内低买高卖的震荡策略",
        "category": "mean_reversion",
        "difficulty": "intermediate",
        "code": """
# 网格交易策略示例
def initialize(context):
    context.symbol = '600519.SH'
    context.grid_size = 0.02  # 网格大小 2%
    context.base_price = 1700  # 基准价
    context.num_grids = 10  # 网格数量

def handle_data(context, data):
    current_price = data['close'][-1]
    
    # 计算网格位置
    grid_index = int((current_price - context.base_price) / (context.base_price * context.grid_size))
    
    # 低买高卖逻辑
    if grid_index < 0 and context.cash > 0:
        order_percent(context.symbol, 0.1)
    elif grid_index > 0 and context.position > 0:
        order_percent(context.symbol, -0.1)
"""
    },
    {
        "name": "RSI 超买超卖策略",
        "description": "基于 RSI 指标的均值回归策略",
        "category": "mean_reversion",
        "difficulty": "beginner",
        "code": """
# RSI 策略示例
def initialize(context):
    context.symbol = '600519.SH'
    context.rsi_period = 14
    context.overbought = 70
    context.oversold = 30

def calculate_rsi(prices, period):
    # 简化 RSI 计算
    return 50  # 示例中返回固定值

def handle_data(context, data):
    prices = data['close']
    if len(prices) < context.rsi_period:
        return
    
    rsi = calculate_rsi(prices, context.rsi_period)
    
    # RSI 超卖买入
    if rsi < context.oversold and context.position == 0:
        order_target_percent(context.symbol, 1.0)
    
    # RSI 超买卖出
    elif rsi > context.overbought and context.position > 0:
        order_target_percent(context.symbol, 0)
"""
    },
    {
        "name": "布林带策略",
        "description": "基于布林带上下轨的突破/回归策略",
        "category": "mean_reversion",
        "difficulty": "intermediate",
        "code": """
# 布林带策略示例
def initialize(context):
    context.symbol = '600519.SH'
    context.period = 20
    context.std_multiplier = 2

def handle_data(context, data):
    prices = data['close']
    if len(prices) < context.period:
        return
    
    # 计算中轨（均线）
    middle = sum(prices[-context.period:]) / context.period
    
    # 计算标准差
    variance = sum((p - middle) ** 2 for p in prices[-context.period:]) / context.period
    std = variance ** 0.5
    
    # 上下轨
    upper = middle + context.std_multiplier * std
    lower = middle - context.std_multiplier * std
    
    current_price = prices[-1]
    
    # 触及下轨买入
    if current_price <= lower and context.position == 0:
        order_target_percent(context.symbol, 1.0)
    
    # 触及上轨卖出
    elif current_price >= upper and context.position > 0:
        order_target_percent(context.symbol, 0)
"""
    },
    {
        "name": "动量策略",
        "description": "基于价格动量的趋势跟踪策略",
        "category": "trend",
        "difficulty": "advanced",
        "code": """
# 动量策略示例
def initialize(context):
    context.symbol = '600519.SH'
    context.lookback_period = 20
    context.threshold = 0.05  # 5% 动量阈值

def handle_data(context, data):
    prices = data['close']
    if len(prices) < context.lookback_period:
        return
    
    # 计算动量
    momentum = (prices[-1] - prices[-context.lookback_period]) / prices[-context.lookback_period]
    
    # 正动量买入
    if momentum > context.threshold and context.position == 0:
        order_target_percent(context.symbol, 1.0)
    
    # 负动量卖出
    elif momentum < -context.threshold and context.position > 0:
        order_target_percent(context.symbol, 0)
"""
    }
]

@router.get("/templates")
async def get_strategy_templates():
    """Get available strategy templates"""
    return {
        "templates": DEFAULT_TEMPLATES,
        "total": len(DEFAULT_TEMPLATES)
    }

@router.get("/templates/{template_id}")
async def get_template(template_id: int):
    """Get specific strategy template"""
    if template_id < 0 or template_id >= len(DEFAULT_TEMPLATES):
        raise HTTPException(status_code=404, detail="Template not found")
    
    return DEFAULT_TEMPLATES[template_id]

@router.post("/create")
async def create_strategy(
    strategy_data: dict,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """Create a new strategy"""
    new_strategy = Strategy(
        user_id=current_user.id,
        name=strategy_data.get("name"),
        description=strategy_data.get("description"),
        strategy_type=strategy_data.get("strategy_type", "custom"),
        template_id=strategy_data.get("template_id"),
        code=strategy_data.get("code"),
        parameters=strategy_data.get("parameters"),
    )
    
    db.add(new_strategy)
    await db.commit()
    await db.refresh(new_strategy)
    
    return {"strategy_id": new_strategy.id, "name": new_strategy.name}

@router.get("/list")
async def list_strategies(
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """List user's strategies"""
    result = await db.execute(
        select(Strategy).where(Strategy.user_id == current_user.id)
    )
    strategies = result.scalars().all()
    
    return {
        "strategies": [
            {
                "id": s.id,
                "name": s.name,
                "description": s.description,
                "strategy_type": s.strategy_type,
                "is_active": s.is_active,
                "total_return": s.total_return,
                "sharpe_ratio": s.sharpe_ratio,
                "max_drawdown": s.max_drawdown,
                "created_at": s.created_at.isoformat()
            }
            for s in strategies
        ],
        "total": len(strategies)
    }

@router.get("/{strategy_id}")
async def get_strategy(
    strategy_id: int,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """Get strategy details"""
    result = await db.execute(
        select(Strategy).where(
            (Strategy.id == strategy_id) & (Strategy.user_id == current_user.id)
        )
    )
    strategy = result.scalar_one_or_none()
    
    if not strategy:
        raise HTTPException(status_code=404, detail="Strategy not found")
    
    return {
        "id": strategy.id,
        "name": strategy.name,
        "description": strategy.description,
        "strategy_type": strategy.strategy_type,
        "code": strategy.code,
        "parameters": strategy.parameters,
        "is_active": strategy.is_active,
        "total_return": strategy.total_return,
        "sharpe_ratio": strategy.sharpe_ratio,
        "max_drawdown": strategy.max_drawdown,
        "created_at": strategy.created_at.isoformat()
    }

@router.delete("/{strategy_id}")
async def delete_strategy(
    strategy_id: int,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """Delete a strategy"""
    result = await db.execute(
        select(Strategy).where(
            (Strategy.id == strategy_id) & (Strategy.user_id == current_user.id)
        )
    )
    strategy = result.scalar_one_or_none()
    
    if not strategy:
        raise HTTPException(status_code=404, detail="Strategy not found")
    
    await db.delete(strategy)
    await db.commit()
    
    return {"message": "Strategy deleted successfully"}
