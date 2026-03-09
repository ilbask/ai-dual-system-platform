# 🚀 AI 双系统平台 - 部署指南

## 📋 目录

1. [系统架构](#系统架构)
2. [环境要求](#环境要求)
3. [安装步骤](#安装步骤)
4. [配置说明](#配置说明)
5. [启动服务](#启动服务)
6. [微信小程序部署](#微信小程序部署)
7. [生产环境部署](#生产环境部署)
8. [常见问题](#常见问题)

---

## 系统架构

```
AI 双系统平台
│
├── 后端服务
│   ├── 旅游推荐 API（端口 5001）
│   │   ├── /api/advice          # 旅游建议
│   │   ├── /api/examples        # 示例查询
│   │   ├── /api/cache/*         # 缓存管理
│   │   └── /api/stock/*         # 股票分析（新增）
│   │
│   └── 股票分析 API（端口 5002，可选）
│       └── /api/stock/*         # 独立股票服务
│
├── 前端应用
│   ├── Web 旅游页面（端口 5001）
│   ├── Web 股票页面（端口 5002）
│   └── 微信小程序（统一后端 5001）
│
└── AI 引擎
    ├── 阿里千问（Tongyi）
    └── Genspark（可选）
```

---

## 环境要求

### 基础环境

- **操作系统**：macOS / Linux / Windows
- **Python**：3.9+
- **pip**：最新版本
- **Docker**：可选（仅 Genspark 需要）

### 网络要求

- **开发环境**：无需域名，localhost 即可
- **生产环境**：
  - 需要备案的域名
  - 需要 HTTPS 证书（微信小程序要求）
  - 需要配置服务器白名单

---

## 安装步骤

### 1. 克隆项目

```bash
cd /Users/it/debao.huang/langchain_project
cd LLM_integrated
```

### 2. 安装依赖

#### 旅游推荐系统

```bash
cd scripts/installation
./install_dependencies.sh
./install_web_dependencies.sh

# 安装缓存系统（推荐）
cd ../..
pip3 install -r requirements_cache.txt
```

#### 股票分析系统

```bash
pip3 install -r requirements_stock.txt
```

#### 或一键安装所有依赖

```bash
pip3 install -r requirements_cache.txt
pip3 install -r requirements_stock.txt
```

### 3. 配置环境变量

```bash
# 复制模板
cp env_template.txt .env

# 编辑 .env 文件
nano .env
```

**必需配置：**

```bash
# 阿里千问 API Key（必需）
DASHSCOPE_API_KEY=sk-your-api-key-here

# 缓存配置（推荐）
ENABLE_CACHE=true
CACHE_SIMILARITY_THRESHOLD=0.8

# Genspark（可选）
USE_GENSPARK=false
```

### 4. 初始化系统

```bash
# 初始化股票系统
./scripts/init_stock_system.sh
```

---

## 配置说明

### 环境变量详解

```bash
# ==================== AI 引擎 ====================
# 阿里千问 API Key（必需）
DASHSCOPE_API_KEY=sk-your-api-key-here

# 是否使用 Genspark（可选）
USE_GENSPARK=false

# Genspark 配置（仅当 USE_GENSPARK=true 时需要）
GENSPARK_API_KEY=your_secret_key
GENSPARK_BASE_URL=http://localhost:7055/v1
GENSPARK_MODEL=gpt-4.1

# ==================== 缓存系统 ====================
# 是否启用缓存（推荐）
ENABLE_CACHE=true

# 缓存相似度阈值（0.0-1.0）
# 0.8 表示 80% 相似度即命中缓存
CACHE_SIMILARITY_THRESHOLD=0.8

# ==================== 其他配置 ====================
# Flask 调试模式（生产环境设为 false）
FLASK_DEBUG=false
```

### 端口配置

| 服务 | 端口 | 说明 |
|-----|------|-----|
| 旅游推荐 Web | 5001 | Web 页面 + API |
| 股票分析 Web | 5002 | Web 页面 + API（独立） |
| 小程序后端 | 5001 | 统一 API（旅游 + 股票） |
| Genspark API | 7055 | 可选 |

---

## 启动服务

### 方式 1：启动所有服务（推荐）

```bash
./scripts/start_all_services.sh
```

**访问地址：**
- 旅游推荐：http://localhost:5001
- 股票分析：http://localhost:5002

### 方式 2：单独启动

#### 旅游推荐系统

```bash
# 前台运行
./scripts/deployment/start_travel_web.sh

# 后台运行
./scripts/deployment/start_travel_web_bg.sh
```

#### 股票分析系统

```bash
./scripts/start_stock_analysis.sh
```

#### 小程序后端（统一 API）

```bash
# 启动旅游系统即可，已包含股票 API
./scripts/deployment/start_travel_web_bg.sh
```

### 停止服务

```bash
# 停止所有服务
./scripts/stop_all_services.sh

# 停止单个服务
./scripts/deployment/stop_travel_web.sh
./scripts/stop_stock_analysis.sh
```

---

## 微信小程序部署

### 开发环境

#### 1. 启动后端服务

```bash
# 启动统一后端（包含旅游和股票 API）
./scripts/deployment/start_travel_web_bg.sh
```

#### 2. 配置小程序

打开 `miniprogram/app.js`，确认 API 地址：

```javascript
globalData: {
  apiBase: 'http://localhost:5001/api'  // 开发环境
}
```

#### 3. 打开微信开发者工具

1. 导入项目：选择 `miniprogram/` 目录
2. AppID：选择"测试号"
3. 在"详情"中勾选"不校验合法域名"

#### 4. 体验功能

- **旅游** - 首页标签页
- **股票** - 股票标签页
- **历史** - 历史标签页

### 生产环境

#### 1. 服务器部署

**安装 Nginx：**

```bash
sudo apt update
sudo apt install nginx
```

**配置 Nginx：**

```nginx
server {
    listen 443 ssl;
    server_name your-domain.com;

    ssl_certificate /path/to/cert.pem;
    ssl_certificate_key /path/to/key.pem;

    location /api/ {
        proxy_pass http://127.0.0.1:5001;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
    }
}
```

**启动后端：**

```bash
gunicorn -w 4 -b 127.0.0.1:5001 app_miniprogram:app
```

#### 2. 配置小程序

修改 `miniprogram/app.js`：

```javascript
globalData: {
  apiBase: 'https://your-domain.com/api'  // 生产环境
}
```

#### 3. 配置服务器域名

在微信公众平台配置：
- **request 合法域名**：`https://your-domain.com`

#### 4. 上传代码

1. 在微信开发者工具中点击"上传"
2. 填写版本号和备注
3. 在微信公众平台提交审核

---

## 生产环境部署

### 使用 Gunicorn

#### 旅游推荐系统

```bash
gunicorn -w 4 -b 0.0.0.0:5001 \
  --access-logfile logs/travel_access.log \
  --error-logfile logs/travel_error.log \
  --daemon \
  app_miniprogram:app
```

#### 股票分析系统

```bash
gunicorn -w 4 -b 0.0.0.0:5002 \
  --access-logfile logs/stock_access.log \
  --error-logfile logs/stock_error.log \
  --daemon \
  app_stock:app
```

### 使用 Supervisor

#### 安装 Supervisor

```bash
sudo apt install supervisor
```

#### 配置文件

**旅游系统：** `/etc/supervisor/conf.d/travel.conf`

```ini
[program:travel_api]
command=/usr/bin/gunicorn -w 4 -b 127.0.0.1:5001 app_miniprogram:app
directory=/path/to/LLM_integrated
user=www-data
autostart=true
autorestart=true
stdout_logfile=/var/log/travel_api.log
stderr_logfile=/var/log/travel_api_error.log
```

**股票系统：** `/etc/supervisor/conf.d/stock.conf`

```ini
[program:stock_api]
command=/usr/bin/gunicorn -w 4 -b 127.0.0.1:5002 app_stock:app
directory=/path/to/LLM_integrated
user=www-data
autostart=true
autorestart=true
stdout_logfile=/var/log/stock_api.log
stderr_logfile=/var/log/stock_api_error.log
```

#### 启动服务

```bash
sudo supervisorctl reread
sudo supervisorctl update
sudo supervisorctl start travel_api
sudo supervisorctl start stock_api
```

### 使用 Systemd

#### 创建服务文件

**旅游系统：** `/etc/systemd/system/travel-api.service`

```ini
[Unit]
Description=Travel Recommendation API
After=network.target

[Service]
Type=simple
User=www-data
WorkingDirectory=/path/to/LLM_integrated
ExecStart=/usr/bin/gunicorn -w 4 -b 127.0.0.1:5001 app_miniprogram:app
Restart=always

[Install]
WantedBy=multi-user.target
```

**股票系统：** `/etc/systemd/system/stock-api.service`

```ini
[Unit]
Description=Stock Analysis API
After=network.target

[Service]
Type=simple
User=www-data
WorkingDirectory=/path/to/LLM_integrated
ExecStart=/usr/bin/gunicorn -w 4 -b 127.0.0.1:5002 app_stock:app
Restart=always

[Install]
WantedBy=multi-user.target
```

#### 启动服务

```bash
sudo systemctl daemon-reload
sudo systemctl enable travel-api
sudo systemctl enable stock-api
sudo systemctl start travel-api
sudo systemctl start stock-api
```

---

## 常见问题

### Q1: 端口被占用

**A:** 
```bash
# 查看占用端口的进程
lsof -i :5001
lsof -i :5002

# 停止进程
kill -9 <PID>
```

### Q2: 依赖安装失败

**A:** 
```bash
# 升级 pip
python3 -m pip install --upgrade pip

# 使用国内镜像
pip3 install -r requirements_stock.txt -i https://pypi.tuna.tsinghua.edu.cn/simple
```

### Q3: AI 调用失败

**A:** 
1. 检查 `.env` 中的 `DASHSCOPE_API_KEY` 是否正确
2. 检查网络连接
3. 查看日志文件：`logs/stock_analysis.log`

### Q4: 小程序无法连接后端

**A:** 
1. 确认后端服务已启动（端口 5001）
2. 在开发者工具中勾选"不校验合法域名"
3. 检查 `app.js` 中的 `apiBase` 配置

### Q5: 如何同时运行两个系统

**A:** 
```bash
# 使用统一启动脚本
./scripts/start_all_services.sh

# 或分别启动
./scripts/deployment/start_travel_web_bg.sh  # 端口 5001
./scripts/start_stock_analysis.sh            # 端口 5002
```

---

## 📊 服务管理

### 查看服务状态

```bash
# 检查端口
lsof -i :5001
lsof -i :5002

# 查看日志
tail -f logs/travel_web.log
tail -f logs/stock_analysis.log
```

### 重启服务

```bash
# 停止所有服务
./scripts/stop_all_services.sh

# 启动所有服务
./scripts/start_all_services.sh
```

---

## 🔒 安全配置

### 1. API 密钥保护

- 不要将 `.env` 文件提交到 Git
- 使用环境变量管理敏感信息
- 定期更换 API 密钥

### 2. CORS 配置

生产环境建议限制 CORS 来源：

```python
# app_miniprogram.py
CORS(app, resources={
    r"/api/*": {
        "origins": ["https://your-domain.com"]
    }
})
```

### 3. 请求限制

添加请求频率限制：

```bash
pip3 install flask-limiter
```

```python
from flask_limiter import Limiter

limiter = Limiter(
    app,
    key_func=lambda: request.remote_addr,
    default_limits=["100 per hour"]
)
```

---

## 📈 性能优化

### 1. 启用缓存

```bash
# .env
ENABLE_CACHE=true
CACHE_SIMILARITY_THRESHOLD=0.8
```

### 2. 使用 Gunicorn

```bash
# 多进程运行
gunicorn -w 4 -b 0.0.0.0:5001 app_miniprogram:app
```

### 3. 配置 Nginx 缓存

```nginx
location /api/stock/popular {
    proxy_cache my_cache;
    proxy_cache_valid 200 1h;
    proxy_pass http://127.0.0.1:5001;
}
```

---

## 🎯 部署检查清单

### 开发环境

- [ ] Python 3.9+ 已安装
- [ ] 依赖已安装（requirements_*.txt）
- [ ] .env 文件已配置
- [ ] DASHSCOPE_API_KEY 已设置
- [ ] 端口 5001、5002 可用
- [ ] 服务可以启动
- [ ] Web 页面可以访问
- [ ] 小程序可以连接后端

### 生产环境

- [ ] 服务器已配置
- [ ] 域名已备案
- [ ] HTTPS 证书已配置
- [ ] Nginx 已配置
- [ ] Gunicorn 已配置
- [ ] 日志目录已创建
- [ ] 防火墙已配置
- [ ] 微信小程序域名白名单已配置
- [ ] 代码已上传审核

---

## 📞 技术支持

### 文档

- [README.md](README.md) - 项目主文档
- [STOCK_QUICKSTART.md](STOCK_QUICKSTART.md) - 股票系统快速开始
- [STOCK_ANALYSIS_GUIDE.md](STOCK_ANALYSIS_GUIDE.md) - 股票系统完整指南
- [MINIPROGRAM_DEPLOY.md](MINIPROGRAM_DEPLOY.md) - 小程序部署指南
- [FEATURES_OVERVIEW.md](FEATURES_OVERVIEW.md) - 功能总览

### 测试命令

```bash
# 测试股票数据获取
python3 stock_analysis/data_fetchers/stock_data.py

# 测试新闻获取
python3 stock_analysis/data_fetchers/news_fetcher.py

# 测试完整分析
python3 stock_analysis/analyzers/stock_analyzer.py

# 测试旅游系统
python3 travel_advisor.py
```

### 日志查看

```bash
# 实时查看日志
tail -f logs/travel_web.log
tail -f logs/stock_analysis.log

# 查看错误日志
grep "ERROR" logs/*.log
```

---

## 🎉 部署成功

部署完成后，您将拥有：

### Web 应用
- ✅ 旅游推荐系统：http://localhost:5001
- ✅ 股票分析系统：http://localhost:5002

### 微信小程序
- ✅ 旅游推荐页面
- ✅ 股票分析页面
- ✅ 历史记录页面

### 核心功能
- ✅ AI 智能分析
- ✅ 实时数据获取
- ✅ 新闻分析
- ✅ 两层缓存
- ✅ 多端支持

---

**创建时间：** 2026-01-28  
**版本：** v2.0.0  
**状态：** ✅ 生产就绪
