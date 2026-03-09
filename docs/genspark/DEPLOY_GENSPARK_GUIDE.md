# 🚀 Genspark2API 完整部署指南

## 📋 部署前提

您的系统需要安装 Docker 才能部署 Genspark2API。

---

## 第一步：安装 Docker

### macOS 安装 Docker Desktop

#### 方法 1：官方下载（推荐）

1. **访问 Docker 官网**
   ```
   https://docs.docker.com/desktop/install/mac-install/
   ```

2. **下载对应版本**
   - **Apple Silicon (M1/M2/M3)**: 下载 "Mac with Apple silicon"
   - **Intel 芯片**: 下载 "Mac with Intel chip"

3. **安装步骤**
   - 双击下载的 `.dmg` 文件
   - 将 Docker 拖入 Applications 文件夹
   - 打开 Docker Desktop
   - 等待 Docker 启动完成（状态栏显示绿色）

4. **验证安装**
   ```bash
   docker --version
   docker ps
   ```

#### 方法 2：使用 Homebrew

```bash
# 安装 Homebrew（如果还没有）
/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"

# 安装 Docker Desktop
brew install --cask docker

# 启动 Docker Desktop
open /Applications/Docker.app

# 等待 Docker 启动，然后验证
docker --version
```

---

## 第二步：获取 Genspark Cookie

### 2.1 访问 Genspark 并登录

在浏览器中打开：
```
https://www.genspark.ai
```

完成账号登录（如果没有账号，需要先注册）

### 2.2 打开开发者工具

- **Windows/Linux**: 按 `F12`
- **macOS**: 按 `Command + Option + I`

### 2.3 获取 Cookie

1. 切换到 **Network（网络）** 标签
2. 在 Genspark 页面输入任意问题（例如："Hello"）
3. 在 Network 面板中找到任意请求
4. 点击该请求，查看 **Request Headers**
5. 找到 `Cookie` 字段
6. 复制 `session_id=xxxxx` 部分

**示例**：
```
session_id=f9c60xxxxxxcb6d
```

**重要提示**：
- Cookie 格式必须是 `session_id=` 开头
- 完整复制整个 session_id 值
- Cookie 有有效期，过期后需要重新获取

### 2.4 保存 Cookie

将获取的 Cookie 保存到文本文件，稍后使用：
```bash
# 创建临时文件保存
echo "session_id=你的cookie值" > ~/genspark_cookie.txt
```

---

## 第三步：部署 Genspark2API

### 3.1 拉取 Docker 镜像

```bash
docker pull deanxv/genspark2api:latest
```

### 3.2 创建数据目录

```bash
cd /Users/it/debao.huang/langchain_project/LLM_integrated
mkdir -p data/genspark
```

### 3.3 运行 Docker 容器

**替换以下命令中的参数**：
- `你的cookie值` → 替换为第二步获取的 session_id
- `your_secret_key_2026` → 替换为您自定义的 API 密钥（建议 16 位以上）

```bash
docker run -d \
  --name genspark2api \
  --restart always \
  -p 7055:7055 \
  -v /Users/it/debao.huang/langchain_project/LLM_integrated/data/genspark:/app/genspark2api/data \
  -e "GS_COOKIE=session_id=你的cookie值" \
  -e "API_SECRET=your_secret_key_2026" \
  -e "TZ=Asia/Shanghai" \
  -e "AUTO_DEL_CHAT=0" \
  -e "REASONING_HIDE=0" \
  -e "REQUEST_RATE_LIMIT=60" \
  deanxv/genspark2api:latest
```

**完整示例**（请替换实际值）：
```bash
docker run -d \
  --name genspark2api \
  --restart always \
  -p 7055:7055 \
  -v /Users/it/debao.huang/langchain_project/LLM_integrated/data/genspark:/app/genspark2api/data \
  -e "GS_COOKIE=session_id=f9c60abc123def456" \
  -e "API_SECRET=my_genspark_secret_2026" \
  -e "TZ=Asia/Shanghai" \
  -e "AUTO_DEL_CHAT=0" \
  -e "REASONING_HIDE=0" \
  -e "REQUEST_RATE_LIMIT=60" \
  deanxv/genspark2api:latest
```

