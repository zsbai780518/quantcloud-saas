#!/bin/bash

# QuantCloud SaaS - 推送到 GitHub 脚本

echo "🚀 QuantCloud SaaS - GitHub 发布工具"
echo ""

# 检查 Git 仓库
if [ ! -d ".git" ]; then
    echo "❌ 错误：当前目录不是 Git 仓库"
    echo "请先运行：git init"
    exit 1
fi

# 获取 GitHub 用户名
echo "请输入你的 GitHub 用户名:"
read -p "> " GITHUB_USERNAME

if [ -z "$GITHUB_USERNAME" ]; then
    echo "❌ 用户名不能为空"
    exit 1
fi

echo ""
echo "📋 请按以下步骤操作:"
echo ""
echo "1️⃣  在浏览器中打开：https://github.com/new"
echo ""
echo "2️⃣  填写仓库信息:"
echo "   Repository name: quantcloud-saas"
echo "   Description: QuantCloud SaaS - 量化交易平台 | Quantitative Trading Platform"
echo "   Visibility: Public"
echo "   ❌ 不要勾选 'Add a README file'"
echo "   ✅ 选择 'Add .gitignore: Python'"
echo "   ✅ 选择 'Choose a license: MIT License'"
echo ""
echo "3️⃣  点击 'Create repository'"
echo ""
echo "4️⃣  创建完成后，执行以下命令:"
echo ""
echo "   git remote add origin https://github.com/${GITHUB_USERNAME}/quantcloud-saas.git"
echo "   git branch -M main"
echo "   git push -u origin main"
echo ""
echo "💡 提示：如果已有远程仓库，先执行:"
echo "   git remote remove origin"
echo ""

# 自动执行添加远程仓库（可选）
read -p "是否现在添加远程仓库？(y/n): " ADD_REMOTE

if [ "$ADD_REMOTE" = "y" ] || [ "$ADD_REMOTE" = "Y" ]; then
    # 检查是否已有 origin
    if git remote get-url origin &> /dev/null; then
        echo "⚠️  已存在远程仓库"
        read -p "是否覆盖？(y/n): " OVERWRITE
        if [ "$OVERWRITE" = "y" ] || [ "$OVERWRITE" = "Y" ]; then
            git remote remove origin
        else
            echo "❌ 已取消"
            exit 0
        fi
    fi
    
    git remote add origin https://github.com/${GITHUB_USERNAME}/quantcloud-saas.git
    echo "✅ 远程仓库已添加"
    echo ""
    echo "现在请:"
    echo "1. 在 GitHub 上创建仓库：https://github.com/new"
    echo "2. 创建完成后运行：git push -u origin main"
else
    echo ""
    echo "💡 稍后你可以手动运行:"
    echo "   git remote add origin https://github.com/${GITHUB_USERNAME}/quantcloud-saas.git"
    echo "   git push -u origin main"
fi

echo ""
echo "📖 详细指南请查看：PUBLISH_TO_GITHUB.md"
echo ""
