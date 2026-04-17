#!/bin/bash

# QuantCloud SaaS 快速启动脚本

echo "🚀 QuantCloud SaaS 启动中..."

# 检查 Docker
if ! command -v docker &> /dev/null; then
    echo "❌ Docker 未安装，请先安装 Docker"
    exit 1
fi

if ! command -v docker-compose &> /dev/null; then
    echo "❌ Docker Compose 未安装，请先安装 Docker Compose"
    exit 1
fi

# 进入项目目录
cd "$(dirname "$0")"

# 启动服务
echo "📦 启动 Docker 服务..."
docker-compose up -d

# 等待服务就绪
echo "⏳ 等待服务就绪..."
sleep 5

# 检查服务状态
echo ""
echo "📊 服务状态:"
docker-compose ps

echo ""
echo "✅ 启动完成！"
echo ""
echo "🌐 访问地址:"
echo "   前端界面：http://localhost:3000"
echo "   后端 API:  http://localhost:8000"
echo "   API 文档：http://localhost:8000/docs"
echo ""
echo "📝 查看日志："
echo "   docker-compose logs -f"
echo ""
echo "🛑 停止服务："
echo "   docker-compose down"
echo ""