### 3.4 验证部署

```bash
# 检查容器状态
docker ps | grep genspark2api

# 查看日志
docker logs genspark2api

# 测试连接
curl http://localhost:7055
```

如果看到类似以下输出，说明部署成功：
```
{"status":"ok"} 或类似的响应
```

---

## 第四步：配置项目

### 4.1 更新 .env 文件

编辑 `/Users/it/debao.huang/langchain_project/LLM_integrated/.env`：

```bash
# 启用 Genspark
USE_GENSPARK=true

# 设置 API 密钥（与 Docker 的 API_SECRET 一致）
GENSPARK_API_KEY=your_secret_key_2026

# API 地址（默认本地）
GENSPARK_BASE_URL=http://localhost:7055/v1

# 选择模型（可选）
GENSPARK_MODEL=gpt-4.1
```

**快速更新命令**：
```bash
cd /Users/it/debao.huang/langchain_project/LLM_integrated

# 备份原配置
cp .env .env.backup

# 更新配置（替换 your_secret_key_2026 为您的实际密钥）
cat >> .env << 'EOF'

# Genspark 配置已更新
USE_GENSPARK=true
GENSPARK_API_KEY=your_secret_key_2026
GENSPARK_BASE_URL=http://localhost:7055/v1
GENSPARK_MODEL=gpt-4.1
EOF
```

### 4.2 安装 Python 依赖

```bash
pip3 install langchain-openai
```

---

## 第五步：测试集成

### 5.1 运行集成测试

```bash
cd /Users/it/debao.huang/langchain_project/LLM_integrated

# 测试 Genspark 集成
python3 genspark_integration.py
```

### 5.2 运行完整测试

```bash
./scripts/test_genspark.sh
```

---

## 第六步：重启服务

### 6.1 停止现有服务

```bash
cd /Users/it/debao.huang/langchain_project/LLM_integrated/scripts/deployment
./stop_travel_web.sh
```

### 6.2 启动新服务

```bash
./start_travel_web_bg.sh
```

### 6.3 验证服务

```bash
# 查看日志
tail -f ../../logs/travel_web.log

# 检查端口
lsof -i :5001
```

---

## 第七步：访问应用

在浏览器中打开：
```
http://localhost:5001
```

现在您的旅游推荐系统将使用 **Genspark GPT-4.1** 提供智能建议！

---

## 🎯 支持的模型

部署完成后，您可以在 `.env` 中切换不同模型：

### OpenAI 系列
```bash
GENSPARK_MODEL=gpt-4.1          # 推荐：平衡性能
GENSPARK_MODEL=gpt-5            # 更强大
GENSPARK_MODEL=o1               # 推理增强
GENSPARK_MODEL=o3-pro           # 最强推理
```

### Claude 系列
```bash
GENSPARK_MODEL=claude-opus-4    # 最强大
GENSPARK_MODEL=claude-sonnet-4  # 推荐：速度快
GENSPARK_MODEL=claude-sonnet-4-5
```

### Gemini 系列
```bash
GENSPARK_MODEL=gemini-2.5-pro   # 推荐
GENSPARK_MODEL=gemini-2.5-flash # 最快
```

### DeepSeek 系列
```bash
GENSPARK_MODEL=deep-seek-v3     # 中文优化
GENSPARK_MODEL=deep-seek-r1     # 推理模型
```

### 联网搜索
```bash
GENSPARK_MODEL=gpt-4.1-search           # GPT + 搜索
GENSPARK_MODEL=claude-sonnet-4-search   # Claude + 搜索
GENSPARK_MODEL=gemini-2.5-pro-search    # Gemini + 搜索
```

---

## 🔧 Docker 管理命令

### 查看状态
```bash
docker ps | grep genspark2api
```

### 查看日志
```bash
# 实时日志
docker logs -f genspark2api

# 最近 100 行
docker logs --tail 100 genspark2api
```

### 停止服务
```bash
docker stop genspark2api
```

