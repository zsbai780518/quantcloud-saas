# QuantCloud SaaS - Quantitative Trading Platform

[中文](README.md) | **English**

![License](https://img.shields.io/badge/license-MIT-blue.svg)
![Python](https://img.shields.io/badge/python-3.10+-green.svg)
![Vue](https://img.shields.io/badge/vue-3.x-green.svg)
![Docker](https://img.shields.io/badge/docker-ready-blue.svg)

## 📖 Overview

**QuantCloud SaaS** is a one-stop quantitative trading financial platform benchmarked against Hundsun Ptrade, designed for individual high-net-worth investors, private equity institutions, and professional traders. It combines low-code ease-of-use with professional quantitative research capabilities, achieving a full closed-loop process from "strategy development → backtesting → simulation trading → live execution → risk monitoring → performance analysis."

### 🎯 Key Features

- **Low-Code Strategy Editor**: Drag-and-drop operation with 100+ classic strategy templates
- **Professional Python Development**: Native Python environment with custom factors and strategy logic
- **High-Performance Backtesting**: Distributed computing support, 10-year daily data backtest ≤30 seconds
- **Simulation Trading**: Real-time market simulation matching, no capital risk
- **Multi-Asset Coverage**: Stocks, ETFs, convertible bonds, indices (futures/options in roadmap)
- **Risk Control System**: Pre-trade, in-trade, and post-trade risk management
- **Multi-Tenant SaaS**: Cloud-native architecture with tenant isolation

### 🚀 Quick Start

```bash
# Clone the repository
git clone https://github.com/yourusername/quantcloud-saas.git
cd quantcloud-saas

# Start all services with one click
docker-compose up -d

# Access the application
# Frontend: http://localhost:3000
# Backend API: http://localhost:8000
# API Docs: http://localhost:8000/docs
```

### 📊 MVP Features (v1.0.0)

✅ User Registration & Login (JWT Authentication)  
✅ Real-time Market Data (10 mock stocks)  
✅ 5 Strategy Templates (Moving Average, Grid, RSI, Bollinger Bands, Momentum)  
✅ Strategy Backtesting (Daily level with performance metrics)  
✅ Simulation Trading (Virtual account with ¥1,000,000 initial capital)  
✅ Portfolio Management (Positions, Orders, Trades)  
✅ Multi-Tenant Isolation  

### 🛠️ Tech Stack

| Layer | Technology |
|-------|------------|
| **Frontend** | Vue 3 + Vite + Element Plus + Pinia + ECharts |
| **Backend** | Python 3.10 + FastAPI + SQLAlchemy (Async) |
| **Database** | PostgreSQL (User/Trade Data) + Redis (Cache) + InfluxDB (Time-series) |
| **Deployment** | Docker + Docker Compose |
| **Authentication** | JWT (python-jose) + OAuth2 |

### 📁 Project Structure

```
quantcloud-saas/
├── backend/              # FastAPI Backend
│   ├── app/
│   │   ├── api/         # API Routes (auth, users, market, strategies, backtest, trading)
│   │   ├── core/        # Core Config, Security, Database
│   │   ├── models/      # SQLAlchemy Models (User, Strategy, Order, Position, Trade, etc.)
│   │   ├── schemas/     # Pydantic Schemas
│   │   └── services/    # Business Logic
│   ├── tests/
│   ├── requirements.txt
│   └── Dockerfile
├── frontend/            # Vue3 Frontend
│   ├── src/
│   │   ├── api/        # API Client
│   │   ├── components/ # Reusable Components
│   │   ├── views/      # Page Components (Login, Dashboard, Market, Strategies, Backtest, Trading)
│   │   ├── stores/     # Pinia State Management
│   │   └── router/     # Vue Router
│   ├── package.json
│   └── Dockerfile
├── docker/              # Docker Configuration
├── docs/                # Documentation
│   ├── api.md          # API Reference
│   ├── deploy.md       # Deployment Guide
│   └── user-guide.md   # User Manual
├── docker-compose.yml   # Docker Compose Config
├── start.sh            # Quick Start Script
└── README.md           # This File
```

### 📈 Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                      Client Layer                            │
│  ┌─────────────┐  ┌─────────────┐  ┌─────────────┐         │
│  │   PC Web    │  │   Mobile    │  │  Desktop    │         │
│  │  (Vue3 SPA) │  │   (H5)      │  │ (Electron)  │         │
│  └─────────────┘  └─────────────┘  └─────────────┘         │
└─────────────────────────────────────────────────────────────┘
                            ↓
┌─────────────────────────────────────────────────────────────┐
│                    API Gateway Layer                         │
│         (FastAPI + JWT Auth + Rate Limiting)                │
└─────────────────────────────────────────────────────────────┘
                            ↓
┌─────────────────────────────────────────────────────────────┐
│                   Business Service Layer                     │
│  ┌──────────┐ ┌──────────┐ ┌──────────┐ ┌──────────┐       │
│  │  User    │ │  Market  │ │ Strategy │ │  Trading │       │
│  │ Service  │ │ Service  │ │ Service  │ │ Service  │       │
│  └──────────┘ └──────────┘ └──────────┘ └──────────┘       │
│  ┌──────────┐ ┌──────────┐ ┌──────────┐ ┌──────────┐       │
│  │ Backtest │ │  Risk    │ │Portfolio │ │  Notice  │       │
│  │ Service  │ │ Service  │ │ Service  │ │ Service  │       │
│  └──────────┘ └──────────┘ └──────────┘ └──────────┘       │
└─────────────────────────────────────────────────────────────┘
                            ↓
┌─────────────────────────────────────────────────────────────┐
│                      Data Layer                              │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐      │
│  │  PostgreSQL  │  │    Redis     │  │  InfluxDB    │      │
│  │ (Relational) │  │   (Cache)    │  │ (Time-series)│      │
│  └──────────────┘  └──────────────┘  └──────────────┘      │
└─────────────────────────────────────────────────────────────┘
```

### 🔧 Configuration

Create `.env` file in the `backend/` directory:

```env
# Security (CHANGE IN PRODUCTION!)
SECRET_KEY=your-super-secret-key-change-this

# Database
DATABASE_URL=postgresql://quantcloud:quantcloud123@postgres:5432/quantcloud
REDIS_URL=redis://redis:6379
INFLUXDB_URL=http://influxdb:8086
INFLUXDB_TOKEN=quantcloud123

# Trading
DEFAULT_INITIAL_CAPITAL=1000000
COMMISSION_RATE=0.0003
STAMP_TAX_RATE=0.001
```

### 📚 Documentation

- **[API Reference](docs/api.md)**: Complete API documentation with examples
- **[Deployment Guide](docs/deploy.md)**: Production deployment instructions
- **[User Manual](docs/user-guide.md)**: End-user guide with screenshots

### 🚀 Roadmap

#### Phase 2 (In Development)
- [ ] WebSocket real-time market data push
- [ ] ECharts integration (K-line charts, equity curves)
- [ ] Advanced backtesting engine (tick-level)
- [ ] Conditional orders (stop-loss, take-profit, trailing stop)
- [ ] Strategy runtime monitoring

#### Phase 3 (Planned)
- [ ] Live trading broker integration (Chinese brokers)
- [ ] Futures and options support
- [ ] Algorithm trading (TWAP, VWAP, Iceberg)
- [ ] Multi-account management
- [ ] Mobile app (iOS/Android)

#### Phase 4 (Future)
- [ ] AI strategy generation (LLM-powered)
- [ ] Strategy marketplace
- [ ] Social trading features
- [ ] Institutional-grade risk management

### 🤝 Contributing

Contributions are welcome! Please follow these steps:

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

### 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

### ⚠️ Disclaimer

**This software is for educational and research purposes only.**

- This is a simulation trading system, NOT connected to real stock exchanges
- Do NOT use for actual trading without proper licensing and regulatory compliance
- The developers are NOT responsible for any financial losses
- Consult with financial professionals before making investment decisions
- Past performance does not guarantee future results

### 📞 Contact & Support

- **Issues**: https://github.com/yourusername/quantcloud-saas/issues
- **Discussions**: https://github.com/yourusername/quantcloud-saas/discussions
- **Email**: support@quantcloud.ai (placeholder)

### 🙏 Acknowledgments

- Inspired by Hundsun Ptrade
- Built with open-source technologies
- Thanks to all contributors

---

**⚡ Version**: v1.0.0 MVP  
**📅 Release Date**: 2026-04-17  
**👨‍💻 Developer**: QuantCloud Team

---

<div align="center">

**If you find this project helpful, please give it a ⭐ Star!**

</div>
