# QuantCloud SaaS API 文档

## 概述

Base URL: `http://localhost:8000/api`

所有 API 请求需要在 Header 中携带 JWT Token：

```
Authorization: Bearer <your-token>
```

## 认证接口

### 注册新用户

**POST** `/auth/register`

**请求体**:
```json
{
  "email": "user@example.com",
  "username": "testuser",
  "password": "password123",
  "full_name": "Test User"
}
```

**响应**:
```json
{
  "id": 1,
  "email": "user@example.com",
  "username": "testuser",
  "full_name": "Test User",
  "is_active": true,
  "available_cash": 1000000.0,
  "created_at": "2024-01-01T00:00:00"
}
```

### 登录

**POST** `/auth/login`

**请求体** (form-data):
```
username: testuser
password: password123
```

**响应**:
```json
{
  "access_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
  "token_type": "bearer"
}
```

### 获取当前用户信息

**GET** `/auth/me`

**响应**:
```json
{
  "id": 1,
  "email": "user@example.com",
  "username": "testuser",
  "full_name": "Test User",
  "is_active": true,
  "available_cash": 950000.0,
  "created_at": "2024-01-01T00:00:00"
}
```

## 用户接口

### 获取投资组合

**GET** `/users/portfolio`

**响应**:
```json
{
  "user_id": 1,
  "available_cash": 950000.0,
  "total_market_value": 50000.0,
  "total_asset": 1000000.0,
  "total_cost": 48000.0,
  "total_unrealized_pnl": 2000.0,
  "total_unrealized_pnl_ratio": 4.17,
  "positions_count": 1
}
```

### 获取持仓列表

**GET** `/users/positions`

**响应**:
```json
{
  "positions": [
    {
      "symbol": "600519.SH",
      "quantity": 100,
      "available_quantity": 100,
      "avg_cost": 1700.0,
      "current_price": 1720.0,
      "market_value": 172000.0,
      "unrealized_pnl": 2000.0,
      "unrealized_pnl_ratio": 1.18
    }
  ]
}
```

## 行情接口

### 获取股票列表

**GET** `/market/stocks`

**响应**:
```json
{
  "stocks": [
    {"symbol": "600519.SH", "name": "贵州茅台", "base_price": 1700.0},
    {"symbol": "000858.SZ", "name": "五粮液", "base_price": 150.0}
  ],
  "total": 10
}
```

### 获取实时行情

**GET** `/market/quote/{symbol}`

**响应**:
```json
{
  "symbol": "600519.SH",
  "current_price": 1720.50,
  "open": 1710.00,
  "high": 1725.00,
  "low": 1705.00,
  "prev_close": 1700.00,
  "change": 20.50,
  "change_ratio": 1.21,
  "volume": 1234567,
  "amount": 2123456789.00,
  "bid_price": 1720.00,
  "bid_volume": 500,
  "ask_price": 1721.00,
  "ask_volume": 300,
  "timestamp": "2024-01-01T10:30:00"
}
```

### 批量获取行情

**GET** `/market/quotes?symbols=600519.SH,000858.SZ`

### 搜索股票

**GET** `/market/search?q=茅台`

## 策略接口

### 获取策略模板

**GET** `/strategies/templates`

**响应**:
```json
{
  "templates": [
    {
      "name": "双均线策略",
      "description": "基于短期均线上穿/下穿长期均线的趋势跟踪策略",
      "category": "trend",
      "difficulty": "beginner",
      "code": "..."
    }
  ],
  "total": 5
}
```

### 创建策略

**POST** `/strategies/create`

**请求体**:
```json
{
  "name": "我的策略",
  "description": "策略描述",
  "strategy_type": "custom",
  "code": "def initialize(context):...",
  "parameters": "{\"period\": 20}"
}
```

**响应**:
```json
{
  "strategy_id": 1,
  "name": "我的策略"
}
```

### 获取策略列表

**GET** `/strategies/list`

### 获取策略详情

**GET** `/strategies/{strategy_id}`

### 删除策略

**DELETE** `/strategies/{strategy_id}`

## 回测接口

### 运行回测

**POST** `/backtest/run`

**请求体**:
```json
{
  "name": "回测测试",
  "strategy_id": 1,
  "start_date": "2023-01-01",
  "end_date": "2023-12-31",
  "initial_capital": 1000000
}
```

**响应**:
```json
{
  "backtest_id": 1,
  "status": "completed",
  "metrics": {
    "total_return": 15.5,
    "annual_return": 15.5,
    "sharpe_ratio": 1.25,
    "max_drawdown": 8.5,
    "win_rate": 55.0,
    "profit_loss_ratio": 1.8,
    "total_trades": 50,
    "equity_curve": [...],
    "final_equity": 1155000.0
  }
}
```

### 获取回测记录列表

**GET** `/backtest/results`

### 获取回测详情

**GET** `/backtest/results/{backtest_id}`

### 删除回测记录

**DELETE** `/backtest/results/{backtest_id}`

## 交易接口

### 下单委托

**POST** `/trading/order`

**请求体**:
```json
{
  "symbol": "600519.SH",
  "side": "buy",
  "type": "limit",
  "price": 1700.0,
  "quantity": 100
}
```

**响应**:
```json
{
  "order_id": 1,
  "symbol": "600519.SH",
  "side": "buy",
  "quantity": 100,
  "status": "filled",
  "message": "Order placed successfully"
}
```

### 获取委托记录

**GET** `/trading/orders?status=filled&limit=50`

参数:
- `status`: 订单状态筛选 (pending, submitted, filled, cancelled)
- `limit`: 返回数量限制

### 获取委托详情

**GET** `/trading/orders/{order_id}`

### 撤单

**POST** `/trading/orders/{order_id}/cancel`

### 获取成交记录

**GET** `/trading/trades?limit=100`

## 错误响应

所有接口在发生错误时返回：

```json
{
  "detail": "错误信息"
}
```

常见错误码:

| 状态码 | 说明 |
|--------|------|
| 400 | 请求参数错误 |
| 401 | 未授权（Token 无效或过期） |
| 404 | 资源不存在 |
| 500 | 服务器内部错误 |

## 限流说明

- 行情接口：100 次/分钟
- 交易接口：50 次/分钟
- 回测接口：10 次/分钟

## 交互式文档

访问 http://localhost:8000/docs 查看 Swagger 交互式 API 文档，可直接在浏览器中测试 API。
