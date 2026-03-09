# 📱 微信小程序部署指南

## 🎯 项目概述

智能旅游推荐系统 - 微信小程序版本，提供 AI 驱动的个性化旅行建议。

---

## 📁 项目结构

```
LLM_integrated/
├── miniprogram/                    # 小程序前端代码
│   ├── pages/                      # 页面
│   │   ├── index/                  # 首页
│   │   ├── result/                 # 结果页
│   │   └── history/                # 历史记录页
│   ├── utils/                      # 工具类
│   │   └── request.js              # 网络请求封装
│   ├── images/                     # 图片资源
│   ├── app.js                      # 小程序入口
│   ├── app.json                    # 小程序配置
│   ├── app.wxss                    # 全局样式
│   ├── sitemap.json                # 索引配置
│   └── project.config.json         # 项目配置
│
├── app_miniprogram.py              # 小程序后端 API
├── travel_advisor.py               # 核心业务逻辑
├── cache_manager.py                # 缓存管理
├── prompt_optimizer.py             # 提示词优化
└── .env                            # 环境变量配置
```

---

## 🚀 快速开始

### 第一步：后端部署

#### 1. 安装依赖

```bash
cd /Users/it/debao.huang/langchain_project/LLM_integrated
pip3 install flask flask-cors python-dotenv langchain langchain-community dashscope
```

#### 2. 配置环境变量

编辑 `.env` 文件：

```bash
# 阿里千问 API Key（必需）
DASHSCOPE_API_KEY=your_api_key_here

# 缓存配置
ENABLE_CACHE=true
CACHE_SIMILARITY_THRESHOLD=0.8

# Genspark 配置（可选）
USE_GENSPARK=false
GENSPARK_API_KEY=your_genspark_key
GENSPARK_MODEL=gpt-4.1
```

#### 3. 启动后端服务

**开发环境：**
```bash
python3 app_miniprogram.py
```

**生产环境（推荐）：**
```bash
# 安装 gunicorn
pip3 install gunicorn

# 启动服务（4个工作进程）
gunicorn -w 4 -b 0.0.0.0:5001 app_miniprogram:app

# 或使用后台运行
nohup gunicorn -w 4 -b 0.0.0.0:5001 app_miniprogram:app > miniprogram.log 2>&1 &
```

#### 4. 配置域名和 HTTPS

**重要：** 微信小程序要求后端必须使用 HTTPS

1. **购买域名**（如 `api.yourdomain.com`）
2. **申请 SSL 证书**（推荐使用免费的 Let's Encrypt）
3. **配置 Nginx 反向代理**：

```nginx
server {
    listen 443 ssl;
    server_name api.yourdomain.com;
    
    ssl_certificate /path/to/cert.pem;
    ssl_certificate_key /path/to/key.pem;
    
    location /api/ {
        proxy_pass http://127.0.0.1:5001/api/;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
        
        # 增加超时时间（AI 响应可能较慢）
        proxy_connect_timeout 60s;
        proxy_send_timeout 60s;
        proxy_read_timeout 60s;
    }
}
```

4. **重启 Nginx**：
```bash
sudo nginx -t
sudo systemctl restart nginx
```

---

### 第二步：小程序配置

#### 1. 注册微信小程序

