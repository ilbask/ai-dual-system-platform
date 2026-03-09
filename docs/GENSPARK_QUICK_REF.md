# Genspark AI 快速参考

## 🎯 一分钟快速启动

### 1. 部署 Genspark2API

```bash
# 获取 Cookie（访问 https://www.genspark.ai）
# F12 → Network → 找到 session_id=xxxxx

# Docker 一键启动
docker run -d --name genspark2api \
  -p 7055:7055 \
  -e GS_COOKIE="session_id=你的cookie" \
  -e API_SECRET="my_secret_key" \
  deanxv/genspark2api:latest
```

### 2. 配置项目

```bash
# 编辑 .env
cat >> .env << EOF
USE_GENSPARK=true
GENSPARK_API_KEY=my_secret_key
GENSPARK_BASE_URL=http://localhost:7055/v1
GENSPARK_MODEL=gpt-4.1
EOF
```

### 3. 启动服务

```bash
./scripts/deployment/start_travel_web.sh
```

访问：http://localhost:5001

---

## 📋 常用命令

### Docker 管理

```bash
# 启动服务
docker-compose -f docker-compose.genspark.yml up -d

# 停止服务
docker-compose -f docker-compose.genspark.yml down

# 重启服务
docker-compose -f docker-compose.genspark.yml restart

# 查看日志
docker logs genspark2api

# 查看状态
docker ps | grep genspark2api
```

### 测试验证

```bash
# 运行集成测试
python3 genspark_integration.py

# 运行完整测试脚本
./scripts/test_genspark.sh

# 测试 API 连接
curl http://localhost:7055
```

### 切换 AI 引擎

```bash
# 切换到 Genspark
echo "USE_GENSPARK=true" > .env.tmp && cat .env >> .env.tmp && mv .env.tmp .env

# 切换回阿里千问
echo "USE_GENSPARK=false" > .env.tmp && cat .env >> .env.tmp && mv .env.tmp .env

# 重启服务生效
./scripts/deployment/stop_travel_web.sh
./scripts/deployment/start_travel_web_bg.sh
```

---

## 🎨 支持的模型

### 推荐配置

| 场景 | 推荐模型 | 理由 |
|-----|---------|------|
| **日常使用** | `gpt-4.1` | 平衡性能和速度 |
| **复杂规划** | `claude-opus-4` | 推理能力最强 |
| **快速响应** | `gemini-2.5-flash` | 速度最快 |
| **实时信息** | `gpt-4.1-search` | 联网搜索 |
| **中文优化** | `deep-seek-v3` | 中文理解优秀 |

### 模型列表

```bash
# OpenAI
gpt-4.1, gpt-5, gpt-5-pro, o1, o3, o3-pro

# Claude
claude-opus-4, claude-sonnet-4, claude-sonnet-4-5

# Gemini
gemini-2.5-pro, gemini-2.5-flash, gemini-2.0-flash

# DeepSeek
deep-seek-v3, deep-seek-r1

# Grok
grok-4-0709

# 联网搜索（添加 -search 后缀）
gpt-4.1-search
claude-sonnet-4-search
gemini-2.5-pro-search
```

---

## 🔧 环境变量速查

### 必填变量

```bash
# Genspark2API Docker
GS_COOKIE=session_id=xxxxx          # Genspark Cookie
API_SECRET=your_secret_key          # 自定义密钥

# 项目 .env
USE_GENSPARK=true                   # 启用 Genspark
GENSPARK_API_KEY=your_secret_key    # 与 API_SECRET 一致
```

### 可选变量

```bash
# Genspark2API Docker
PROXY_URL=http://proxy:port         # 网络代理
AUTO_DEL_CHAT=0                     # 自动删除对话（0/1）
REASONING_HIDE=0                    # 隐藏推理（0/1）
REQUEST_RATE_LIMIT=60               # 请求限制

# 项目 .env
GENSPARK_BASE_URL=http://localhost:7055/v1  # API 地址
GENSPARK_MODEL=gpt-4.1              # 默认模型
```

---

## 🐛 常见问题

### 问题 1：连接失败

**症状**：`Connection refused`

**解决**：
```bash
# 检查服务
docker ps | grep genspark2api

# 重启服务
docker restart genspark2api

# 查看日志
docker logs genspark2api
```

### 问题 2：Cookie 失效

**症状**：`401 Unauthorized`

**解决**：
```bash
# 1. 重新获取 Cookie（访问 genspark.ai）
# 2. 更新配置
docker stop genspark2api
docker rm genspark2api

# 3. 用新 Cookie 重新启动
docker run -d --name genspark2api \
  -p 7055:7055 \
  -e GS_COOKIE="session_id=新的cookie" \
  -e API_SECRET="your_secret_key" \
  deanxv/genspark2api:latest
```

### 问题 3：端口冲突

**症状**：`Port 7055 already in use`

**解决**：
```bash
# 方案 A：停止占用进程
lsof -i :7055
kill -9 <PID>

# 方案 B：更换端口
docker run -d --name genspark2api \
  -p 7056:7055 \
  -e GS_COOKIE="session_id=xxx" \
  -e API_SECRET="xxx" \
  deanxv/genspark2api:latest

# 更新 .env
GENSPARK_BASE_URL=http://localhost:7056/v1
```

### 问题 4：模型不存在

**症状**：`Model not found`

**解决**：
```bash
# 检查拼写，使用默认模型
echo "GENSPARK_MODEL=gpt-4.1" >> .env

# 重启服务
./scripts/deployment/stop_travel_web.sh
./scripts/deployment/start_travel_web_bg.sh
```

---

## 📊 性能对比

| 指标 | 阿里千问 | Genspark GPT-4.1 | Genspark Claude-4 |
|-----|---------|-----------------|-------------------|
| **响应速度** | ⭐⭐⭐⭐ | ⭐⭐⭐ | ⭐⭐⭐ |
| **推理能力** | ⭐⭐⭐ | ⭐⭐⭐⭐ | ⭐⭐⭐⭐⭐ |
| **中文优化** | ⭐⭐⭐⭐⭐ | ⭐⭐⭐⭐ | ⭐⭐⭐⭐ |
| **联网搜索** | ❌ | ✅ | ✅ |
| **部署难度** | 简单 | 中等 | 中等 |
| **成本** | 官方计费 | Cookie 使用 | Cookie 使用 |

---

## 🔗 相关链接

- [完整集成指南](GENSPARK_INTEGRATION.md)
- [Genspark2API GitHub](https://github.com/deanxv/genspark2api)
- [Genspark 官网](https://www.genspark.ai)
- [LangChain 文档](https://python.langchain.com/)

---

**更新时间：** 2026-01-28  
**版本：** v1.0
