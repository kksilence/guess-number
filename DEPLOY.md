# 公网部署教程 (Railway)

## 最简单的方法 - 使用 Railway

### 步骤 1：准备 GitHub 仓库

1. 访问 https://github.com/ 登录
2. 创建新仓库，命名为 `guess-number-solver`
3. 上传以下文件到仓库：
   - `app.py`
   - `requirements.txt`
   - `templates/index.html`
   - `railway.json`

### 步骤 2：部署到 Railway

1. 访问 https://railway.app/
2. 点击 **"Sign Up"** 或 **"Login"**（用 GitHub 登录最快）
3. 登录后点击 **"New Project"**
4. 选择 **"Deploy from GitHub repo"**
5. 选择你的 `guess-number-solver` 仓库
6. 点击 **"Deploy Now"**

### 步骤 3：获取公网地址

部署完成后（约 1-2 分钟），Railway 会给你一个域名：
```
https://你的项目名.up.railway.app
```

这个地址：
- ✅ 永久可用
- ✅ 任何人都能访问
- ✅ 不依赖你本地电脑
- ✅ 免费额度：每月 500 小时运行时间 + $5 免费额度

## 完成！

把域名分享给朋友，他们就能一直用了！

---

## 其他免费平台（备选）

| 平台 | 免费额度 | 部署难度 |
|------|----------|----------|
| **Railway** | 500h/月 + $5 | ⭐ 最简单 |
| **Render** | 750h/月 | ⭐⭐ 中等 |
| **Fly.io** | 3个小应用永久免费 | ⭐⭐ 中等 |
| **Vercel** | 请求量无限 | ⭐⭐⭐ 需要改造 |
