# 发布到 GitHub 指南

## 方式一：通过 GitHub 网站（推荐）

### 步骤 1：登录 GitHub

1. 访问 https://github.com/login
2. 输入账号：`195610775@qq.com`
3. 输入密码：`why131419`
4. 完成验证（如有）

### 步骤 2：创建新仓库

1. 点击右上角头像 → **Your repositories**
2. 点击 **New** 按钮（绿色）
3. 填写仓库信息：

**Repository name**: `quantcloud-saas`

**Description** (复制以下内容):
```
QuantCloud SaaS - 量化交易 SaaS 平台 | Quantitative Trading Platform | Python + Vue3 + Docker | 对标 Ptrade 的一站式量化交易系统
```

**Visibility**: ✅ Public (开源)

**Initialize this repository with**: 
- ❌ 不要勾选 Add a README file
- ✅ 选择 Add .gitignore: Python
- ✅ 选择 Choose a license: MIT License

4. 点击 **Create repository**

### 步骤 3：关联本地仓库

创建完成后，GitHub 会显示命令，执行：

```bash
cd /home/admin/openclaw/workspace/quantcloud-saas

# 添加远程仓库（替换 YOUR_USERNAME 为你的 GitHub 用户名）
git remote add origin https://github.com/YOUR_USERNAME/quantcloud-saas.git

# 推送代码
git branch -M main
git push -u origin main
```

### 步骤 4：完善仓库信息

1. 点击 **Settings** → **About** (右侧)
2. 填写仓库描述：
   ```
   QuantCloud SaaS - 对标 Ptrade 的一站式量化交易平台 | 低代码策略 + 专业回测 + 仿真交易
   ```
3. 添加 Topics（标签）:
   ```
   quantitative-trading, algorithmic-trading, fintech, trading-platform, backtesting, python, fastapi, vue3, docker, saas, stock-market, portfolio-management, risk-management, quantitative-finance, ptrade, 量化交易，金融科技
   ```
4. 点击 **Save**

### 步骤 5：上传 Logo（可选）

1. 准备一个 Logo 图片（建议 512x512 PNG）
2. 在 **Settings** → **General** → **Social preview**
3. 上传图片

---

## 方式二：通过 Git 命令行（需要配置 SSH/Token）

### 使用 HTTPS + Personal Access Token

1. 生成 Token：
   - 访问 https://github.com/settings/tokens
   - 点击 **Generate new token (classic)**
   - 勾选 `repo` 权限
   - 生成并复制 Token

2. 创建仓库并推送：
```bash
cd /home/admin/openclaw/workspace/quantcloud-saas

# 使用 Token 创建仓库（替换 TOKEN 和 USERNAME）
curl -u "YOUR_USERNAME:YOUR_TOKEN" \
  -X POST https://api.github.com/user/repos \
  -d '{"name":"quantcloud-saas","description":"QuantCloud SaaS - 量化交易平台","private":false}'

# 添加远程仓库
git remote add origin https://github.com/YOUR_USERNAME/quantcloud-saas.git

# 推送
git push -u origin main
```

---

## 发布后检查清单

- [ ] 仓库已创建且为 Public
- [ ] README 正确显示（中英文版本）
- [ ] 添加了 Topics 标签
- [ ] 添加了 MIT License
- [ ] 代码已完整推送
- [ ] 可以在线查看项目文件
- [ ] 添加了仓库描述（About 区域）

---

## 仓库链接格式

发布成功后，你的仓库链接将是：

```
https://github.com/YOUR_USERNAME/quantcloud-saas
```

---

## 后续维护

### 更新代码

```bash
# 在本地修改代码后
git add -A
git commit -m "描述你的更改"
git push origin main
```

### 发布新版本

1. 更新 `backend/app/core/config.py` 中的版本号
2. 更新 `README.md` 中的版本信息
3. 提交并推送
4. 在 GitHub 上创建 Release:
   - 访问 https://github.com/YOUR_USERNAME/quantcloud-saas/releases
   - 点击 **Draft a new release**
   - 填写版本号（如 v1.0.0）和更新说明
   - 点击 **Publish release**

---

## 常见问题

### Q: 推送时提示权限错误？

A: 确保远程仓库 URL 正确，或使用 Token 代替密码：
```bash
git remote set-url origin https://YOUR_USERNAME:YOUR_TOKEN@github.com/YOUR_USERNAME/quantcloud-saas.git
```

### Q: 如何修改仓库描述？

A: 在仓库页面右侧 **About** 区域，点击齿轮图标编辑。

### Q: 如何添加协作者？

A: **Settings** → **Collaborators** → **Add people**

---

## 推广建议

发布后，你可以：

1. 分享到社交媒体（Twitter、微博、知乎）
2. 发布到技术社区（V2EX、掘金、Reddit）
3. 提交到开源项目目录（GitHub Topics、HelloGitHub）
4. 撰写技术博客介绍项目
5. 邀请朋友 Star 和 Fork

祝发布顺利！🚀