### 启动服务
```bash
docker start genspark2api
```

### 重启服务
```bash
docker restart genspark2api
```

### 删除容器
```bash
docker stop genspark2api
docker rm genspark2api
```

### 重新部署
```bash
# 停止并删除旧容器
docker stop genspark2api
docker rm genspark2api

# 重新运行（使用新的 Cookie 或配置）
docker run -d \
  --name genspark2api \
  --restart always \
  -p 7055:7055 \
  -v /Users/it/debao.huang/langchain_project/LLM_integrated/data/genspark:/app/genspark2api/data \
  -e "GS_COOKIE=session_id=新的cookie值" \
  -e "API_SECRET=your_secret_key_2026" \
  -e "TZ=Asia/Shanghai" \
  deanxv/genspark2api:latest
```

---

## 🐛 常见问题

### 问题 1：Docker 未安装

**错误**：`command not found: docker`

**解决**：按照第一步安装 Docker Desktop

### 问题 2：Cookie 格式错误

**错误**：`401 Unauthorized` 或 `Invalid cookie`

**解决**：
1. 确认 Cookie 格式为 `session_id=xxxxx`
2. 重新获取 Cookie（可能已过期）
3. 检查是否完整复制了整个 session_id 值

### 问题 3：端口被占用

**错误**：`port 7055 is already allocated`

**解决**：
```bash
# 方案 A：停止占用端口的进程
lsof -i :7055
kill -9 <PID>

# 方案 B：使用其他端口
docker run -d --name genspark2api \
  -p 7056:7055 \
  ...

# 同时更新 .env
GENSPARK_BASE_URL=http://localhost:7056/v1
```

### 问题 4：容器启动失败

**检查**：
```bash
# 查看详细日志
docker logs genspark2api

# 检查容器状态
docker ps -a | grep genspark2api

# 重新启动
docker restart genspark2api
```

### 问题 5：Cookie 过期

**症状**：服务运行一段时间后出现 401 错误

**解决**：
1. 重新访问 https://www.genspark.ai 并登录
2. 获取新的 Cookie
3. 重新部署容器（使用新 Cookie）

---

## 📊 环境变量说明

| 变量名 | 必填 | 说明 | 默认值 |
|--------|------|------|--------|
| `GS_COOKIE` | ✅ | Genspark Cookie（session_id=...） | - |
| `API_SECRET` | ✅ | 自定义 API 密钥 | - |
| `TZ` | 可选 | 时区 | Asia/Shanghai |
| `AUTO_DEL_CHAT` | 可选 | 自动删除对话（0/1） | 0 |
| `REASONING_HIDE` | 可选 | 隐藏推理过程（0/1） | 0 |
| `REQUEST_RATE_LIMIT` | 可选 | 请求频率限制（次/分钟） | 60 |
| `PROXY_URL` | 可选 | 网络代理地址 | - |

---

## 📚 相关资源

- [Genspark 官网](https://www.genspark.ai)
- [Genspark2API GitHub](https://github.com/deanxv/genspark2api)
- [Docker Desktop 下载](https://docs.docker.com/desktop/install/mac-install/)
- [项目完整文档](README.md)

---

## 🎉 部署检查清单

部署完成后，请确认以下项目：

- [ ] Docker Desktop 已安装并运行
- [ ] 已获取有效的 Genspark Cookie
- [ ] Genspark2API 容器正在运行（`docker ps`）
- [ ] API 连接测试成功（`curl http://localhost:7055`）
- [ ] `.env` 文件已正确配置
- [ ] Python 依赖已安装（`langchain-openai`）
- [ ] 集成测试通过（`python3 genspark_integration.py`）
- [ ] Web 服务已重启
- [ ] 浏览器可以访问 http://localhost:5001
- [ ] AI 响应正常

---

**部署完成后，您将拥有：**
- ✅ 20+ 种先进 AI 模型可选
- ✅ 联网搜索功能
- ✅ 更强大的推理能力
- ✅ 灵活的模型切换

**预计部署时间**：15-20 分钟（首次安装 Docker）

祝您部署顺利！🚀
