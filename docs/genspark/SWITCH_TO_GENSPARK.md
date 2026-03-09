# 🔄 切换到 Genspark AI - 操作指南

## ✅ 已完成的配置

您的 `.env` 文件已更新为使用 Genspark：

```bash
USE_GENSPARK=true
GENSPARK_MODEL=gpt-4.1
```

---

## 📋 接下来需要完成的步骤

### 第一步：部署 Genspark2API 服务

#### 方法 1：使用自动部署脚本（推荐）⭐

```bash
cd /Users/it/debao.huang/langchain_project/LLM_integrated
./scripts/deploy_genspark.sh
```

脚本会引导您：
1. ✅ 检查 Docker 环境
2. 📝 输入 Genspark Cookie
3. 🔑 设置 API 密钥
4. 🚀 自动部署服务

#### 方法 2：手动部署

**1. 获取 Genspark Cookie**

访问 https://www.genspark.ai 并登录，然后：

1. 按 `F12`（Windows/Linux）或 `Command+Option+I`（Mac）
2. 切换到 **Network（网络）** 标签
3. 在页面输入任意问题
4. 找到请求头中的 `Cookie: session_id=xxxxx`
5. 复制 `session_id=xxxxx` 部分

**2. 运行 Docker 命令**

```bash
docker run -d --name genspark2api \
  --restart always \
  -p 7055:7055 \
  -e GS_COOKIE="session_id=你的cookie值" \
  -e API_SECRET="your_secret_key_2026" \
  -e TZ=Asia/Shanghai \
  deanxv/genspark2api:latest
```

**3. 更新 .env 文件**

编辑 `/Users/it/debao.huang/langchain_project/LLM_integrated/.env`：

```bash
# 将 your_genspark_api_key_here 替换为你的 API_SECRET
GENSPARK_API_KEY=your_secret_key_2026
```

---

### 第二步：验证部署

```bash
# 检查服务状态
docker ps | grep genspark2api

# 测试连接
curl http://localhost:7055

# 查看日志
docker logs genspark2api
```

---

### 第三步：测试 Genspark 集成

```bash
cd /Users/it/debao.huang/langchain_project/LLM_integrated

# 运行集成测试
python3 genspark_integration.py

# 或运行完整测试脚本
./scripts/test_genspark.sh
```

---

### 第四步：启动旅游推荐服务

```bash
cd /Users/it/debao.huang/langchain_project/LLM_integrated/scripts/deployment

# 停止现有服务（如果正在运行）
./stop_travel_web.sh

# 启动服务（后台运行）
./start_travel_web_bg.sh

# 或前台运行（便于查看日志）
./start_travel_web.sh
```

---

### 第五步：访问应用

打开浏览器访问：
```
http://localhost:5001
```

现在您的旅游推荐系统将使用 **Genspark GPT-4.1** 提供智能建议！

---

## 🎯 模型切换

### 更换为其他模型

编辑 `.env` 文件中的 `GENSPARK_MODEL`：

```bash
# 使用 Claude Sonnet 4（推理能力更强）
GENSPARK_MODEL=claude-sonnet-4

# 使用 Gemini 2.5 Pro（速度快）
GENSPARK_MODEL=gemini-2.5-pro

# 使用联网搜索模式（实时信息）
GENSPARK_MODEL=gpt-4.1-search

# 使用 DeepSeek V3（中文优化）
GENSPARK_MODEL=deep-seek-v3
```

修改后重启服务：
```bash
./scripts/deployment/stop_travel_web.sh
./scripts/deployment/start_travel_web_bg.sh
```

---

## 🔍 支持的模型列表

### OpenAI 系列
- `gpt-4.1` ⭐ 推荐（平衡性能）
- `gpt-5`, `gpt-5-pro`
- `o1`, `o3`, `o3-pro`

### Claude 系列
- `claude-opus-4` ⭐ 推荐（最强推理）
- `claude-sonnet-4` ⭐ 推荐（速度快）
- `claude-sonnet-4-5`

### Gemini 系列
- `gemini-2.5-pro` ⭐ 推荐
- `gemini-2.5-flash`（最快）
- `gemini-2.0-flash`

### DeepSeek 系列
- `deep-seek-v3`（中文优化）
- `deep-seek-r1`（推理模型）

### 联网搜索
在任意模型后加 `-search` 启用联网：
- `gpt-4.1-search`
- `claude-sonnet-4-search`
- `gemini-2.5-pro-search`

---

## 🐛 常见问题

### 问题 1：连接失败

**错误**：`Connection refused`

**解决**：
```bash
# 检查服务是否运行
docker ps | grep genspark2api

# 如未运行，启动服务
docker start genspark2api

# 查看日志
docker logs genspark2api
```

### 问题 2：Cookie 失效

**错误**：`401 Unauthorized`

**解决**：
1. 重新获取 Cookie（访问 genspark.ai）
2. 停止并删除容器：
   ```bash
   docker stop genspark2api
   docker rm genspark2api
   ```
3. 用新 Cookie 重新运行部署脚本

### 问题 3：端口被占用

**错误**：`Port 7055 already in use`

**解决**：
```bash
# 查看占用进程
lsof -i :7055

# 停止占用进程
kill -9 <PID>

# 或更换端口（修改 Docker 命令中的 -p 参数）
docker run -d --name genspark2api \
  -p 7056:7055 \
  ...

# 同时更新 .env 中的 GENSPARK_BASE_URL
GENSPARK_BASE_URL=http://localhost:7056/v1
```

---

## 🔄 切换回阿里千问

如需切换回阿里千问，只需修改 `.env`：

```bash
USE_GENSPARK=false
```

重启服务即可。Genspark2API 服务可以保持运行，不影响阿里千问的使用。

---

## 📚 更多资源

- 📘 [5 分钟快速指南](docs/GENSPARK_5MIN_GUIDE.md)
- 📗 [完整集成指南](docs/GENSPARK_INTEGRATION.md)
- 📙 [快速参考](docs/GENSPARK_QUICK_REF.md)
- 📕 [集成完成报告](docs/GENSPARK_INTEGRATION_SUMMARY.md)

---

## 🎉 总结

**当前状态**：
- ✅ `.env` 已配置为使用 Genspark
- ⏳ 等待部署 Genspark2API 服务

**下一步**：
```bash
# 运行自动部署脚本
./scripts/deploy_genspark.sh
```

**预计时间**：5-10 分钟

祝您使用愉快！🚀
