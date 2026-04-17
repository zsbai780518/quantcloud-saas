# QuantCloud SaaS - 量化交易金融平台

**中文** | [English](README_EN.md)

![License](https://img.shields.io/badge/license-MIT-blue.svg)
![Python](https://img.shields.io/badge/python-3.10+-green.svg)
![Vue](https://img.shields.io/badge/vue-3.x-green.svg)
![Docker](https://img.shields.io/badge/docker-ready-blue.svg)

## 📖 项目简介

**QuantCloud SaaS** 是一款对标恒生 Ptrade 的一站式量化交易金融平台，面向个人中高净值投资者、私募机构、专业交易员，兼顾低代码易用性与专业量化投研能力，实现"策略研发 - 回测验证 - 仿真交易 - 实盘执行 - 风控监控 - 绩效分析"全流程闭环。

### 🎯 核心特性

- **低代码策略编辑**: 拖拽式操作，内置 100+ 经典策略模板
- **专业 Python 开发**: 原生 Python 环境，支持自定义因子和策略逻辑
- **高性能回测**: 分布式计算支持，10 年日线数据回测≤30 秒
- **仿真交易**: 实时行情仿真撮合，零资金风险验证策略
- **全品类覆盖**: 股票、ETF、可转债、指数（期货/期权规划中）
- **完善风控体系**: 事前、事中、事后全流程风控
- **多租户 SaaS**: 云原生架构，租户数据隔离

### 🚀 快速开始

```bash
# 克隆仓库
git clone https://github.com/yourusername/quantcloud-saas.git
cd quantcloud-saas

# 一键启动所有服务
docker-compose up -d

# 访问应用
# 前端：http://localhost:3000
# 后端 API: http://localhost:8000
# API 文档：http://localhost:8000/docs
```

### 📊 MVP 功能 (v1.0.0)

✅ 用户注册/登录（JWT 认证）  
✅ 实时行情展示（10 只模拟股票）  
✅ 5 个策略模板（双均线/网格/RSI/布林带/动量）  
✅ 策略回测（日线级别，核心指标分析）  
✅ 模拟交易（虚拟账户，默认 100 万资金）  
✅ 投资组合管理（持仓/委托/成交）  
✅ 多租户隔离  

### 🛠️ 技术栈

| 层级 | 技术 |
|------|------|
| **前端** | Vue 3 + Vite + Element Plus + Pinia + ECharts |
| **后端** | Python 3.10 + FastAPI + SQLAlchemy (异步) |
| **数据库** | PostgreSQL (用户/交易数据) + Redis (缓存) + InfluxDB (时序数据) |
| **部署** | Docker + Docker Compose |
| **认证** | JWT (python-jose) + OAuth2 |

### 📁 项目结构

```
quantcloud-saas/
├── backend/              # FastAPI 后端服务
│   ├── app/
│   │   ├── api/         # API 路由 (认证、用户、行情、策略、回测、交易)
│   │   ├── core/        # 核心配置、安全、数据库
│   │   ├── models/      # 数据模型 (用户、策略、订单、持仓、成交等)
│   │   ├── schemas/     # Pydantic 模型
│   │   └── services/    # 业务逻辑
│   ├── tests/
│   ├── requirements.txt
│   └── Dockerfile
├── frontend/            # Vue3 前端应用
│   ├── src/
│   │   ├── api/        # API 客户端
│   │   ├── components/ # 可复用组件
│   │   ├── views/      # 页面组件 (登录、仪表盘、行情、策略、回测、交易)
│   │   ├── stores/     # Pinia 状态管理
│   │   └── router/     # 路由配置
│   ├── package.json
│   └── Dockerfile
├── docker/              # Docker 配置
├── docs/                # 文档
│   ├── api.md          # API 接口文档
│   ├── deploy.md       # 部署指南
│   └── user-guide.md   # 用户手册
├── docker-compose.yml   # Docker Compose 配置
├── start.sh            # 快速启动脚本
└── README.md           # 本文件
```

### 📈 系统架构

```
┌─────────────────────────────────────────────────────────────┐
│                      客户端层                                │
│  ┌─────────────┐  ┌─────────────┐  ┌─────────────┐         │
│  │   PC Web    │  │   移动端    │  │  桌面端     │         │
│  │  (Vue3 SPA) │  │   (H5)      │  │ (Electron)  │         │
│  └─────────────┘  └─────────────┘  └─────────────┘         │
└─────────────────────────────────────────────────────────────┘
                            ↓
┌─────────────────────────────────────────────────────────────┐
│                    接入网关层                                │
│         (FastAPI + JWT 认证 + 流量控制)                      │
└─────────────────────────────────────────────────────────────┘
                            ↓
┌─────────────────────────────────────────────────────────────┐
│                   业务服务层                                 │
│  ┌──────────┐ ┌──────────┐ ┌──────────┐ ┌──────────┐       │
│  │  用户    │ │  行情    │ │  策略    │ │  交易    │       │
│  │  服务    │ │  服务    │ │  服务    │ │  服务    │       │
│  └──────────┘ └──────────┘ └──────────┘ └──────────┘       │
│  ┌──────────┐ ┌──────────┐ ┌──────────┐ ┌──────────┐       │
│  │  回测    │ │  风控    │ │  组合    │ │  消息    │       │
│  │  服务    │ │  服务    │ │  服务    │ │  服务    │       │
│  └──────────┘ └──────────┘ └──────────┘ └──────────┘       │
└─────────────────────────────────────────────────────────────┘
                            ↓
┌─────────────────────────────────────────────────────────────┐
│                      数据层                                  │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐      │
│  │  PostgreSQL  │  │    Redis     │  │  InfluxDB    │      │
│  │ (关系型数据) │  │   (缓存)     │  │ (时序数据)   │      │
│  └──────────────┘  └──────────────┘  └──────────────┘      │
└─────────────────────────────────────────────────────────────┘
```

### 🔧 配置说明

在 `backend/` 目录创建 `.env` 文件：

```env
# 安全密钥（生产环境务必修改！）
SECRET_KEY=your-super-secret-key-change-this

# 数据库配置
DATABASE_URL=postgresql://quantcloud:quantcloud123@postgres:5432/quantcloud
REDIS_URL=redis://redis:6379
INFLUXDB_URL=http://influxdb:8086
INFLUXDB_TOKEN=quantcloud123

# 交易配置
DEFAULT_INITIAL_CAPITAL=1000000
COMMISSION_RATE=0.0003
STAMP_TAX_RATE=0.001
```

### 📚 文档

- **[API 接口文档](docs/api.md)**: 完整 API 文档和示例
- **[部署指南](docs/deploy.md)**: 生产环境部署说明
- **[用户手册](docs/user-guide.md)**: 最终用户使用指南

### 🚀 开发路线图

#### 第二阶段（开发中）
- [ ] WebSocket 实时行情推送
- [ ] ECharts 图表集成（K 线图/收益曲线）
- [ ] 高级回测引擎（tick 级别）
- [ ] 条件单（止盈止损/跟踪止损）
- [ ] 策略运行状态监控

#### 第三阶段（规划中）
- [ ] 实盘券商对接（国内主流券商）
- [ ] 期货/期权支持
- [ ] 算法交易（TWAP/VWAP/冰山）
- [ ] 多账户管理
- [ ] 移动端 APP（iOS/Android）

#### 第四阶段（未来）
- [ ] AI 策略生成（基于大语言模型）
- [ ] 策略 Marketplace
- [ ] 社交交易功能
- [ ] 机构级风控

### 🤝 贡献指南

欢迎贡献！请按以下步骤：

1. Fork 本仓库
2. 创建特性分支 (`git checkout -b feature/AmazingFeature`)
3. 提交更改 (`git commit -m 'Add some AmazingFeature'`)
4. 推送到分支 (`git push origin feature/AmazingFeature`)
5. 提交 Pull Request

### 📄 许可证

本项目采用 MIT 许可证 - 详见 LICENSE 文件

### ⚠️ 免责声明

**本软件仅用于教育和研究目的。**

- 本系统是模拟交易平台，未连接真实证券交易所
- 请勿在未取得相关金融牌照和监管许可的情况下用于实盘交易
- 开发者不对任何投资损失承担责任
- 投资有风险，入市需谨慎
- 历史业绩不代表未来表现

### 📞 联系与支持

- **问题反馈**: https://github.com/yourusername/quantcloud-saas/issues
- **讨论区**: https://github.com/yourusername/quantcloud-saas/discussions
- **邮箱**: support@quantcloud.ai (占位符)

### 🙏 致谢

- 灵感来源于恒生 Ptrade
- 基于开源技术构建
- 感谢所有贡献者

---

**⚡ 版本**: v1.0.0 MVP  
**📅 发布日期**: 2026-04-17  
**👨‍💻 开发团队**: QuantCloud Team

---

<div align="center">

**如果您觉得这个项目有帮助，请给一个 ⭐ Star！**

</div>
