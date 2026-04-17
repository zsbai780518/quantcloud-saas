# QuantCloud SaaS - 量化交易金融平台

对标恒生 Ptrade 的一站式量化交易 SaaS 平台，兼顾低代码易用性与专业量化投研能力。

## 🚀 快速开始

### 前置要求

- Docker & Docker Compose
- Node.js 18+ (本地开发前端)
- Python 3.10+ (本地开发后端)

### 一键启动

```bash
# 克隆项目
cd quantcloud-saas

# 启动所有服务
docker-compose up -d

# 查看日志
docker-compose logs -f

# 访问服务
# 前端：http://localhost:3000
# 后端 API: http://localhost:8000
# API 文档：http://localhost:8000/docs
```

### 停止服务

```bash
docker-compose down
```

## 📦 技术栈

### 后端
- **框架**: FastAPI (Python 3.10+)
- **数据库**: PostgreSQL 15 (用户/交易/策略数据)
- **缓存**: Redis 7 (行情缓存/会话)
- **时序数据**: InfluxDB 2.7 (历史行情)
- **认证**: JWT Token

### 前端
- **框架**: Vue 3 + Vite
- **UI 库**: Element Plus
- **状态管理**: Pinia
- **HTTP 客户端**: Axios
- **图表**: ECharts

## 🎯 MVP 功能

### 已实现
- ✅ 用户注册/登录（JWT 认证）
- ✅ 多租户隔离
- ✅ 实时行情展示（模拟数据）
- ✅ 5 个经典策略模板
- ✅ 策略回测（日线级别）
- ✅ 模拟交易（虚拟账户）
- ✅ 持仓管理
- ✅ 交易记录查询

### 规划中
- ⏳ 实盘券商对接
- ⏳ 期权/期货/可转债支持
- ⏳ 算法交易（TWAP/VWAP）
- ⏳ 多账户管理
- ⏳ 移动端 APP

## 📁 项目结构

```
quantcloud-saas/
├── backend/           # 后端 FastAPI 服务
│   ├── app/
│   │   ├── api/      # API 路由
│   │   ├── core/     # 配置
│   │   ├── models/   # 数据库模型
│   │   ├── schemas/  # Pydantic 模型
│   │   └── services/ # 业务逻辑
│   └── requirements.txt
├── frontend/          # 前端 Vue3 应用
│   └── src/
├── docker/           # Docker 配置
├── docs/             # 文档
└── docker-compose.yml
```

## 🔧 本地开发

### 后端开发

```bash
cd backend
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

### 前端开发

```bash
cd frontend
npm install
npm run dev
```

## 📖 文档

- [API 文档](./docs/api.md)
- [部署指南](./docs/deploy.md)
- [用户手册](./docs/user-guide.md)

## ⚠️ 注意事项

1. **仿真交易**: 当前版本仅支持模拟交易，不对接真实券商
2. **行情数据**: 使用模拟数据生成，真实行情需对接数据商
3. **生产部署**: 请修改默认密码和 SECRET_KEY

## 📄 许可证

MIT License

## 👥 联系方式

如有问题，请提交 Issue 或联系开发团队。