1. 访问 [微信公众平台](https://mp.weixin.qq.com/)
2. 注册小程序账号
3. 获取 AppID

#### 2. 配置服务器域名

在微信公众平台后台：

1. 进入 **开发** → **开发管理** → **开发设置**
2. 配置 **服务器域名**：
   - **request合法域名**：`https://api.yourdomain.com`
   - **uploadFile合法域名**：`https://api.yourdomain.com`（如需上传功能）
   - **downloadFile合法域名**：`https://api.yourdomain.com`（如需下载功能）

#### 3. 修改小程序配置

编辑 `miniprogram/app.js`：

```javascript
globalData: {
  // 修改为你的服务器地址
  apiBase: 'https://api.yourdomain.com/api',
  
  // 其他配置...
}
```

编辑 `miniprogram/project.config.json`：

```json
{
  "appid": "your-appid-here",
  "projectname": "travel-advisor-miniprogram"
}
```

---

### 第三步：开发和调试

#### 1. 安装微信开发者工具

下载地址：https://developers.weixin.qq.com/miniprogram/dev/devtools/download.html

#### 2. 导入项目

1. 打开微信开发者工具
2. 选择 **导入项目**
3. 项目目录选择：`/Users/it/debao.huang/langchain_project/LLM_integrated/miniprogram`
4. 输入 AppID
5. 点击 **导入**

#### 3. 开发环境调试

**本地调试（不校验域名）：**

1. 在开发者工具中，点击右上角 **详情**
2. 勾选 **不校验合法域名、web-view（业务域名）、TLS 版本以及 HTTPS 证书**
3. 修改 `miniprogram/app.js` 中的 `apiBase` 为本地地址：
   ```javascript
   apiBase: 'http://localhost:5001/api'
   ```

#### 4. 真机调试

1. 点击工具栏的 **真机调试**
2. 扫码在手机上打开
3. 查看真实效果

---

### 第四步：上传和发布

#### 1. 上传代码

1. 在开发者工具中，点击右上角 **上传**
2. 填写版本号和项目备注
3. 点击 **上传**

#### 2. 提交审核

1. 登录 [微信公众平台](https://mp.weixin.qq.com/)
2. 进入 **版本管理**
3. 找到刚上传的版本，点击 **提交审核**
4. 填写审核信息
5. 等待审核（通常 1-7 天）

#### 3. 发布上线

审核通过后：
1. 进入 **版本管理**
2. 点击 **发布**
3. 小程序正式上线

---

## 🎨 功能特性

### 核心功能

- ✅ **AI 智能推荐**：基于阿里千问 / Genspark AI
- ✅ **多平台整合**：小红书、马蜂窝、携程、去哪儿、驴妈妈
- ✅ **智能缓存**：两层缓存，秒速响应
- ✅ **搜索历史**：本地存储，方便回顾
- ✅ **精美界面**：现代化 UI 设计
- ✅ **一键复制**：方便分享推荐结果

### 页面说明

#### 首页（index）
- 输入旅行需求
- 查看示例查询
- 查看功能特性
- 查看缓存统计

#### 结果页（result）
- 显示综合推荐
- 显示各平台推荐
- 复制结果
- 新的搜索

#### 历史页（history）
- 查看搜索历史
- 快速查看历史结果
- 清空历史记录

---

## 🔧 API 接口文档

### 基础信息

- **Base URL**: `https://api.yourdomain.com/api`
- **Content-Type**: `application/json`
- **响应格式**: JSON

### 统一响应格式

**成功响应：**
```json
{
  "code": 200,
  "message": "success",
  "data": { ... },
  "timestamp": "2026-01-28T10:00:00"
}
```

**错误响应：**
```json
{
  "code": 400,
  "message": "错误信息",
  "data": null,
  "timestamp": "2026-01-28T10:00:00"
}
```

### 接口列表

#### 1. 健康检查

```
GET /api/health
```

**响应：**
```json
{
  "code": 200,
  "message": "success",
  "data": {
    "status": "healthy",
    "service": "智能旅游推荐系统",
    "version": "1.0.0"
  }
}
```

#### 2. 获取旅游建议

```
POST /api/advice
```

**请求：**
```json
{
  "query": "想去海边度假，放松心情，预算5000元左右"
}
```

**响应：**
```json
{
  "code": 200,
  "message": "获取推荐成功",
  "data": {
    "综合推荐": "...",
    "小红书推荐": "...",
    "马蜂窝推荐": "...",
    "携程推荐": "...",
    "去哪儿推荐": "...",
    "驴妈妈推荐": "..."
  }
}
```

#### 3. 获取示例查询

```
GET /api/examples
```

**响应：**
```json
{
  "code": 200,
  "message": "success",
  "data": [
    {
      "id": 1,
      "text": "想去海边度假，放松心情，预算5000元左右",
      "tags": ["海边", "度假", "放松"]
    }
  ]
}
```

#### 4. 获取 AI 信息

```
GET /api/ai-info
```

**响应：**
```json
{
  "code": 200,
  "message": "success",
  "data": {
    "use_genspark": false,
    "engine_name": "阿里千问",
    "model": "qwen-turbo",
    "cache_enabled": true,
    "cache_threshold": 0.8
  }
}
```

#### 5. 获取缓存统计

```
GET /api/cache/stats
```

**响应：**
```json
{
  "code": 200,
  "message": "获取缓存统计成功",
  "data": {
    "layer1": {
      "hit_rate": "85.5%",
      "total_entries": 10
    },
    "layer2": {
      "hit_rate": "92.3%",
      "total_entries": 15
    }
  }
}
```

#### 6. 清空缓存

```
POST /api/cache/clear
```

**响应：**
```json
{
  "code": 200,
  "message": "缓存已清空",
  "data": null
}
```

---

## 🎯 性能优化

### 后端优化

1. **使用 Gunicorn 多进程**
   ```bash
   gunicorn -w 4 -b 0.0.0.0:5001 app_miniprogram:app
   ```

2. **启用缓存系统**
   - 第一层缓存：用户查询 → 优化提示词
   - 第二层缓存：优化提示词 → AI 结果
   - 命中率可达 80%+，响应时间从 47 秒降至 < 1 秒

3. **配置 Nginx 缓存**
   ```nginx
   proxy_cache_path /var/cache/nginx levels=1:2 keys_zone=api_cache:10m max_size=1g inactive=60m;
   
   location /api/ {
       proxy_cache api_cache;
       proxy_cache_valid 200 10m;
       # ...其他配置
   }
   ```

### 小程序优化

1. **请求去重**：避免重复请求
2. **本地缓存**：使用 `wx.setStorageSync` 缓存历史记录
3. **分页加载**：历史记录分页显示
4. **图片优化**：使用 WebP 格式，压缩图片大小

---

## 🔒 安全建议

### 后端安全

1. **API 限流**
   ```python
   from flask_limiter import Limiter
   
   limiter = Limiter(
       app,
       key_func=lambda: request.remote_addr,
       default_limits=["100 per hour"]
   )
   ```

2. **输入验证**
   - 限制查询长度（< 500 字）
   - 过滤敏感词
   - 防止 SQL 注入

3. **HTTPS 强制**
   - 所有 API 必须使用 HTTPS
   - 配置 SSL 证书

### 小程序安全

1. **不在代码中硬编码敏感信息**
2. **使用微信登录获取用户身份**
3. **敏感操作需要用户授权**

---

## 🐛 常见问题

### Q1: 小程序无法请求后端 API

**A:** 检查以下几点：
1. 后端服务是否正常运行
2. 域名是否配置正确（必须是 HTTPS）
3. 域名是否在微信公众平台配置白名单
4. 开发环境是否勾选"不校验合法域名"

### Q2: 请求超时

**A:** 
1. 增加超时时间：
   ```javascript
   wx.request({
     timeout: 60000  // 60秒
   })
   ```
2. 优化后端响应速度
3. 启用缓存系统

### Q3: 缓存不生效

**A:** 
1. 检查 `.env` 文件中 `ENABLE_CACHE=true`
2. 检查 `cache_manager.py` 是否存在
3. 查看后端日志

### Q4: 真机调试无法访问

**A:** 
1. 确保手机和电脑在同一网络
2. 使用电脑的局域网 IP（如 `http://192.168.1.100:5001`）
3. 勾选"不校验合法域名"

---

## 📊 监控和日志

### 后端日志

```bash
# 查看实时日志
tail -f miniprogram.log

# 查看错误日志
grep "ERROR" miniprogram.log
```

### 性能监控

使用微信小程序后台的**性能监控**功能：
1. 登录微信公众平台
2. 进入 **统计** → **性能分析**
3. 查看各项性能指标

---

## 🎉 完成清单

- ✅ 创建小程序前端代码（3 个页面）
- ✅ 创建优化的后端 API
- ✅ 配置小程序项目文件
- ✅ 编写部署文档
- ✅ 提供 API 接口文档
- ✅ 性能优化建议
- ✅ 安全配置指南

---

## 📞 技术支持

如有问题，请查看：
- [微信小程序官方文档](https://developers.weixin.qq.com/miniprogram/dev/framework/)
- [Flask 文档](https://flask.palletsprojects.com/)
- 项目 README.md

---

**部署完成时间：** 2026-01-28  
**版本：** v1.0.0  
**状态：** ✅ 可直接部署
