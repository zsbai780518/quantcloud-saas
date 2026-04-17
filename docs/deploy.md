# QuantCloud SaaS 部署指南

## 前置要求

- Docker 20.10+
- Docker Compose 2.0+
- 至少 4GB 可用内存
- 至少 20GB 可用磁盘空间

## 快速部署

### 1. 克隆项目

```bash
cd ~/.openclaw/workspace
# 项目已创建在 quantcloud-saas/ 目录
```

### 2. 配置环境变量（可选）

复制示例环境变量文件：

```bash
cd quantcloud-saas/backend
cp .env.example .env
```

编辑 `.env` 文件，修改以下配置：

```env
# 生产环境请修改默认密钥
SECRET_KEY=your-super-secret-key-change-this

# 数据库配置（通常不需要修改）
DATABASE_URL=postgresql://quantcloud:quantcloud123@postgres:5432/quantcloud
REDIS_URL=redis://redis:6379
INFLUXDB_URL=http://influxdb:8086
INFLUXDB_TOKEN=quantcloud123
```

### 3. 启动服务

```bash
cd ~/.openclaw/workspace/quantcloud-saas
docker-compose up -d
```

### 4. 查看服务状态

```bash
docker-compose ps
```

应该看到以下服务运行：

- `quantcloud-postgres` - PostgreSQL 数据库
- `quantcloud-redis` - Redis 缓存
- `quantcloud-influxdb` - InfluxDB 时序数据库
- `quantcloud-backend` - FastAPI 后端服务
- `quantcloud-frontend` - Nginx 前端服务

### 5. 访问应用

- **前端界面**: http://localhost:3000
- **后端 API**: http://localhost:8000
- **API 文档**: http://localhost:8000/docs

## 首次使用

### 1. 注册账号

访问 http://localhost:3000，点击"立即注册"，填写：

- 用户名（3-20 字符）
- 邮箱
- 密码（至少 6 位）

### 2. 登录系统

使用注册的用户名和密码登录。

### 3. 初始资金

新用户默认获得 **¥1,000,000** 虚拟资金用于模拟交易。

## 常用命令

### 查看日志

```bash
# 查看所有服务日志
docker-compose logs -f

# 查看特定服务日志
docker-compose logs -f backend
docker-compose logs -f frontend
```

### 重启服务

```bash
# 重启所有服务
docker-compose restart

# 重启特定服务
docker-compose restart backend
```

### 停止服务

```bash
docker-compose down
```

### 完全清理（删除数据）

```bash
# 停止并删除所有容器和数据卷
docker-compose down -v
```

⚠️ **警告**: 这会删除所有数据库数据，不可恢复！

### 数据库备份

```bash
# 备份 PostgreSQL 数据
docker exec quantcloud-postgres pg_dump -U quantcloud quantcloud > backup.sql

# 恢复数据
docker exec -i quantcloud-postgres psql -U quantcloud quantcloud < backup.sql
```

## 生产环境部署

### 1. 修改默认密码

编辑 `docker-compose.yml`：

```yaml
environment:
  POSTGRES_PASSWORD: <strong-password>
  SECRET_KEY: <random-secret-key>
```

### 2. 配置 HTTPS

使用 Nginx 反向代理：

```nginx
server {
    listen 443 ssl;
    server_name your-domain.com;
    
    ssl_certificate /path/to/cert.pem;
    ssl_certificate_key /path/to/key.pem;
    
    location / {
        proxy_pass http://localhost:3000;
    }
    
    location /api/ {
        proxy_pass http://localhost:8000;
    }
}
```

### 3. 配置防火墙

开放必要端口：

```bash
# 仅开放 HTTPS
ufw allow 443/tcp

# 或者同时开放 HTTP（用于重定向）
ufw allow 80/tcp
ufw allow 443/tcp
```

### 4. 设置开机自启

```bash
# 创建 systemd 服务
sudo nano /etc/systemd/system/quantcloud.service
```

内容：

```ini
[Unit]
Description=QuantCloud SaaS
Requires=docker.service
After=docker.service

[Service]
Restart=always
WorkingDirectory=/path/to/quantcloud-saas
ExecStart=/usr/bin/docker-compose up
ExecStop=/usr/bin/docker-compose down

[Install]
WantedBy=multi-user.target
```

启用服务：

```bash
sudo systemctl enable quantcloud
sudo systemctl start quantcloud
```

## 故障排查

### 后端无法启动

```bash
# 查看后端日志
docker-compose logs backend

# 常见原因：
# 1. 数据库未就绪 - 等待 postgres 健康检查通过
# 2. 端口被占用 - 修改 docker-compose.yml 中的端口映射
# 3. 依赖安装失败 - 检查 requirements.txt
```

### 前端无法访问

```bash
# 查看前端日志
docker-compose logs frontend

# 检查 Nginx 配置
docker exec quantcloud-frontend nginx -t
```

### 数据库连接失败

```bash
# 测试数据库连接
docker exec -it quantcloud-postgres psql -U quantcloud -d quantcloud

# 查看数据库状态
docker exec quantcloud-postgres pg_isready
```

### 重置数据库

```bash
# 删除数据卷并重启
docker-compose down -v
docker-compose up -d
```

⚠️ **警告**: 这会删除所有数据！

## 性能优化

### 1. 增加数据库连接池

编辑 `backend/app/core/database.py`：

```python
engine = create_async_engine(
    settings.DATABASE_URL,
    pool_size=20,  # 增加连接数
    max_overflow=40
)
```

### 2. 启用 Redis 缓存

行情数据、用户会话等已自动使用 Redis 缓存。

### 3. 调整 InfluxDB 保留策略

```bash
# 连接 InfluxDB
docker exec -it quantcloud-influxdb influx

# 设置数据保留策略（示例：保留 1 年）
CREATE RETENTION POLICY "one_year" ON "market_data" DURATION 52w REPLICATION 1 DEFAULT
```

## 技术支持

如有问题，请查看：

- API 文档：http://localhost:8000/docs
- 项目 README: ../README.md
