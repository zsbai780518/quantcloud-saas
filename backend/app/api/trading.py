"""
Trading API Routes - Simulation Trading
"""
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from datetime import datetime
import random

from app.core.database import get_db
from app.api.auth import get_current_user
from app.models.user import User
from app.models.order import Order, OrderStatus, OrderSide, OrderType, Position, Trade
from app.core.config import settings

router = APIRouter()

@router.post("/order")
async def place_order(
    order_data: dict,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """Place a new order (simulation)"""
    symbol = order_data.get("symbol")
    side = order_data.get("side")  # buy/sell
    order_type = order_data.get("type", "market")
    quantity = order_data.get("quantity")
    price = order_data.get("price")
    
    if not symbol or not side or not quantity:
        raise HTTPException(status_code=400, detail="Missing required fields")
    
    # Check if user has enough cash/positions
    if side == "buy":
        estimated_cost = quantity * (price or 100) * 1.001  # Include commission
        if current_user.available_cash < estimated_cost:
            raise HTTPException(
                status_code=400,
                detail=f"Insufficient cash. Required: {estimated_cost:.2f}, Available: {current_user.available_cash:.2f}"
            )
    elif side == "sell":
        # Check position
        result = await db.execute(
            select(Position).where(
                (Position.user_id == current_user.id) & (Position.symbol == symbol)
            )
        )
        position = result.scalar_one_or_none()
        
        if not position or position.available_quantity < quantity:
            raise HTTPException(
                status_code=400,
                detail="Insufficient position"
            )
    
    # Create order
    order = Order(
        user_id=current_user.id,
        strategy_id=order_data.get("strategy_id"),
        symbol=symbol,
        order_side=OrderSide.BUY if side == "buy" else OrderSide.SELL,
        order_type=OrderType.MARKET if order_type == "market" else OrderType.LIMIT,
        order_price=price,
        order_quantity=quantity,
        status=OrderStatus.SUBMITTED
    )
    
    db.add(order)
    await db.commit()
    await db.refresh(order)
    
    # Simulate order execution (in production, this would be async)
    await execute_order(order, current_user, db)
    
    return {
        "order_id": order.id,
        "symbol": order.symbol,
        "side": side,
        "quantity": quantity,
        "status": order.status.value,
        "message": "Order placed successfully"
    }

async def execute_order(order: Order, current_user: User, db: AsyncSession):
    """Execute order (simulation)"""
    # Simulate fill price (slight random variation)
    base_price = order.order_price or random.uniform(50, 2000)
    fill_price = base_price * random.uniform(0.995, 1.005)
    
    # Calculate fees
    trade_amount = fill_price * order.order_quantity
    commission = trade_amount * settings.COMMISSION_RATE
    stamp_tax = trade_amount * settings.STAMP_TAX_RATE if order.order_side == OrderSide.SELL else 0
    total_amount = trade_amount + commission + stamp_tax
    
    # Update order status
    order.status = OrderStatus.FILLED
    order.filled_quantity = order.order_quantity
    order.avg_fill_price = fill_price
    order.filled_at = datetime.now()
    
    # Create trade record
    trade = Trade(
        user_id=current_user.id,
        order_id=order.id,
        symbol=order.symbol,
        side=order.order_side,
        trade_price=fill_price,
        trade_quantity=order.order_quantity,
        commission=commission,
        stamp_tax=stamp_tax,
        total_amount=total_amount
    )
    db.add(trade)
    
    # Update position
    result = await db.execute(
        select(Position).where(
            (Position.user_id == current_user.id) & (Position.symbol == order.symbol)
        )
    )
    position = result.scalar_one_or_none()
    
    if order.order_side == OrderSide.BUY:
        # Update or create position
        if position:
            # Average cost calculation
            total_cost = position.avg_cost * position.quantity + fill_price * order.order_quantity
            position.quantity += order.order_quantity
            position.available_quantity += order.order_quantity
            position.avg_cost = total_cost / position.quantity
        else:
            position = Position(
                user_id=current_user.id,
                symbol=order.symbol,
                quantity=order.order_quantity,
                available_quantity=order.order_quantity,
                avg_cost=fill_price
            )
            db.add(position)
        
        # Deduct cash
        current_user.available_cash -= total_amount
    
    elif order.order_side == OrderSide.SELL:
        # Reduce position
        if position:
            position.quantity -= order.order_quantity
            position.available_quantity -= order.order_quantity
            
            if position.quantity == 0:
                await db.delete(position)
        
        # Add cash
        current_user.available_cash += (trade_amount - commission - stamp_tax)
    
    await db.commit()

@router.get("/orders")
async def list_orders(
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
    status: str = None,
    limit: int = 50
):
    """List user's orders"""
    query = select(Order).where(Order.user_id == current_user.id)
    
    if status:
        status_enum = OrderStatus(status)
        query = query.where(Order.status == status_enum)
    
    query = query.order_by(Order.created_at.desc()).limit(limit)
    
    result = await db.execute(query)
    orders = result.scalars().all()
    
    return {
        "orders": [
            {
                "id": o.id,
                "symbol": o.symbol,
                "side": o.order_side.value,
                "type": o.order_type.value,
                "price": o.order_price,
                "quantity": o.order_quantity,
                "filled_quantity": o.filled_quantity,
                "avg_fill_price": o.avg_fill_price,
                "status": o.status.value,
                "created_at": o.created_at.isoformat(),
                "filled_at": o.filled_at.isoformat() if o.filled_at else None
            }
            for o in orders
        ],
        "total": len(orders)
    }

@router.get("/orders/{order_id}")
async def get_order(
    order_id: int,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """Get order details"""
    result = await db.execute(
        select(Order).where(
            (Order.id == order_id) & (Order.user_id == current_user.id)
        )
    )
    order = result.scalar_one_or_none()
    
    if not order:
        raise HTTPException(status_code=404, detail="Order not found")
    
    return {
        "id": order.id,
        "symbol": order.symbol,
        "side": order.order_side.value,
        "type": order.order_type.value,
        "price": order.order_price,
        "quantity": order.order_quantity,
        "filled_quantity": order.filled_quantity,
        "avg_fill_price": order.avg_fill_price,
        "status": order.status.value,
        "created_at": order.created_at.isoformat(),
        "filled_at": order.filled_at.isoformat() if order.filled_at else None
    }

@router.post("/orders/{order_id}/cancel")
async def cancel_order(
    order_id: int,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    """Cancel an order"""
    result = await db.execute(
        select(Order).where(
            (Order.id == order_id) & (Order.user_id == current_user.id)
        )
    )
    order = result.scalar_one_or_none()
    
    if not order:
        raise HTTPException(status_code=404, detail="Order not found")
    
    if order.status in [OrderStatus.FILLED, OrderStatus.CANCELLED]:
        raise HTTPException(status_code=400, detail="Order cannot be cancelled")
    
    order.status = OrderStatus.CANCELLED
    await db.commit()
    
    return {"message": "Order cancelled successfully"}

@router.get("/trades")
async def list_trades(
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
    limit: int = 100
):
    """List user's trades"""
    result = await db.execute(
        select(Trade)
        .where(Trade.user_id == current_user.id)
        .order_by(Trade.trade_time.desc())
        .limit(limit)
    )
    trades = result.scalars().all()
    
    return {
        "trades": [
            {
                "id": t.id,
                "symbol": t.symbol,
                "side": t.side.value,
                "price": t.trade_price,
                "quantity": t.trade_quantity,
                "commission": t.commission,
                "stamp_tax": t.stamp_tax,
                "total_amount": t.total_amount,
                "trade_time": t.trade_time.isoformat()
            }
            for t in trades
        ],
        "total": len(trades)
    }
