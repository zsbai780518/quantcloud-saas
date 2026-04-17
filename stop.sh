#!/bin/bash

# QuantCloud SaaS 停止脚本

echo "🛑 QuantCloud SaaS 停止中..."

cd "$(dirname "$0")"

# 停止服务
docker-compose down

echo "✅ 服务已停止"
echo ""
echo "💡 提示:"
echo "   启动服务：./start.sh"
echo "   完全清理：docker-compose down -v (会删除所有数据)"
echo ""
